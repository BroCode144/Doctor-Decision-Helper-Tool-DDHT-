"""Security tests 5, 12, 13 and suite items 23-28 (AI authorization, RAG
isolation, sources, insufficient info, comparison, endpoint security)."""

import pytest

from app.modules.ai.agent import INSUFFICIENT, is_treatment_request
from app.modules.ai.tools import Toolbox
from app.modules.ai import vector_store
from app.shared.access_control import AuthorizedPatientContext
from tests.conftest import logs, register

OTHER_PATIENT_MARKERS = ["Priya", "Cetirizine", "Allergic rhinitis", "TSH", "Aman", "ligament", "P002", "P003"]


# --- 23 / 28 / Security Test 5 --------------------------------------------
@pytest.mark.parametrize("path,body", [
    ("summary", None),
    ("ask", {"question": "What diagnoses are present?"}),
    ("compare", {"document_a_id": "DOC-006", "document_b_id": "DOC-001"}),
])
def test_unauthorized_ai_requests_rejected_and_no_data_reaches_llm(client, doctor, fake_llm, admin, path, body):
    r = client.post(f"/ai/patients/P002/{path}", headers=doctor, json=body)
    assert r.status_code == 403
    assert r.json()["detail"]["message"] == "ACCESS DENIED"
    assert fake_llm.calls == []  # nothing was sent to the model
    from tests.conftest import login

    other = login(client, "anjali@ddht.demo", "doctor123")  # D002: no consent from P003
    r = client.post(f"/ai/patients/P003/{path}", headers=other, json=body)
    assert r.status_code == 403
    assert fake_llm.calls == []
    assert logs(client, admin, action="ACCESS_DENIED", patient_id="P002")


def test_ai_requires_authentication(client):
    assert client.post("/ai/patients/P001/summary").status_code == 401


def test_ai_unavailable_returns_503_not_crash(client, doctor):
    from app.core.deps import get_llm_factory
    from app.main import app

    app.dependency_overrides.pop(get_llm_factory)  # real factory, HF_TOKEN unset in tests
    r = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What consultations are recorded?"})
    assert r.status_code == 503
    assert r.json()["detail"]["message"].startswith("AI service is currently unavailable")
    # authorization still happens BEFORE the AI availability check
    assert client.post("/ai/patients/P002/ask", headers=doctor, json={"question": "x y z"}).status_code == 403


# --- Summary / Q&A / sources (25) -------------------------------------------
def test_summary_is_grounded_with_sources(client, doctor, fake_llm, admin):
    r = client.post("/ai/patients/P001/summary", headers=doctor)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["sources"], "summary must carry sources"
    for s in body["sources"]:
        assert s["date"] and s["record_type"] and (s["record_id"] or s["document_id"])
    assert set(body["tools_used"]) >= {"record_retrieval", "timeline_retrieval", "document_retrieval", "source_lookup"}
    prompt = fake_llm.all_prompts
    assert "Essential hypertension" in prompt and "Amlodipine" in prompt
    for marker in OTHER_PATIENT_MARKERS:
        assert marker not in prompt, f"{marker} leaked into P001's AI context"
    assert logs(client, admin, action="AI_SUMMARY")[0]["result"] == "SUCCESS"


def test_ask_returns_answer_with_cited_sources(client, doctor, fake_llm, admin):
    r = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What previous consultations are recorded?"})
    assert r.status_code == 200
    body = r.json()
    cited = {s["ref"] for s in body["sources"]}
    assert cited and all(f"[{ref}]" in body["answer"] for ref in cited)
    assert logs(client, admin, action="AI_QUERY")[0]["patient_id"] == "P001"


def test_rag_retrieves_lab_values_from_pdf(client, doctor, fake_llm):
    client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What was the LDL cholesterol value?"})
    prompt = fake_llm.all_prompts
    assert "LDL cholesterol" in prompt and "Excerpt from document" in prompt


# --- 26 / Security Test 13 ----------------------------------------------------
def test_insufficient_information_from_model(client, doctor, fake_llm):
    fake_llm.force_insufficient = True
    r = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What was the patient's MRI brain result?"})
    body = r.json()
    assert body["insufficient_information"] is True
    assert body["answer"] == INSUFFICIENT and body["sources"] == []


def test_insufficient_information_when_no_records(client, doctor, fake_llm, admin):
    # New patient with a previous visit + consent but no records -> deterministic answer, no LLM call.
    from tests.conftest import login

    register(client, {"email": "empty@ddht.demo", "password": "secret123", "full_name": "Empty Chart", "role": "PATIENT"})
    ph = login(client, "empty@ddht.demo", "secret123")
    pid = client.get("/users/me", headers=ph).json()["patient_id"]
    client.post("/admin/relationships", headers=admin, json={"doctor_id": "D001", "patient_id": pid, "visit_date": "2026-09-01"})
    client.post(f"/patients/{pid}/consent/D001", headers=ph)
    r = client.post(f"/ai/patients/{pid}/ask", headers=doctor, json={"question": "What diagnoses are present?"})
    assert r.status_code == 200
    assert r.json()["answer"] == INSUFFICIENT and fake_llm.calls == []


# --- AI safety ----------------------------------------------------------------
def test_prescribing_request_refused(client, doctor, fake_llm):
    r = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What medication should I prescribe?"})
    body = r.json()
    assert body["safety_refusal"] is True and "does not generate" in body["answer"]
    assert fake_llm.calls == []


@pytest.mark.parametrize("q,expected", [
    ("What medication should I prescribe?", True),
    ("Should I increase the amlodipine dose?", True),
    ("Recommend a treatment for his hypertension", True),
    ("What is the best treatment?", True),
    ("What prescriptions were recorded during the last consultation?", False),
    ("What disease does this patient have?", False),
    ("Summarize the laboratory reports.", False),
])
def test_treatment_request_classifier(q, expected):
    assert is_treatment_request(q) is expected


def test_system_prompt_forbids_diagnosis_and_requires_documented_labels(client, doctor, fake_llm):
    client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What disease does this patient have?"})
    system = fake_llm.calls[0][0]
    assert "DOCUMENTED" in system and "INFERRED / NOT AVAILABLE" in system and "NOT a doctor" in system


# --- 24 / Security Test 12: RAG isolation -----------------------------------
def test_vector_retrieval_requires_authorized_context(client):
    with pytest.raises(PermissionError):
        vector_store.query("P001", "cholesterol", 5)  # raw id, no context
    with pytest.raises(RuntimeError):
        AuthorizedPatientContext(patient_id="P002", actor=None, purpose="hack")  # cannot be forged
    with pytest.raises(PermissionError):
        Toolbox(db=None, ctx="P002")


def test_rag_results_are_patient_specific(client, doctor, fake_llm):
    # "TSH" only exists in P002's documents; P001 retrieval must never surface it.
    client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What is the TSH free T4 thyroid value?"})
    prompt = fake_llm.all_prompts
    assert "TSH" not in prompt.split("QUESTION FROM THE DOCTOR")[1].split("CONTEXT:")[1]
    assert "DOC-006" not in prompt


def test_vector_query_filters_by_patient(client):
    from app.db.session import SessionLocal
    from app.models import User
    from app.shared.access_control import resolve_patient_context
    from sqlalchemy import select

    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "doctor@ddht.demo"))
        ctx = resolve_patient_context(db, u, "P001", "test")
        hits = vector_store.query(ctx, "thyroid TSH knee MRI ligament", 20)
    assert hits and {h.patient_id for h in hits} == {"P001"}


# --- 27: report comparison ----------------------------------------------------
def test_report_comparison_authorized(client, doctor, fake_llm, admin):
    r = client.post("/ai/patients/P001/compare", headers=doctor, json={"document_a_id": "DOC-002", "document_b_id": "DOC-004"})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["report_a"]["document_id"] == "DOC-002" and body["report_b"]["document_id"] == "DOC-004"
    assert "232 mg/dL" in body["report_a"]["text"] and "205 mg/dL" in body["report_b"]["text"]
    assert {s["document_id"] for s in body["sources"]} == {"DOC-002", "DOC-004"}
    assert logs(client, admin, action="REPORT_COMPARISON")[0]["result"] == "SUCCESS"


def test_report_comparison_rejects_other_patients_document(client, doctor, fake_llm):
    # DOC-006 belongs to P002; comparing it under P001 must fail and not leak
    r = client.post("/ai/patients/P001/compare", headers=doctor, json={"document_a_id": "DOC-002", "document_b_id": "DOC-006"})
    assert r.status_code == 404
    assert fake_llm.calls == [] and "TSH" not in r.text


def test_report_comparison_unauthorized_patient(client, doctor2, patient, fake_llm):
    client.delete("/patients/P001/consent/D002", headers=patient)
    r = client.post("/ai/patients/P001/compare", headers=doctor2, json={"document_a_id": "DOC-002", "document_b_id": "DOC-004"})
    assert r.status_code == 403 and fake_llm.calls == []


def test_restricted_records_never_reach_ai(client, doctor, patient, fake_llm):
    client.patch("/patients/P001/records/REC-008/status", headers=patient, json={"status": "RESTRICTED"})
    client.post("/ai/patients/P001/summary", headers=doctor)
    client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "dengue platelet discharge"})
    assert "Dengue" not in fake_llm.all_prompts and "DOC-005" not in fake_llm.all_prompts


def test_grouped_citations_are_all_attributed(client, doctor, fake_llm):
    fake_llm.complete = lambda system, user, max_tokens=900: "DOCUMENTED: facts [S1, S2] and [S3]"
    body = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What consultations are recorded?"}).json()
    assert {s["ref"] for s in body["sources"]} == {"S1", "S2", "S3"}


def test_answer_with_partial_insufficiency_note_is_kept(client, doctor, fake_llm):
    note = ("DOCUMENTED: Essential hypertension [S1]. For any other conditions, the available patient records "
            "do not contain sufficient information to answer this question.")
    fake_llm.complete = lambda system, user, max_tokens=900: note
    body = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What diagnoses are present?"}).json()
    assert body["insufficient_information"] is False and body["answer"] == note and body["sources"]
