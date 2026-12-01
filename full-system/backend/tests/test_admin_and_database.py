"""20-22 admin authorization / verification / logging + database validation."""

import pytest
from sqlalchemy import inspect, select, text
from sqlalchemy.exc import IntegrityError

from app.db.session import SessionLocal, engine
from app.models import Document, PatientDoctorConsent
from tests.conftest import logs

REQUIRED_TABLES = {
    "users", "patients", "doctors", "admins", "hospitals", "medical_records", "documents", "diagnoses",
    "prescriptions", "consultations", "doctor_patient_relationships", "patient_doctor_consent",
    "access_logs", "doctor_verification", "record_status", "consent_requests",
}


def test_admin_stats(client, admin):
    s = client.get("/admin/stats", headers=admin).json()
    assert s["users"] == 9 and s["patients"] == 3  # 8 + the reception demo account and s["doctors"] == 3
    assert s["verified_doctors"] == 2 and s["documents"] == 7 and s["records"] >= 10
    assert "recent_access" in s and "recent_uploads" in s


def test_admin_user_management_and_logging(client, admin):
    users = client.get("/admin/users", headers=admin, params={"role": "DOCTOR"}).json()
    assert {u["linked_id"] for u in users} == {"D001", "D002", "D003"}
    me = client.get("/users/me", headers=admin).json()
    assert client.patch(f"/admin/users/{me['id']}/status", headers=admin, json={"is_active": False}).status_code == 422
    assert logs(client, admin, action="ADMIN_OPERATION") is not None


def test_doctor_verification_flow(client, admin):
    pending = client.get("/admin/doctors", headers=admin, params={"status": "PENDING"}).json()
    assert [d["id"] for d in pending] == ["D003"]
    r = client.post("/admin/doctors/D003/verify", headers=admin, json={"status": "VERIFIED", "notes": "License checked"})
    assert r.json()["verification_status"] == "VERIFIED"
    hist = client.get("/admin/doctors/D003/verification-history", headers=admin).json()
    assert hist[0]["status"] == "VERIFIED" and hist[0]["reviewed_by"]
    log = logs(client, admin, action="DOCTOR_VERIFIED")[0]
    assert log["resource_id"] == "D003" and "License checked" in log["reason"]


def test_admin_records_visit_creates_previous_visit(client, admin, doctor):
    # D001 + P003: consent but no visit. A recorded visit is shown as information; consent decides access.
    assert client.get("/patients/P003/access", headers=doctor).json()["access"]["previous_visit"] is False
    r = client.post("/admin/relationships", headers=admin, json={"doctor_id": "D001", "patient_id": "P003", "visit_date": "2026-09-10"})
    assert r.status_code == 201
    access = client.get("/patients/P003/access", headers=doctor).json()["access"]
    assert access["previous_visit"] is True and access["granted"] is True


def test_admin_uploads_listing_is_metadata_only(client, admin):
    rows = client.get("/admin/uploads", headers=admin).json()
    assert len(rows) == 7 and all("extracted_text" not in r for r in rows)


def test_non_admin_cannot_use_admin_endpoints(client, doctor, patient):
    for h in (doctor, patient):
        assert client.get("/admin/stats", headers=h).status_code == 403
        assert client.post("/admin/doctors/D003/verify", headers=h, json={}).status_code == 403
        assert client.post("/admin/relationships", headers=h,
                           json={"doctor_id": "D001", "patient_id": "P003", "visit_date": "2026-01-01"}).status_code == 403


# --- Database validation --------------------------------------------------
def test_all_tables_exist(client):
    assert REQUIRED_TABLES <= set(inspect(engine).get_table_names())


def test_foreign_keys_and_indexes_exist(client):
    insp = inspect(engine)
    doc_fks = {fk["referred_table"] for fk in insp.get_foreign_keys("documents")}
    assert {"patients", "medical_records", "users"} <= doc_fks
    assert insp.get_indexes("access_logs")
    uqs = {u["name"] for u in insp.get_unique_constraints("patient_doctor_consent")}
    assert "uq_consent_patient_doctor" in uqs


def test_foreign_key_violation_rejected(client):
    with SessionLocal() as db:
        with pytest.raises(IntegrityError):
            db.execute(text("INSERT INTO medical_records (id, patient_id, record_type, title, record_date, status, created_at, updated_at) "
                            "VALUES ('REC-X', 'P999', 'OTHER', 't', '2026-01-01', 'ACTIVE', now(), now())"))
            db.commit()


def test_unique_consent_constraint(client):
    with SessionLocal() as db:
        with pytest.raises(IntegrityError):
            db.add(PatientDoctorConsent(patient_id="P001", doctor_id="D001", status="GRANTED"))
            db.commit()


def test_invalid_record_status_rejected(client):
    with SessionLocal() as db:
        with pytest.raises(IntegrityError):
            db.execute(text("UPDATE medical_records SET status='DELETED' WHERE id='REC-001'"))
            db.commit()


def test_medical_document_must_have_patient(client):
    with SessionLocal() as db:
        with pytest.raises(IntegrityError):
            db.execute(text("UPDATE documents SET patient_id=NULL WHERE id='DOC-001'"))
            db.commit()


def test_records_associated_with_correct_patients(client):
    with SessionLocal() as db:
        rows = db.execute(text(
            "SELECT count(*) FROM documents d JOIN medical_records r ON r.id = d.record_id WHERE d.patient_id <> r.patient_id"
        )).scalar()
        assert rows == 0
        assert db.get(Document, "DOC-006").patient_id == "P002"


def test_health_endpoint(client):
    r = client.get("/health")
    assert r.json()["database"] == "ok"


def test_validation_errors_are_friendly(client):
    r = client.post("/auth/login", json={"email": "not-an-email"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "VALIDATION_ERROR"


def test_cors_allows_frontend_origin(client):
    r = client.options("/auth/login", headers={"Origin": "http://localhost:5174", "Access-Control-Request-Method": "POST"})
    assert r.headers.get("access-control-allow-origin") == "http://localhost:5174"
    r = client.options("/auth/login", headers={"Origin": "http://evil.example", "Access-Control-Request-Method": "POST"})
    assert "access-control-allow-origin" not in r.headers
