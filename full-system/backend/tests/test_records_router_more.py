"""Unit tests (white box) for the records API and app settings.

Files under test: app/modules/records/router.py, app/core/config.py (Anmol).
Each test covers one branch that the older tests did not reach.
"""

import pytest
from pydantic import ValidationError

from app.core.config import Settings

RECORD = {"record_type": "CONSULTATION", "title": "Follow-up visit", "record_date": "2026-09-10",
          "description": "Blood pressure re-checked."}


# --- GET /patients: who sees which list ---------------------------------------------------------
def test_patient_sees_only_their_own_entry(client, patient):
    r = client.get("/patients", headers=patient)
    assert r.status_code == 200
    assert [p["id"] for p in r.json()] == ["P001"]


def test_admin_sees_every_patient_with_email_and_status(client, admin):
    rows = client.get("/patients", headers=admin).json()
    assert [p["id"] for p in rows] == ["P001", "P002", "P003"]
    assert all("email" in p and p["is_active"] is True for p in rows)


def test_admin_can_search_patients_by_name(client, admin):
    rows = client.get("/patients", headers=admin, params={"q": "priya"}).json()
    assert [p["id"] for p in rows] == ["P002"]


# --- Access check and profile ---------------------------------------------------------------------
def test_access_check_for_unknown_patient_is_404(client, doctor):
    r = client.get("/patients/P999/access", headers=doctor)
    assert r.status_code == 404
    assert r.json()["detail"]["code"] == "PATIENT_NOT_FOUND"


def test_admin_reads_patient_identity_only(client, admin):
    body = client.get("/patients/P001", headers=admin).json()
    assert body["id"] == "P001" and body["email"] == "patient@ddht.demo"
    assert "blood_group" not in body  # identity only, no medical details


def test_admin_reading_unknown_patient_is_404(client, admin):
    r = client.get("/patients/P999", headers=admin)
    assert r.status_code == 404


# --- Records ------------------------------------------------------------------------------------
def test_unknown_record_type_filter_is_rejected(client, patient):
    r = client.get("/patients/P001/records", headers=patient, params={"record_type": "NOT_A_TYPE"})
    assert r.status_code == 422
    assert r.json()["detail"]["code"] == "INVALID_RECORD_TYPE"


def test_doctor_creates_record_linked_to_their_hospital(client, doctor):
    r = client.post("/patients/P001/records", headers=doctor, json=RECORD)
    assert r.status_code == 201
    rec = r.json()
    assert rec["patient_id"] == "P001" and rec["status"] == "ACTIVE"
    assert rec["doctor"]["id"] == "D001" and rec["hospital"]["id"] == "H001"


def test_patient_creates_own_record_without_doctor(client, patient):
    rec = client.post("/patients/P001/records", headers=patient, json=RECORD).json()
    assert rec["doctor"] is None and rec["hospital"] is None


def test_reading_unknown_record_is_404(client, patient):
    r = client.get("/patients/P001/records/REC-NOPE", headers=patient)
    assert r.status_code == 404
    assert r.json()["detail"]["code"] == "RECORD_NOT_FOUND"


# --- Record status changes -----------------------------------------------------------------------
def test_status_change_on_unknown_record_is_404(client, patient):
    r = client.patch("/patients/P001/records/REC-NOPE/status", headers=patient, json={"status": "ARCHIVED"})
    assert r.status_code == 404


def test_status_change_on_another_patients_record_is_404(client, patient):
    # REC-010 belongs to P002, so P001 must not be able to touch it through their own URL.
    r = client.patch("/patients/P001/records/REC-010/status", headers=patient, json={"status": "ARCHIVED"})
    assert r.status_code == 404


def test_doctor_cannot_restrict_a_record(client, doctor):
    r = client.patch("/patients/P001/records/REC-001/status", headers=doctor, json={"status": "RESTRICTED"})
    assert r.status_code == 403


def test_doctor_cannot_change_a_record_the_patient_restricted(client, patient, doctor):
    ok = client.patch("/patients/P001/records/REC-001/status", headers=patient,
                      json={"status": "RESTRICTED", "reason": "private"})
    assert ok.status_code == 200 and ok.json()["status"] == "RESTRICTED"
    r = client.patch("/patients/P001/records/REC-001/status", headers=doctor, json={"status": "ARCHIVED"})
    assert r.status_code == 403


def test_doctor_can_archive_an_unrestricted_record(client, doctor):
    r = client.patch("/patients/P001/records/REC-001/status", headers=doctor, json={"status": "ARCHIVED"})
    assert r.status_code == 200 and r.json()["status"] == "ARCHIVED"

 
# --- Settings validation (app/core/config.py) ----------------------------------------------------
def test_short_jwt_secret_is_refused():
    with pytest.raises(ValidationError, match="at least 32 characters"):
        Settings(JWT_SECRET="too-short")


def test_unknown_llm_provider_is_refused():
    with pytest.raises(ValidationError, match="LLM_PROVIDER must be one of"):
        Settings(LLM_PROVIDER="not-a-provider")


def test_placeholder_api_key_counts_as_missing():
    s = Settings(GROQ_API_KEY="your_groq_key_here", GEMINI_API_KEY="  real-key  ")
    assert s.groq_api_key is None
    assert s.gemini_api_key == "real-key"


def test_fallback_list_skips_unknown_and_duplicate_providers():
    s = Settings(LLM_PROVIDER="groq", LLM_FALLBACKS="bogus:x, groq, cerebras:model-b, cerebras:model-b")
    assert s.llm_fallback_list == ["cerebras:model-b"]
    assert s.llm_key("ollama") == "ollama"
