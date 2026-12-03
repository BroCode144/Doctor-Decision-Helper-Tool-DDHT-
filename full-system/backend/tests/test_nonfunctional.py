"""Non-functional requirement tests (error handling, record accuracy, response time).

Each test name starts with the requirement it checks (PNFR-xx, see REQUIREMENTS_CHECKLIST.md). The security tests are in
test_login_security.py (PNFR-01) and test_access_security.py (PNFR-02, PNFR-09). Requirements that are already covered by
other test files are listed in testing/5_non_functional_testing/NFR_TEST_REPORT.md.
"""
import statistics
import time

import pytest

from tests.conftest import upload


# --- PNFR-10 Error handling -----------------------------------------------------

def _no_internals(text):
    low = text.lower()
    return all(w not in low for w in ("traceback", "sqlalchemy", "psycopg", 'file "', "line "))


def test_pnfr10_unknown_page_gives_clear_404(client, patient):
    r = client.get("/no-such-endpoint", headers=patient)
    assert r.status_code == 404 and r.json()["detail"]["message"] and _no_internals(r.text)


def test_pnfr10_bad_input_gives_friendly_message_per_field(client):
    r = client.post("/auth/login", json={"email": 12345})
    body = r.json()["detail"]
    assert r.status_code == 422 and body["message"] == "Some fields are invalid."
    assert {f["field"] for f in body["fields"]} >= {"password"} and _no_internals(r.text)


def test_pnfr10_broken_json_is_refused_without_a_crash(client):
    r = client.post("/auth/login", content=b"{not json", headers={"Content-Type": "application/json"})
    assert r.status_code == 422 and _no_internals(r.text)


def test_pnfr10_wrong_file_type_upload_is_refused_with_a_reason(client, patient):
    r = upload(client, patient, data=b"MZ\x90\x00 not a medical document", filename="virus.exe", mime="application/x-msdownload")
    assert 400 <= r.status_code < 500 and r.json()["detail"]["message"] and _no_internals(r.text)


def test_pnfr10_unexpected_error_hides_details(client, patient, monkeypatch):
    """If the code crashes, the user gets a short message, never the Python error."""
    from app.modules.records import router as records_router

    def boom(*a, **k):
        raise RuntimeError("secret internal detail")

    monkeypatch.setattr(records_router.pdata, "serialize_patient", boom)
    from fastapi.testclient import TestClient
    from app.main import app
    with TestClient(app, raise_server_exceptions=False) as c:
        r = c.get("/patients", headers=patient)
    assert r.status_code == 500 and "secret internal detail" not in r.text and _no_internals(r.text)


# --- PNFR-12 Record accuracy -------------------------------------------------------

def test_pnfr12_viewing_a_record_never_changes_it(client, patient, doctor):
    first = client.get("/patients/P001/records/REC-001", headers=patient).json()
    for h in (patient, doctor, patient, doctor, patient):
        assert client.get("/patients/P001/records/REC-001", headers=h).json() == first


def test_pnfr12_status_change_is_deliberate_and_logged(client, patient, admin):
    r = client.patch("/patients/P001/records/REC-002/status", headers=patient, json={"status": "RESTRICTED", "reason": "NFR check"})
    assert r.status_code == 200 and r.json()["status"] == "RESTRICTED"
    entries = client.get("/access-logs", headers=admin, params={"limit": 50}).json()
    assert any(e["resource_id"] == "REC-002" and e["patient_id"] == "P001" for e in entries)
    assert client.patch("/patients/P001/records/REC-002/status", headers=patient, json={"status": "ACTIVE"}).json()["status"] == "ACTIVE"


# --- PNFR-08 Response time (server side, no network) --------------------------------

@pytest.mark.parametrize("path", ["/users/me", "/patients/P001/records", "/patients/P001/timeline", "/patients/P001/documents",
                                  "/appointments?scope=upcoming"])
def test_pnfr08_main_requests_answer_fast(client, patient, path):
    client.get(path, headers=patient)  # warm-up
    times = []
    for _ in range(20):
        t = time.perf_counter()
        assert client.get(path, headers=patient).status_code == 200
        times.append((time.perf_counter() - t) * 1000)
    median, worst = statistics.median(times), max(times)
    print(f"\n{path}: median {median:.1f} ms, slowest {worst:.1f} ms (20 calls)")
    assert median < 300, f"median {median:.0f} ms"
