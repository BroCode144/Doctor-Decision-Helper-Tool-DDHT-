"""Unit tests (white box) for doctor onboarding, the doctors API and the appointment rules.

Files under test: app/modules/doctors/doctor_onboarding.py, app/modules/doctors/router.py,
app/modules/appointments/service.py (Harsh).
"""

from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import Appointment, DoctorApplication, OneTimeLink, User
from app.modules.appointments import service as appt_svc
from app.modules.doctors import doctor_documents as dd
from app.modules.doctors import doctor_onboarding as svc
from tests.conftest import register
from tests.test_appointments import WEEKDAYS, book, set_hours, slots
from tests.test_doctor_applications import FIELDS, apply, docs, last_link, pdf


def _ref(client, **fields):
    r = apply(client, fields)
    assert r.status_code == 201, r.text
    return r.json()["reference"]


def _set_status(ref, status):
    with SessionLocal() as db:
        db.get(DoctorApplication, ref).status = status
        db.commit()


# --- Applying ---------------------------------------------------------------------------------------------
def test_sign_up_form_options(client):
    o = client.get("/doctor-applications/options").json()
    assert o["councils"][0]["value"] == "NMC"
    assert {d["kind"] for d in o["documents"]} == set(dd.KINDS)
    assert {"id": "H001", "name": "City Care Hospital"} in o["hospitals"]


@pytest.mark.parametrize("fields, code", [
    ({"council": "XX"}, "INVALID_COUNCIL"),
    ({"registration_year": "1900"}, "INVALID_YEAR"),
    ({"hospital_id": "H999"}, "INVALID_HOSPITAL"),
])
def test_bad_application_details_are_rejected(client, fields, code):
    r = apply(client, fields)
    assert r.status_code == 422 and r.json()["detail"]["code"] == code


def test_same_document_twice_is_rejected(client):
    files = [svc.UploadedFile(k, "f.pdf", "application/pdf", pdf("x")) for k in ("REGISTRATION", "DEGREE", "PHOTO_ID", "DEGREE")]
    fields = {**FIELDS, "registration_year": 2015, "claims_specialist": False, "hospital_id": None}
    with SessionLocal() as db, pytest.raises(AppError) as e:
        svc.submit(db, fields, files)
    assert e.value.code == "DUPLICATE_DOCUMENT"


def test_failed_upload_rolls_back_and_removes_saved_files(client):
    f = docs()
    files = [svc.UploadedFile(k, n, t, d) for k, (n, d, t) in
             zip(("REGISTRATION", "DEGREE", "PHOTO_ID"), f.values())] + [svc.UploadedFile("SELFIE", "me.pdf", "application/pdf", pdf("me"))]
    fields = {**FIELDS, "registration_year": 2015, "claims_specialist": False, "hospital_id": None}
    with SessionLocal() as db:
        with pytest.raises(AppError) as e:
            svc.submit(db, fields, files)
        assert e.value.code == "INVALID_DOCUMENT_KIND"
        assert db.scalar(select(DoctorApplication).where(DoctorApplication.email == FIELDS["email"])) is None


# --- The automatic check ------------------------------------------------------------------------------------
def test_check_for_unknown_application_does_nothing(client):
    svc.run_checks("APP-NOPE")  # must not raise


def test_check_that_crashes_still_reaches_the_admin(client, monkeypatch):
    ref = _ref(client)
    _set_status(ref, "CHECKING")

    def crash(*a, **k):
        raise RuntimeError("reader crashed")

    monkeypatch.setattr(dd, "summary", crash)
    svc.run_checks(ref)
    with SessionLocal() as db:
        assert db.get(DoctorApplication, ref).status == "UNDER_REVIEW"  # never stuck in CHECKING


# --- Admin decisions ---------------------------------------------------------------------------------------
def test_admin_list_and_bad_filter(client, admin):
    ref = _ref(client)
    assert client.get("/admin/doctor-applications", headers=admin, params={"status": "MAYBE"}).status_code == 422
    rows = client.get("/admin/doctor-applications", headers=admin, params={"status": "UNDER_REVIEW"}).json()
    assert ref in {r["id"] for r in rows}


def test_unknown_application_and_file_are_404(client, admin):
    assert client.get("/admin/doctor-applications/APP-NOPE", headers=admin).status_code == 404
    ref = _ref(client)
    assert client.get(f"/admin/doctor-applications/{ref}/documents/999999", headers=admin).status_code == 404


def test_cannot_approve_while_still_checking(client, admin):
    ref = _ref(client)
    _set_status(ref, "CHECKING")
    r = client.post(f"/admin/doctor-applications/{ref}/approve", headers=admin, json={})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "STILL_CHECKING"


def test_cannot_approve_if_email_was_taken_meanwhile(client, admin):
    ref = _ref(client)
    register(client, {"email": FIELDS["email"], "password": "secret123", "full_name": "Someone Else", "role": "PATIENT"})
    r = client.post(f"/admin/doctor-applications/{ref}/approve", headers=admin, json={})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "EMAIL_TAKEN"


def test_cannot_approve_an_existing_doctors_registration_number(client, admin):
    ref = _ref(client)
    with SessionLocal() as db:
        db.get(DoctorApplication, ref).registration_number = "MCI-GP-48210"  # Dr. Raj Mehta's licence
        db.commit()
    r = client.post(f"/admin/doctor-applications/{ref}/approve", headers=admin, json={})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "LICENSE_TAKEN"


def test_request_info_needs_real_document_kinds(client, admin):
    ref = _ref(client)
    r = client.post(f"/admin/doctor-applications/{ref}/request-info", headers=admin,
                    json={"kinds": ["SELFIE"], "message": "Please send a selfie"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "INVALID_DOCUMENT_KIND"


# --- Re-upload links -----------------------------------------------------------------------------------------
def _ask_for_degree(client, admin):
    ref = _ref(client)
    assert client.post(f"/admin/doctor-applications/{ref}/request-info", headers=admin,
                       json={"kinds": ["DEGREE"], "message": "Degree page is cut off"}).status_code == 200
    return ref, last_link("/doctor/reupload")


def test_reupload_must_include_what_was_asked(client, admin):
    _, token = _ask_for_degree(client, admin)
    r = client.post("/doctor-applications/reupload", data={"token": token},
                    files={"photo_id": docs()["photo_id"]})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "DOCUMENTS_MISSING"


def test_reupload_after_the_admin_moved_on_is_refused(client, admin):
    ref, token = _ask_for_degree(client, admin)
    _set_status(ref, "UNDER_REVIEW")
    r = client.post("/doctor-applications/reupload", data={"token": token},
                    files={"degree_certificate": docs()["degree_certificate"]})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "NOT_WAITING"


def test_expired_link_is_refused(client, admin):
    _, token = _ask_for_degree(client, admin)
    with SessionLocal() as db:
        for link in db.scalars(select(OneTimeLink)):
            link.expires_at = datetime.now(timezone.utc) - timedelta(minutes=1)
        db.commit()
    r = client.post("/doctor-applications/reupload/info", json={"token": token})
    assert r.status_code == 400 and r.json()["detail"]["code"] == "LINK_EXPIRED"


# --- Setting the password -------------------------------------------------------------------------------------
def test_password_needs_letters_and_numbers_and_new_links_are_limited(client, admin):
    ref = _ref(client)
    assert client.post(f"/admin/doctor-applications/{ref}/approve", headers=admin, json={}).status_code == 200
    r = client.post("/auth/set-password", json={"token": last_link("/set-password"), "password": "lettersonly"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "WEAK_PASSWORD"
    for _ in range(4):  # 1 link from the approval + 2 more allowed, then nothing more this hour
        assert client.post("/auth/set-password/new-link", json={"email": FIELDS["email"]}).status_code == 200
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.email == FIELDS["email"]))
        n = len(db.scalars(select(OneTimeLink).where(OneTimeLink.user_id == user.id)).all())
    assert n == svc.MAX_SETUP_LINKS_PER_HOUR


# --- appointments/service.py ---------------------------------------------------------------------------------
def test_doctor_without_hours_has_no_slots(client, patient):
    assert slots(client, patient, doctor_id="D002") == []


def test_start_time_must_have_a_time_zone(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        appt_svc.find_slot(db, "D001", datetime(2026, 12, 1, 10, 0))
    assert e.value.code == "TIMEZONE_REQUIRED"


def test_only_patients_can_book(client):
    with SessionLocal() as db, pytest.raises(AppError) as e:
        doc = db.scalar(select(User).where(User.email == "doctor@ddht.demo"))
        appt_svc.book(db, doc, "D002", datetime.now(timezone.utc), None, None)
    assert e.value.code == "FORBIDDEN_ROLE"


def test_unknown_appointment_is_404(client, patient):
    assert client.get("/appointments/APT-NOPE", headers=patient).status_code == 404


@pytest.mark.parametrize("scope", ["past", "all"])
def test_appointment_lists_by_scope(client, doctor, patient, scope):
    set_hours(client, doctor)
    book(client, patient, slots(client, patient)[0]["start_at"])
    r = client.get("/appointments", headers=patient, params={"scope": scope})
    assert r.status_code == 200
    assert (len(r.json()) == 0) if scope == "past" else (len(r.json()) == 1)


def test_appointment_in_the_past_cannot_be_confirmed(client, doctor, patient):
    set_hours(client, doctor)
    appt = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    with SessionLocal() as db:
        a = db.get(Appointment, appt["id"])
        a.start_at, a.end_at = datetime.now(timezone.utc) - timedelta(hours=2), datetime.now(timezone.utc) - timedelta(hours=1)
        db.commit()
    r = client.patch(f"/appointments/{appt['id']}", headers=doctor, json={"status": "CONFIRMED"})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "APPOINTMENT_STARTED"


def test_doctor_cancelling_tells_the_patient(client, doctor, patient):
    set_hours(client, doctor)
    appt = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    assert client.post(f"/appointments/{appt['id']}/cancel", headers=doctor, json={"reason": "Emergency"}).status_code == 200
    kinds = [n["kind"] for n in client.get("/notifications", headers=patient).json()["items"]]
    assert "APPOINTMENT_CANCELLED" in kinds


@pytest.mark.parametrize("change, code", [({"weekday": 9}, "INVALID_WEEKDAY"), ({"slot_minutes": 2}, "INVALID_SLOT_LENGTH")])
def test_bad_weekly_hours_are_rejected_by_the_service_too(client, change, code):
    # The API form already blocks these; the service checks again in case it is called from elsewhere.
    from datetime import time

    row = {"weekday": 0, "start_time": time(10, 0), "end_time": time(13, 0), "slot_minutes": 20,
           "timezone": "Asia/Kolkata", **change}
    with SessionLocal() as db, pytest.raises(AppError) as e:
        doc = db.scalar(select(User).where(User.email == "doctor@ddht.demo"))
        appt_svc.replace_weekly_hours(db, doc, [row])
    assert e.value.code == code


def test_new_weekly_hours_replace_the_old_ones(client, doctor):
    set_hours(client, doctor)
    out = set_hours(client, doctor, WEEKDAYS[:2])
    assert len(out["weekly_hours"]) == 2


def test_time_off_must_start_before_it_ends(client, doctor):
    r = client.post("/doctors/me/time-off", headers=doctor, json={"start_date": "2026-12-26", "end_date": "2026-12-24"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "INVALID_DATES"
