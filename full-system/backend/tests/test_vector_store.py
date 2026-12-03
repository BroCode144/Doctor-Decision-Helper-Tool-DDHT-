"""Unit tests (white box) for patient-filtered vector search and the AI endpoints' error handling.

Files under test: app/modules/ai/vector_store.py, app/modules/ai/router.py (Sriram).
The key rule: a search can only ever return chunks of the one authorised patient.
"""

import sys

import pytest
from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import User
from app.modules.ai import router as ai_router
from app.modules.ai import vector_store
from app.modules.ai.embeddings import EmbeddingError
from app.modules.ai.vector_store import VectorStoreError
from app.shared.access_control import resolve_patient_context


def _ctx(email, patient_id):
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == email))
        return resolve_patient_context(db, u, patient_id, "test", log_grant=False)


def _index(patient_id, document_id, chunks):
    return vector_store.index_chunks(patient_id=patient_id, document_id=document_id, record_id=None,
                                     record_type="LAB_REPORT", date="2026-09-01", title="Test", chunks=chunks)


class BrokenCollection:
    """A Chroma collection where every call fails."""

    def __getattr__(self, name):
        def fail(*a, **k):
            raise RuntimeError("chroma is down")
        return fail


# --- Normal use ---------------------------------------------------------------------------------------
def test_search_returns_only_the_authorised_patients_chunks(client):
    _index("P001", "VS-A", ["Rahul haemoglobin 13.1 g/dL"])
    _index("P002", "VS-B", ["Priya haemoglobin 11.2 g/dL"])
    hits = vector_store.query(_ctx("patient@ddht.demo", "P001"), "haemoglobin", k=50)
    assert hits and {h.patient_id for h in hits} == {"P001"}
    assert "VS-B" not in {h.document_id for h in hits}


def test_reindexing_a_document_replaces_its_old_chunks(client):
    _index("P001", "VS-C", ["old text one", "old text two"])
    before = vector_store.count_for_patient("P001")
    assert _index("P001", "VS-C", ["new text"]) == 1
    assert vector_store.count_for_patient("P001") == before - 1


def test_deleting_a_document_removes_all_its_chunks(client):
    _index("P003", "VS-D", ["knee scan text", "second chunk"])
    before = vector_store.count_for_patient("P003")
    vector_store.delete_document("VS-D")
    assert vector_store.count_for_patient("P003") == before - 2


def test_empty_document_stores_nothing(client):
    assert _index("P001", "VS-E", []) == 0


def test_search_without_authorised_context_is_refused():
    with pytest.raises(PermissionError):
        vector_store.query("P001", "anything", k=3)  # a plain id is not an authorised context


# --- Belt and braces: a wrong patient's hit is dropped even if Chroma returns it ------------------------
def test_hit_for_another_patient_is_dropped(client, monkeypatch):
    class LeakyCollection:
        def query(self, **kw):
            meta = lambda pid: {"patient_id": pid, "document_id": "X", "chunk_index": 0}  # noqa: E731
            return {"documents": [["mine", "not mine"]], "metadatas": [[meta("P001"), meta("P002")]],
                    "distances": [[0.1, 0.2]]}

    ctx = _ctx("patient@ddht.demo", "P001")
    monkeypatch.setattr(vector_store, "_collection", lambda: LeakyCollection())
    hits = vector_store.query(ctx, "x", k=2)
    assert [h.text for h in hits] == ["mine"]


# --- Failures become a clear VectorStoreError ----------------------------------------------------------
def test_chroma_not_installed_gives_vector_store_error(monkeypatch):
    vector_store._client.cache_clear()
    monkeypatch.setitem(sys.modules, "chromadb", None)  # import chromadb now fails
    try:
        with pytest.raises(VectorStoreError):
            vector_store._client()
    finally:
        vector_store._client.cache_clear()


def test_collection_failure_gives_vector_store_error(monkeypatch):
    class BadClient:
        def get_or_create_collection(self, **kw):
            raise RuntimeError("disk full")

    monkeypatch.setattr(vector_store, "_client", lambda: BadClient())
    with pytest.raises(VectorStoreError):
        vector_store._collection()


def test_store_errors_are_passed_on_unchanged(monkeypatch):
    def down():
        raise VectorStoreError("down")

    monkeypatch.setattr(vector_store, "_client", down)
    for call in (vector_store._collection, vector_store.reset_collection):
        with pytest.raises(VectorStoreError, match="down"):
            call()
    monkeypatch.setattr(vector_store, "_collection", down)
    with pytest.raises(VectorStoreError, match="down"):
        _index("P001", "VS-F", ["text"])
    with pytest.raises(VectorStoreError, match="down"):
        vector_store.delete_document("VS-F")


@pytest.mark.parametrize("call", [
    lambda: _index("P001", "VS-G", ["text"]),
    lambda: vector_store.delete_document("VS-G"),
    lambda: vector_store.count_for_patient("P001"),
])
def test_broken_collection_gives_vector_store_error(monkeypatch, call):
    monkeypatch.setattr(vector_store, "_collection", lambda: BrokenCollection())
    with pytest.raises(VectorStoreError):
        call()


def test_broken_search_gives_vector_store_error(client, monkeypatch):
    ctx = _ctx("patient@ddht.demo", "P001")
    monkeypatch.setattr(vector_store, "_collection", lambda: BrokenCollection())
    with pytest.raises(VectorStoreError):
        vector_store.query(ctx, "x", k=2)


def test_embedding_failure_during_search_is_passed_on(client, monkeypatch):
    class DeadEmbedder:
        def embed(self, texts):
            raise EmbeddingError("embedding service down")

    ctx = _ctx("patient@ddht.demo", "P001")
    monkeypatch.setattr(vector_store, "get_embedding_provider", lambda: DeadEmbedder())
    with pytest.raises(EmbeddingError):
        vector_store.query(ctx, "x", k=2)


# --- AI endpoints turn each failure into a clear 503 ---------------------------------------------------
@pytest.mark.parametrize("error, code", [
    (EmbeddingError("down"), "EMBEDDING_UNAVAILABLE"),
    (VectorStoreError("down"), "VECTOR_DB_UNAVAILABLE"),
])
def test_ai_summary_reports_which_service_failed(client, doctor, monkeypatch, error, code):
    class FailingAgent:
        def __init__(self, *a):
            pass

        def summary(self):
            raise error

    monkeypatch.setattr(ai_router, "DDHTAgent", FailingAgent)
    r = client.post("/ai/patients/P001/summary", headers=doctor)
    assert r.status_code == 503 and r.json()["detail"]["code"] == code


def test_comparing_a_report_with_itself_is_refused(client, doctor):
    r = client.post("/ai/patients/P001/compare", headers=doctor, json={"document_a_id": "DOC-001", "document_b_id": "DOC-001"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "SAME_REPORT"
