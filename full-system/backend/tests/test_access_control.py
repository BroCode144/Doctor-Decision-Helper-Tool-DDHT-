"""Mandatory security tests 1-4, 10, 11 and suite items 5-12, 19, 22."""

import pytest

from tests.conftest import logs

MEDICAL_ENDPOINTS = ["", "/records", "/timeline", "/diagnoses", "/prescriptions", "/consultations", "/documents"]


# --- Security Test 1: D001 + P001 (visit TRUE, consent TRUE) -> 200 ----------
@pytest.mark.parametrize("suffix", MEDICAL_ENDPOINTS)
def test_authorized_doctor_access_granted(client, doctor, suffix):
    r = client.get(f"/patients/P001{suffix}", headers=doctor)
    assert r.status_code == 200, r.text


def test_access_check_endpoint_granted(client, doctor):
    r = client.get("/patients/P001/access", headers=doctor)
    assert r.json()["access"] == {
        "status": "AUTHORIZED", "granted": True, "doctor_id": "D001", "patient_id": "P001",
        "previous_visit": True, "consent": True, "doctor_verified": True, "reason": None,
    }


# --- Security Test 2 & 4: D001 + P002 (visit TRUE, consent FALSE) -> 403 ------
@pytest.mark.parametrize("suffix", MEDICAL_ENDPOINTS)
def test_denied_without_authorization(client, doctor, suffix):
    r = client.get(f"/patients/P002{suffix}", headers=doctor)
    assert r.status_code == 403
    detail = r.json()["detail"]
    assert detail["message"] == "ACCESS DENIED"
    assert detail["reason"] == "Patient has not authorized this doctor."
    # no medical data leaks in the error body
    assert "Allergic" not in r.text and "Cetirizine" not in r.text


# --- Security Test 3: D001 + P003 (visit FALSE, consent TRUE) -> 200 ----------
# Consent alone decides access, so a patient can share their records with a doctor they have not seen yet.
@pytest.mark.parametrize("suffix", MEDICAL_ENDPOINTS)
def test_consent_without_previous_visit_gives_access(client, doctor, suffix):
    r = client.get(f"/patients/P003{suffix}", headers=doctor)
    assert r.status_code == 200, r.text
    access = client.get("/patients/P003/access", headers=doctor).json()["access"]
    assert access["granted"] is True and access["previous_visit"] is False and access["consent"] is True


def test_denied_when_both_false(client):
    from tests.conftest import login

    h = login(client, "anjali@ddht.demo", "doctor123")  # D002 has neither visit nor consent for P003
    r = client.get("/patients/P003/records", headers=h)
    assert r.status_code == 403
    access = r.json()["detail"]["access"]
    assert access["previous_visit"] is False and access["consent"] is False


def test_unverified_doctor_denied_even_with_visit_and_consent(client, admin):
    from tests.conftest import login

    h = login(client, "vikram@ddht.demo", "doctor123")  # D003 PENDING verification
    r = client.get("/patients/P003/records", headers=h)
    assert r.status_code == 403
    assert "verified" in r.json()["detail"]["reason"]
    # Admin verifies -> access granted immediately (suite item 21)
    assert client.post("/admin/doctors/D003/verify", headers=admin, json={"status": "VERIFIED"}).status_code == 200
    assert client.get("/patients/P003/records", headers=h).status_code == 200
    assert logs(client, admin, action="DOCTOR_VERIFIED")


# --- Security Test 10: revoke -> immediate loss --------------------------
def test_consent_revoke_immediately_denies(client, doctor, patient, admin):
    assert client.get("/patients/P001/records", headers=doctor).status_code == 200
    r = client.delete("/patients/P001/consent/D001", headers=patient)
    assert r.status_code == 200 and r.json()["access"]["granted"] is False
    r = client.get("/patients/P001/records", headers=doctor)
    assert r.status_code == 403
    assert r.json()["detail"]["reason"] == "Patient has not authorized this doctor."
    assert client.post("/ai/patients/P001/summary", headers=doctor).status_code == 403
    assert logs(client, admin, action="CONSENT_REVOKED")[0]["patient_id"] == "P001"


# --- Security Test 11: grant -> access if previous visit -------------------
def test_consent_grant_and_revoke_decide_access(client, doctor, patient2, patient3, admin):
    assert client.get("/patients/P002/records", headers=doctor).status_code == 403
    r = client.post("/patients/P002/consent/D001", headers=patient2)
    assert r.status_code == 200 and r.json()["access"]["granted"] is True
    assert client.get("/patients/P002/records", headers=doctor).status_code == 200
    # P003 has no previous visit with D001: consent alone gives access, and revoking it takes access away.
    assert client.get("/patients/P003/records", headers=doctor).status_code == 200
    client.delete("/patients/P003/consent/D001", headers=patient3)
    r = client.get("/patients/P003/records", headers=doctor)
    assert r.status_code == 403 and r.json()["detail"]["reason"] == "Patient has not authorized this doctor."
    assert logs(client, admin, action="CONSENT_GRANTED") and logs(client, admin, action="CONSENT_REVOKED")


def test_consent_view_shows_status_and_timestamps(client, patient):
    rows = client.get("/patients/P001/consent", headers=patient).json()
    raj = next(r for r in rows if r["doctor"]["id"] == "D001")
    assert raj["consent_status"] == "GRANTED" and raj["granted_at"] and raj["previous_visit"] and raj["has_access"]
    client.delete("/patients/P001/consent/D001", headers=patient)
    raj = next(r for r in client.get("/patients/P001/consent", headers=patient).json() if r["doctor"]["id"] == "D001")
    assert raj["consent_status"] == "REVOKED" and raj["revoked_at"] and not raj["has_access"]


def test_patient_cannot_manage_another_patients_consent(client, patient):
    assert client.post("/patients/P002/consent/D001", headers=patient).status_code == 403
    assert client.delete("/patients/P002/consent/D002", headers=patient).status_code == 403


# --- 5 / 12: patient own records & isolation ------------------------------
def test_patient_sees_own_records(client, patient):
    recs = client.get("/patients/P001/records", headers=patient).json()
    assert recs and all(r["patient_id"] == "P001" for r in recs)
    tl = client.get("/patients/P001/timeline", headers=patient).json()
    assert tl and tl == sorted(tl, key=lambda e: (e["date"], e["id"]), reverse=True)


@pytest.mark.parametrize("suffix", MEDICAL_ENDPOINTS)
def test_patient_data_isolation(client, patient, suffix):
    r = client.get(f"/patients/P002{suffix}", headers=patient)
    assert r.status_code == 403


def test_patient_cannot_read_other_patients_document(client, patient):
    assert client.get("/documents/DOC-006", headers=patient).status_code == 403
    assert client.get("/documents/DOC-006/download", headers=patient).status_code == 403


def test_doctor_search_exposes_no_medical_data(client, doctor):
    rows = client.get("/patients", headers=doctor, params={"q": "a"}).json()  # <2 chars -> linked patients
    rows = client.get("/patients", headers=doctor, params={"q": "Pa"}).json()
    assert {r["id"] for r in rows} >= {"P003"}
    for r in rows:
        assert set(r) == {"id", "name", "gender", "access", "consent_request"}


def test_admin_cannot_read_patient_medical_data(client, admin):
    for suffix in MEDICAL_ENDPOINTS[1:]:
        assert client.get(f"/patients/P001{suffix}", headers=admin).status_code == 403
    assert client.get("/documents/DOC-001", headers=admin, params={"include_text": True}).status_code == 403
    assert client.get("/documents/DOC-001/download", headers=admin).status_code == 403


# --- 19: record preservation ---------------------------------------------
def test_records_cannot_be_deleted(client, patient):
    assert client.delete("/patients/P001/records/REC-001", headers=patient).status_code == 405
    assert client.delete("/patients/P001/records", headers=patient).status_code == 405
    r = client.patch("/patients/P001/records/REC-001/status", headers=patient, json={"status": "RESTRICTED", "reason": "wrong date"})
    assert r.status_code == 200 and r.json()["status"] == "RESTRICTED"
    # "Disputed" was removed: a wrong record is restricted (hidden) instead
    assert client.patch("/patients/P001/records/REC-001/status", headers=patient, json={"status": "DISPUTED"}).status_code == 422
    assert any(x["id"] == "REC-001" for x in client.get("/patients/P001/records", headers=patient).json())


def test_restricted_record_hidden_from_doctor(client, patient, doctor):
    client.patch("/patients/P001/records/REC-004/status", headers=patient, json={"status": "RESTRICTED"})
    ids = {r["id"] for r in client.get("/patients/P001/records", headers=doctor).json()}
    assert "REC-004" not in ids
    docs = {d["id"] for d in client.get("/patients/P001/documents", headers=doctor).json()}
    assert "DOC-002" not in docs
    assert client.get("/documents/DOC-002", headers=doctor).status_code == 404
    # patient still sees it
    assert "REC-004" in {r["id"] for r in client.get("/patients/P001/records", headers=patient).json()}


# --- 22: access logging ---------------------------------------------------
def test_access_granted_and_denied_are_logged(client, doctor, admin):
    client.get("/patients/P001/records", headers=doctor)
    client.get("/patients/P002/records", headers=doctor)
    granted = logs(client, admin, action="ACCESS_GRANTED", patient_id="P001")
    denied = logs(client, admin, action="ACCESS_DENIED", patient_id="P002")
    assert granted and granted[0]["user_role"] == "DOCTOR"
    assert denied and denied[0]["reason"] == "Patient has not authorized this doctor."
    assert denied[0]["timestamp"]


def test_doctor_sees_only_own_logs_patient_sees_logs_about_self(client, doctor, patient):
    client.get("/patients/P001/records", headers=doctor)
    mine = client.get("/access-logs", headers=doctor).json()
    assert mine and all(l["user_role"] == "DOCTOR" for l in mine)
    about_me = client.get("/access-logs", headers=patient).json()
    assert about_me and all(l["patient_id"] == "P001" for l in about_me)
