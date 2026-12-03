"""Access security tests (PNFR-02, PNFR-09): roles cannot open other roles' pages, and data stays with the right patient.

Part of the non-functional tests; see testing/5_non_functional_testing/NFR_TEST_REPORT.md.
"""
import pytest

from tests.conftest import upload


# --- PNFR-02 Authorization (roles) --------------------------------------------

@pytest.mark.parametrize("path", ["/admin/users", "/admin/stats"])
def test_pnfr02_patient_and_doctor_cannot_open_admin_pages(client, patient, doctor, path):
    assert client.get(path, headers=patient).status_code == 403
    assert client.get(path, headers=doctor).status_code == 403


def test_pnfr02_patient_sees_only_log_entries_about_themselves(client, patient):
    entries = client.get("/access-logs", headers=patient, params={"limit": 200}).json()
    assert entries and all(e["patient_id"] in ("P001", None) for e in entries)
    assert not any(e["patient_id"] == "P002" for e in entries)


# --- PNFR-09 Data integrity -------------------------------------------------------

def test_pnfr09_uploaded_document_is_stored_under_the_right_patient(client, patient, patient2):
    before_p2 = client.get("/patients/P002/documents", headers=patient2).json()
    r = upload(client, patient, title="NFR integrity check", document_date="2026-11-30")
    assert r.status_code == 201, r.text
    doc = r.json()["document"]
    mine = {d["id"]: d for d in client.get("/patients/P001/documents", headers=patient).json()}
    assert doc["id"] in mine
    assert mine[doc["id"]]["title"] == "NFR integrity check" and mine[doc["id"]]["document_date"] == "2026-11-30"
    assert client.get("/patients/P002/documents", headers=patient2).json() == before_p2  # nobody else got it
