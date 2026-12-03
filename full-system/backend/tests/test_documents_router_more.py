"""Unit tests (white box) for the document API, the medical-content check, file storage and booking intake.

Files under test: app/modules/records/documents_router.py, app/modules/records/medical_check.py,
app/shared/storage.py, app/modules/booking/intake.py (Parth).
"""

from types import SimpleNamespace

import pytest

from app.db.session import SessionLocal
from app.models import Appointment, Document
from app.modules.booking import intake
from app.modules.records import medical_check
from app.shared import storage
from app.shared.storage import LocalStorage, StorageError
from tests.conftest import upload


def _doc_id(r):
    assert r.status_code == 201, r.text
    return r.json()["document"]["id"]


# --- Listing documents --------------------------------------------------------------------------------
def test_admin_cannot_list_patient_documents(client, admin):
    r = client.get("/documents", headers=admin)
    assert r.status_code == 403 and r.json()["detail"]["code"] == "FORBIDDEN_ROLE"


def test_patient_lists_own_documents_by_default(client, patient):
    rows = client.get("/documents", headers=patient).json()
    assert rows and {d["patient_id"] for d in rows} == {"P001"}


def test_doctor_must_say_which_patient(client, doctor):
    r = client.get("/documents", headers=doctor)
    assert r.status_code == 422 and r.json()["detail"]["code"] == "PATIENT_REQUIRED"
    assert client.get("/documents", headers=doctor, params={"patient_id": "P001"}).status_code == 200


# --- Administrative documents and admin access -------------------------------------------------------
def test_only_admins_can_open_administrative_documents(client, admin, patient):
    doc_id = _doc_id(upload(client, admin, category="ADMINISTRATIVE", title="Hospital licence"))
    assert client.get(f"/documents/{doc_id}", headers=admin).status_code == 200
    r = client.get(f"/documents/{doc_id}", headers=patient)
    assert r.status_code == 403 and r.json()["detail"]["code"] == "FORBIDDEN"


def test_admin_sees_patient_document_details_but_not_its_contents(client, admin, patient):
    doc_id = _doc_id(upload(client, patient))
    assert client.get(f"/documents/{doc_id}", headers=admin).status_code == 200
    assert client.get(f"/documents/{doc_id}", headers=admin, params={"include_text": True}).status_code == 403


# --- Download and delete ------------------------------------------------------------------------------
def test_download_when_stored_file_is_missing_is_404(client, patient):
    doc_id = _doc_id(upload(client, patient))
    with SessionLocal() as db:
        storage.get_storage().delete(db.get(Document, doc_id).storage_path)
    r = client.get(f"/documents/{doc_id}/download", headers=patient)
    assert r.status_code == 404 and r.json()["detail"]["code"] == "FILE_MISSING"


def test_delete_message_says_whether_the_record_went_too(client, patient):
    doc_id = _doc_id(upload(client, patient))
    r = client.delete(f"/documents/{doc_id}", headers=patient)
    assert r.json()["message"] == "Document and its record deleted."
    kept = _doc_id(upload(client, patient, record_id="REC-001"))
    assert client.delete(f"/documents/{kept}", headers=patient).json()["message"] == "Document deleted."


# --- Re-indexing a document for AI search -------------------------------------------------------------
def test_reindex_unknown_document_is_404(client, admin):
    assert client.post("/documents/DOC-NOPE/reindex", headers=admin).status_code == 404


def test_document_without_text_cannot_be_reindexed(client, admin):
    doc_id = _doc_id(upload(client, admin, category="ADMINISTRATIVE"))
    r = client.post(f"/documents/{doc_id}/reindex", headers=admin)
    assert r.status_code == 422 and r.json()["detail"]["code"] == "NOT_INDEXABLE"


def test_doctor_with_access_can_reindex(client, doctor):
    doc_id = _doc_id(upload(client, doctor, patient_id="P001"))
    r = client.post(f"/documents/{doc_id}/reindex", headers=doctor)
    assert r.status_code == 200 and r.json()["index_status"] == "INDEXED"


def test_admin_reindex_is_logged(client, admin, patient):
    doc_id = _doc_id(upload(client, patient))
    assert client.post(f"/documents/{doc_id}/reindex", headers=admin).status_code == 200
    rows = client.get("/access-logs", headers=admin, params={"action": "ADMIN_OPERATION"}).json()
    assert any(r.get("resource_type") == "document_reindex" for r in rows)


# --- medical_check.py --------------------------------------------------------------------------------
def test_mixed_text_is_unsure_not_rejected():
    text = "Doctor visit notes. Patient feeling better. " * 2  # one medical sign, no lab values, short
    assert medical_check.judge_text(text, "pdf text").status == "UNSURE"


def _reader_on(monkeypatch):
    monkeypatch.setattr(medical_check, "get_settings", lambda: SimpleNamespace(
        medical_check_reader="medgemma", ollama_base_url="http://localhost:11434/v1"))


def test_local_reader_text_is_cleaned(monkeypatch):
    _reader_on(monkeypatch)
    seen = {}

    def fake_post(url, **kw):
        seen["url"] = url
        return SimpleNamespace(raise_for_status=lambda: None,
                               json=lambda: {"message": {"content": "<start_of_image>Hemoglobin 13 g/dL"}})

    monkeypatch.setattr(medical_check.httpx, "post", fake_post)
    assert medical_check._read_image(b"png") == "Hemoglobin 13 g/dL"
    assert seen["url"] == "http://localhost:11434/api/chat"  # "/v1" removed for the native API


def test_local_reader_failure_means_not_checked(monkeypatch):
    _reader_on(monkeypatch)

    def down(url, **kw):
        raise ConnectionError("not running")

    monkeypatch.setattr(medical_check.httpx, "post", down)
    assert medical_check._read_image(b"png") is None


def test_broken_pdf_has_no_first_page_image():
    assert medical_check._first_page_png(b"not a pdf") is None


# --- storage.py ---------------------------------------------------------------------------------------
def test_storage_never_leaves_its_folder(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    s = LocalStorage(tmp_path / "base")
    (s.base / "link").symlink_to(outside)  # a valid-looking key that points outside the folder
    with pytest.raises(StorageError, match="Invalid storage path"):
        s.read("link/secret.pdf")


def test_reading_missing_file_is_a_storage_error(tmp_path):
    with pytest.raises(StorageError, match="not found"):
        LocalStorage(tmp_path).read("patients/P001/missing.pdf")


def test_unknown_storage_backend_is_refused(monkeypatch):
    monkeypatch.setattr(storage, "get_settings", lambda: SimpleNamespace(storage_backend="s3"))
    with pytest.raises(RuntimeError, match="Unsupported STORAGE_BACKEND"):
        storage.get_storage.__wrapped__()


# --- intake.py ----------------------------------------------------------------------------------------
def test_appointment_without_reason_has_no_booking_entry(client):
    with SessionLocal() as db:
        assert intake._booking_entry(db, Appointment(reason=None)) is None


def test_patient_who_never_booked_has_no_summary(client):
    with SessionLocal() as db:
        assert intake.latest_from_patient(db, "P003") is None
