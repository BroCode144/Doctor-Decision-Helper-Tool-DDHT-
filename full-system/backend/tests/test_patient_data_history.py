"""Unit tests (white box) for access control, patient data and health history.

Files under test: app/shared/access_control.py, app/modules/records/patient_data.py,
app/modules/records/history.py (Ram).
"""

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import Document, Role, User
from app.modules.records import history
from app.modules.records import patient_data as pdata
from app.shared.access_control import check_doctor_patient_access, resolve_patient_context
from tests.conftest import upload


def _user(db, email):
    return db.scalar(select(User).where(User.email == email))


# --- check_doctor_patient_access: every "no" has a reason --------------------------------------------
def test_unknown_doctor_is_404(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        check_doctor_patient_access(db, "D999", "P001")
    assert e.value.code == "DOCTOR_NOT_FOUND"


def test_unknown_patient_is_404(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        check_doctor_patient_access(db, "D001", "P999")
    assert e.value.code == "PATIENT_NOT_FOUND"


def test_doctor_account_with_wrong_role_is_refused(client):
    with SessionLocal() as db:
        _user(db, "doctor@ddht.demo").role = Role.ADMIN
        db.commit()
        d = check_doctor_patient_access(db, "D001", "P001")
    assert d.granted is False and d.reason == "User is not a doctor."


def test_deactivated_doctor_is_refused_even_with_consent(client):
    with SessionLocal() as db:
        _user(db, "doctor@ddht.demo").is_active = False
        db.commit()
        d = check_doctor_patient_access(db, "D001", "P001")
    assert d.granted is False and d.consent is True
    assert "inactive" in d.reason.lower() or "deactivated" in d.reason.lower()


def test_consent_and_verified_doctor_gets_access(client):
    with SessionLocal() as db:
        d = check_doctor_patient_access(db, "D001", "P001")
    assert d.granted is True and d.reason is None and d.previous_visit is True


# --- resolve_patient_context: the gate every medical-data route goes through -----------------------
def test_doctor_role_without_doctor_profile_is_refused(client):
    with SessionLocal() as db:
        u = _user(db, "reception@ddht.demo")
        u.role = Role.DOCTOR  # a doctor login with no doctor profile behind it
        with pytest.raises(AppError) as e:
            resolve_patient_context(db, u, "P001", "test")
    assert e.value.code == "FORBIDDEN_ROLE"


def test_admin_allowed_by_caller_still_needs_a_real_patient(client):
    with SessionLocal() as db:
        admin = _user(db, "admin@ddht.demo")
        roles = (Role.PATIENT, Role.DOCTOR, Role.ADMIN)
        assert resolve_patient_context(db, admin, "P001", "upload", allowed_roles=roles).patient_id == "P001"
        with pytest.raises(AppError) as e:
            resolve_patient_context(db, admin, "P999", "upload", allowed_roles=roles)
    assert e.value.code == "PATIENT_NOT_FOUND"


# --- patient_data: only works with an authorised context ---------------------------------------------
def test_patient_data_refuses_without_authorised_context(client):
    with SessionLocal() as db, pytest.raises(PermissionError):
        pdata.list_records(db, "P001")  # a plain patient id is not enough


def test_records_can_be_filtered_by_type(client, patient):
    rows = client.get("/patients/P001/records", headers=patient, params={"record_type": "CONSULTATION"}).json()
    assert rows and all(r["record_type"] == "CONSULTATION" for r in rows)


def test_timeline_shows_upload_without_record_as_its_own_event(client, patient):
    assert upload(client, patient, title="Loose scan").status_code == 201
    with SessionLocal() as db:
        doc = db.scalar(select(Document).where(Document.title == "Loose scan"))
        doc.record_id = None
        db.commit()
        doc_id = doc.id
    events = client.get("/patients/P001/timeline", headers=patient).json()
    ev = next(e for e in events if e["id"] == doc_id)
    assert ev["kind"] == "DOCUMENT_UPLOAD" and ev["title"] == "Document — Loose scan"
    assert "uploaded by Rahul Sharma (Patient)" in ev["description"]


# --- history: allergies, "no known allergies", removing items ----------------------------------------
def test_no_known_allergies_can_be_recorded_once(client):
    with SessionLocal() as db:
        u = _user(db, "aman@ddht.demo")
        item = history.add_item(db, u, "P003", history.NKA, None, None)
        assert item.name == "No known allergies"
        assert history.health_history(db, "P003")["allergy_status"] == "NONE_KNOWN"
        with pytest.raises(AppError) as e:
            history.add_item(db, u, "P003", history.NKA, None, None)
    assert e.value.code == "ALREADY_RECORDED"


def test_real_allergy_replaces_no_known_allergies(client):
    with SessionLocal() as db:
        u = _user(db, "priya@ddht.demo")  # P002 starts with "no known allergies"
        history.add_item(db, u, "P002", "ALLERGY", "Sulfa drugs", "Hives")
        h = history.health_history(db, "P002")
    assert h["allergy_status"] == "RECORDED" and h["no_known_allergies"] is None


def test_removing_unknown_item_is_404(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        history.remove_item(db, _user(db, "patient@ddht.demo"), "P001", 999999)
    assert e.value.code == "ITEM_NOT_FOUND"


def test_patient_cannot_remove_what_a_doctor_added(client):
    with SessionLocal() as db:
        h = history.health_history(db, "P001")
        doctor_item = next(c for c in h["conditions"] if c["name"] == "Essential hypertension")
        with pytest.raises(AppError) as e:
            history.remove_item(db, _user(db, "patient@ddht.demo"), "P001", doctor_item["id"])
    assert e.value.code == "FORBIDDEN"
