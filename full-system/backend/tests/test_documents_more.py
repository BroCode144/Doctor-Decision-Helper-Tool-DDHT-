"""Unit tests (white box) for the document pipeline: upload rules, PDF reading, indexing and deleting.

Files under test: app/modules/records/documents.py, app/shared/document_processing.py (Sriram).
"""

from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import Document, MedicalRecord, User
from app.modules.ai.embeddings import EmbeddingError
from app.modules.ai.vector_store import VectorStoreError
from app.modules.records import documents
from app.modules.records.documents import UploadRequest, delete_document, upload_document
from app.shared import document_processing as dp
from tests.conftest import pdf_bytes, upload


def _user(db, email):
    return db.scalar(select(User).where(User.email == email))


def _doc_id(r):
    assert r.status_code == 201, r.text
    return r.json()["document"]["id"]


def _delete(client, headers, doc_id, reason=None):
    return client.delete(f"/documents/{doc_id}", headers=headers, params={"reason": reason} if reason else None)


# --- Who may upload what ----------------------------------------------------------------------------
def test_unknown_category_is_rejected(client, patient):
    r = upload(client, patient, category="SECRET")
    assert r.status_code == 422 and r.json()["detail"]["code"] == "INVALID_CATEGORY"


def test_unknown_document_type_is_rejected(client, doctor):
    r = upload(client, doctor, patient_id="P001", document_type="HOROSCOPE")
    assert r.status_code == 422 and r.json()["detail"]["code"] == "INVALID_DOCUMENT_TYPE"


def test_admin_document_cannot_be_attached_to_a_patient(client, admin):
    r = upload(client, admin, category="ADMINISTRATIVE", patient_id="P001")
    assert r.status_code == 422 and r.json()["detail"]["code"] == "INVALID_CATEGORY"


def test_admin_medical_upload_needs_a_patient(client, admin):
    r = upload(client, admin, category="MEDICAL", admin_reason="Scanned paper report from the front desk")
    assert r.status_code == 422 and r.json()["detail"]["code"] == "PATIENT_REQUIRED"


def test_reception_cannot_upload(client):
    req = UploadRequest(data=pdf_bytes(), filename="r.pdf", content_type="application/pdf", patient_id="P001",
                        record_id=None, document_type="LAB_REPORT", document_date=None, title=None, description=None)
    with SessionLocal() as db, pytest.raises(AppError) as e:
        upload_document(db, _user(db, "reception@ddht.demo"), req)
    assert e.value.code == "FORBIDDEN_ROLE"


def test_storage_failure_gives_clear_error(client, doctor, monkeypatch):
    class FullDisk:
        def save(self, key, data):
            raise OSError("disk full")

    monkeypatch.setattr(documents, "get_storage", lambda: FullDisk())
    r = upload(client, doctor, patient_id="P001")
    assert r.status_code == 500 and r.json()["detail"]["code"] == "UPLOAD_STORAGE_FAILED"


# --- Indexing failures never lose the upload ---------------------------------------------------------
@pytest.mark.parametrize("error, words", [
    (EmbeddingError("model offline"), "embeddings could not be generated"),
    (VectorStoreError("chroma offline"), "vector database failed"),
])
def test_index_failure_keeps_the_document_and_explains(client, doctor, monkeypatch, error, words):
    def fail(**kw):
        raise error

    monkeypatch.setattr(documents.vector_store, "index_chunks", fail)
    r = upload(client, doctor, patient_id="P001")
    doc = r.json()["document"]
    assert r.status_code == 201
    assert doc["index_status"] == "FAILED" and doc["processing_status"] == "PROCESSED_WITH_WARNINGS"
    assert words in doc["processing_message"]


# --- Deleting an upload ------------------------------------------------------------------------------
def test_patient_deletes_own_upload_and_its_record(client, patient):
    doc_id = _doc_id(upload(client, patient))
    with SessionLocal() as db:
        rec_id = db.get(Document, doc_id).record_id
    r = _delete(client, patient, doc_id)
    assert r.status_code == 200 and r.json()["record_removed"] == rec_id
    with SessionLocal() as db:
        assert db.get(Document, doc_id) is None and db.get(MedicalRecord, rec_id) is None


def test_record_with_other_details_is_kept(client, patient):
    doc_id = _doc_id(upload(client, patient, record_id="REC-001"))  # REC-001 also has a consultation
    r = _delete(client, patient, doc_id)
    assert r.status_code == 200 and r.json()["record_removed"] is None
    with SessionLocal() as db:
        assert db.get(MedicalRecord, "REC-001") is not None


def test_deleting_unknown_document_is_404(client, patient):
    assert _delete(client, patient, "DOC-NOPE").status_code == 404


def test_only_the_uploader_can_delete(client, patient, doctor):
    doc_id = _doc_id(upload(client, patient))
    r = _delete(client, doctor, doc_id)
    assert r.status_code == 403 and r.json()["detail"]["code"] == "DELETE_FORBIDDEN"


def test_delete_window_expires(client, patient):
    doc_id = _doc_id(upload(client, patient))
    with SessionLocal() as db:
        db.get(Document, doc_id).upload_date = datetime.now(timezone.utc) - timedelta(days=365)
        db.commit()
    r = _delete(client, patient, doc_id)
    assert r.status_code == 403 and r.json()["detail"]["code"] == "DELETE_WINDOW_EXPIRED"


def test_doctor_cannot_delete_after_consent_is_withdrawn(client, doctor, patient):
    doc_id = _doc_id(upload(client, doctor, patient_id="P001"))
    assert client.delete("/patients/P001/consent/D001", headers=patient).status_code == 200
    assert _delete(client, doctor, doc_id).status_code == 403


def test_patient_cannot_delete_a_document_now_on_another_record(client, patient):
    doc_id = _doc_id(upload(client, patient))
    with SessionLocal() as db:
        d = db.get(Document, doc_id)
        d.patient_id, d.record_id = "P002", None
        db.commit()
    assert _delete(client, patient, doc_id).status_code == 403


def test_admin_needs_a_reason_to_delete(client, admin, patient):
    doc_id = _doc_id(upload(client, patient))
    r = _delete(client, admin, doc_id, reason="dup")
    assert r.status_code == 422 and r.json()["detail"]["code"] == "ADMIN_REASON_REQUIRED"


def test_admin_delete_succeeds_even_if_file_and_vectors_cleanup_fail(client, admin, patient, monkeypatch):
    doc_id = _doc_id(upload(client, patient))

    class BrokenStorage:
        def delete(self, key):
            raise OSError("gone")

    def broken_vectors(document_id):
        raise VectorStoreError("down")

    monkeypatch.setattr(documents, "get_storage", lambda: BrokenStorage())
    monkeypatch.setattr(documents.vector_store, "delete_document", broken_vectors)
    r = _delete(client, admin, doc_id, reason="Uploaded to the wrong patient by mistake")
    assert r.status_code == 200
    with SessionLocal() as db:
        assert db.get(Document, doc_id) is None


def test_delete_service_needs_existing_document(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        delete_document(db, _user(db, "admin@ddht.demo"), "DOC-NOPE", "a long enough reason")
    assert e.value.code == "DOCUMENT_NOT_FOUND"


# --- PDF reading (app/shared/document_processing.py) -------------------------------------------------
def test_upload_without_file_name_is_rejected():
    with pytest.raises(AppError) as e:
        dp.validate_upload(None, "application/pdf", pdf_bytes(), 10_000_000)
    assert e.value.code == "UPLOAD_INVALID_FILENAME"


class FakePdf:
    def __init__(self, *, encrypted=False, pages=1, broken=False):
        self.needs_pass, self.is_encrypted, self.page_count, self.broken = False, encrypted, pages, broken

    def __iter__(self):
        if self.broken:
            raise RuntimeError("bad page")
        return iter([])

    def close(self):
        pass


@pytest.mark.parametrize("fake, code", [
    (FakePdf(encrypted=True), "PDF_ENCRYPTED"),
    (FakePdf(pages=0), "PDF_CORRUPT"),
    (FakePdf(broken=True), "PDF_EXTRACTION_FAILED"),
])
def test_unreadable_pdfs_are_rejected_with_a_reason(monkeypatch, fake, code):
    monkeypatch.setattr(dp.fitz, "open", lambda **kw: fake)
    with pytest.raises(AppError) as e:
        dp.extract_pdf_text(b"%PDF-1.4")
    assert e.value.code == code
