"""Online consultations, phase 1: availability, booking, notifications."""

import getpass
import os
from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import create_engine, select, text
from sqlalchemy.exc import IntegrityError

from app.db.session import SessionLocal
from app.models import Appointment, AppointmentStatus, DoctorPatientRelationship
from tests.conftest import login, logs

WEEKDAYS = [{"weekday": d, "start_time": "10:00", "end_time": "13:00", "slot_minutes": 20, "timezone": "Asia/Kolkata"}
            for d in range(7)]


def set_hours(client, headers, hours=WEEKDAYS):
    r = client.put("/doctors/me/availability", headers=headers, json={"weekly_hours": hours})
    assert r.status_code == 200, r.text
    return r.json()


def slots(client, headers, doctor_id="D001"):
    r = client.get(f"/doctors/{doctor_id}/availability", headers=headers)
    assert r.status_code == 200, r.text
    return r.json()["slots"]


# Required booking questions (app.modules.booking.questionnaire). `pregnant` is added by book() and ignored for male patients.
ANSWERS = {"duration": "1_4_weeks", "severity": "mild", "red_flags": [], "smoking": "never", "diabetes": "no",
           "bp_medicine": "yes", "chest_pain": "no",
           "city": "Mumbai", "travel": "no"}


def book(client, headers, start_at, doctor_id="D001", reason="Follow-up on blood pressure", answers=None):
    return client.post("/appointments", headers=headers,
                       json={"doctor_id": doctor_id, "start_at": start_at, "reason": reason, "timezone": "Asia/Kolkata",
                             "answers": {**ANSWERS, "pregnant": "no", **(answers or {})}})


# ---------------------------------------------------------------------------
# Availability and slots
# ---------------------------------------------------------------------------
def test_doctor_sets_weekly_hours_and_slots_are_generated(client, doctor, patient):
    set_hours(client, doctor)
    s = slots(client, patient)
    assert s, "expected bookable slots"
    first = datetime.fromisoformat(s[0]["start_at"])
    assert first > datetime.now(timezone.utc)
    assert all((datetime.fromisoformat(x["end_at"]) - datetime.fromisoformat(x["start_at"])) == timedelta(minutes=20) for x in s)
    # 10:00-13:00 IST in 20-minute slots = 9 per day, no further than 30 days ahead
    assert max(datetime.fromisoformat(x["start_at"]) for x in s) <= datetime.now(timezone.utc) + timedelta(days=30)
    directory = {d["id"]: d for d in client.get("/doctors", headers=patient).json()}
    assert directory["D001"]["bookable"] is True


def test_each_doctor_chooses_their_own_slot_length(client, doctor2, patient):
    set_hours(client, doctor2, [{"weekday": d, "start_time": "14:00", "end_time": "17:00", "slot_minutes": 45,
                                 "timezone": "Asia/Kolkata"} for d in range(7)])
    s = slots(client, patient, "D002")
    assert s and all((datetime.fromisoformat(x["end_at"]) - datetime.fromisoformat(x["start_at"])) == timedelta(minutes=45) for x in s)


@pytest.mark.parametrize("bad", [
    [{"weekday": 0, "start_time": "13:00", "end_time": "10:00", "slot_minutes": 20, "timezone": "Asia/Kolkata"}],
    [{"weekday": 0, "start_time": "10:00", "end_time": "10:10", "slot_minutes": 20, "timezone": "Asia/Kolkata"}],
    [{"weekday": 0, "start_time": "10:00", "end_time": "12:00", "slot_minutes": 20, "timezone": "Mars/Base"}],
    [{"weekday": 0, "start_time": "10:00", "end_time": "12:00", "slot_minutes": 20, "timezone": "Asia/Kolkata"},
     {"weekday": 0, "start_time": "11:00", "end_time": "13:00", "slot_minutes": 20, "timezone": "Asia/Kolkata"}],
])
def test_invalid_availability_is_rejected(client, doctor, bad):
    assert client.put("/doctors/me/availability", headers=doctor, json={"weekly_hours": bad}).status_code == 422


def test_time_off_removes_slots(client, doctor, patient):
    set_hours(client, doctor)
    first = datetime.fromisoformat(slots(client, patient)[0]["start_at"])
    day = first.astimezone(timezone(timedelta(hours=5, minutes=30))).date()
    r = client.post("/doctors/me/time-off", headers=doctor, json={"start_date": day.isoformat(), "end_date": day.isoformat()})
    assert r.status_code == 201
    assert all(datetime.fromisoformat(x["start_at"]).astimezone(timezone(timedelta(hours=5, minutes=30))).date() != day
               for x in slots(client, patient))


def test_unverified_or_unknown_doctor_cannot_be_booked(client, patient):
    assert client.get("/doctors/D003/availability", headers=patient).status_code == 409  # pending verification
    assert client.get("/doctors/D999/availability", headers=patient).status_code == 404


def test_only_doctors_manage_availability(client, patient, admin):
    for h in (patient, admin):
        assert client.put("/doctors/me/availability", headers=h, json={"weekly_hours": WEEKDAYS}).status_code == 403


# ---------------------------------------------------------------------------
# Booking tests 1-7 from the brief
# ---------------------------------------------------------------------------
def test_1_patient_books_an_available_slot(client, doctor, patient, admin):
    set_hours(client, doctor)
    start = slots(client, patient)[0]["start_at"]
    r = book(client, patient, start)
    assert r.status_code == 201, r.text
    a = r.json()
    assert a["status"] == "REQUESTED" and a["patient"]["id"] == "P001" and a["doctor"]["id"] == "D001"
    assert a["reason"] == "Follow-up on blood pressure" and a["can_cancel"] and not a["can_confirm"]
    assert start not in {x["start_at"] for x in slots(client, patient)}  # slot is now taken
    # in-app notifications for both, without clinical details
    dn = client.get("/notifications", headers=doctor).json()
    assert dn["unread"] >= 1 and dn["items"][0]["kind"] == "APPOINTMENT_REQUESTED"
    assert "blood pressure" not in dn["items"][0]["body"].lower()
    assert client.get("/notifications", headers=patient).json()["items"][0]["title"] == "Appointment requested"
    assert logs(client, admin, action="APPOINTMENT_REQUESTED")[0]["resource_id"] == a["id"]


def test_2_patient_cannot_book_for_someone_else_and_other_roles_cannot_book(client, doctor, patient, patient2, admin):
    set_hours(client, doctor)
    start = slots(client, patient)[0]["start_at"]
    a = book(client, patient, start).json()
    # the request has no patient field: a booking is always for the logged-in patient
    assert a["patient"]["id"] == "P001"
    r = client.post("/appointments", headers=patient2,
                    json={"doctor_id": "D001", "start_at": slots(client, patient)[0]["start_at"], "patient_id": "P001",
                          "reason": "Cough", "answers": {**ANSWERS, "pregnant": "no"}})
    assert r.status_code == 201 and r.json()["patient"]["id"] == "P002"  # extra patient_id ignored
    for h in (doctor, admin):
        assert book(client, h, slots(client, patient)[0]["start_at"]).status_code == 403
    # another patient cannot see or change this appointment
    assert client.get(f"/appointments/{a['id']}", headers=patient2).status_code == 404
    assert client.post(f"/appointments/{a['id']}/cancel", headers=patient2).status_code == 404


def test_3_double_booking_and_overlap_are_rejected(client, doctor, doctor2, patient, patient2):
    set_hours(client, doctor)
    start = slots(client, patient)[0]["start_at"]
    assert book(client, patient, start).status_code == 201
    r = book(client, patient2, start)
    assert r.status_code == 409 and r.json()["detail"]["code"] == "SLOT_UNAVAILABLE"
    # not a real slot start (in the middle of a slot)
    mid = (datetime.fromisoformat(slots(client, patient)[0]["start_at"]) + timedelta(minutes=5)).isoformat()
    assert book(client, patient2, mid).status_code == 409
    # the same patient can't hold two overlapping appointments with different doctors
    set_hours(client, doctor2, WEEKDAYS)
    r = book(client, patient, start, doctor_id="D002")
    assert r.status_code == 409 and r.json()["detail"]["code"] == "PATIENT_OVERLAP"


def test_3b_database_blocks_overlap_even_if_the_app_check_is_bypassed(client, doctor, patient):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    with SessionLocal() as db:
        existing = db.get(Appointment, a["id"])
        user_id = existing.created_by_user_id
        db.add(Appointment(patient_id="P002", doctor_id="D001", start_at=existing.start_at + timedelta(minutes=5),
                           end_at=existing.end_at + timedelta(minutes=5), status=AppointmentStatus.CONFIRMED,
                           created_by_user_id=user_id))
        with pytest.raises(IntegrityError, match="ex_appointments_doctor_overlap"):
            db.commit()


def test_4_doctor_sees_only_their_own_appointments(client, doctor, doctor2, patient):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    assert a["id"] in {x["id"] for x in client.get("/appointments", headers=doctor).json()}
    assert client.get("/appointments", headers=doctor2).json() == []
    assert client.get("/appointments", headers=patient).json()[0]["id"] == a["id"]


def test_5_unrelated_doctor_cannot_access_or_change_the_appointment(client, doctor, doctor2, patient):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    assert client.get(f"/appointments/{a['id']}", headers=doctor2).status_code == 404
    assert client.patch(f"/appointments/{a['id']}", headers=doctor2, json={"status": "CONFIRMED"}).status_code == 404
    assert client.post(f"/appointments/{a['id']}/cancel", headers=doctor2).status_code == 404


def test_doctor_confirms_patient_cannot(client, doctor, patient, admin):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    assert client.patch(f"/appointments/{a['id']}", headers=patient, json={"status": "CONFIRMED"}).status_code == 403
    r = client.patch(f"/appointments/{a['id']}", headers=doctor, json={"status": "CONFIRMED"})
    assert r.status_code == 200 and r.json()["status"] == "CONFIRMED" and r.json()["confirmed_at"]
    assert client.patch(f"/appointments/{a['id']}", headers=doctor, json={"status": "CONFIRMED"}).status_code == 409
    assert client.get("/notifications", headers=patient).json()["items"][0]["kind"] == "APPOINTMENT_CONFIRMED"
    assert logs(client, admin, action="APPOINTMENT_CONFIRMED")


def test_6_cancellation_and_rescheduling(client, doctor, patient, admin):
    set_hours(client, doctor)
    s = slots(client, patient)
    a = book(client, patient, s[0]["start_at"]).json()

    # patient reschedules -> old RESCHEDULED, new REQUESTED and linked; old slot is free again
    r = client.patch(f"/appointments/{a['id']}", headers=patient, json={"start_at": s[1]["start_at"]})
    assert r.status_code == 200, r.text
    moved = r.json()
    assert moved["status"] == "REQUESTED" and moved["rescheduled_from_id"] == a["id"] and moved["start_at"] == s[1]["start_at"]
    assert client.get(f"/appointments/{a['id']}", headers=patient).json()["status"] == "RESCHEDULED"
    assert s[0]["start_at"] in {x["start_at"] for x in slots(client, patient)}

    # doctor reschedules -> new appointment CONFIRMED
    r = client.patch(f"/appointments/{moved['id']}", headers=doctor, json={"start_at": s[2]["start_at"]})
    assert r.status_code == 200 and r.json()["status"] == "CONFIRMED"
    latest = r.json()

    # patient cancels -> CANCELLED, slot free, doctor notified, audited; can't cancel twice
    r = client.post(f"/appointments/{latest['id']}/cancel", headers=patient, json={"reason": "Feeling better"})
    assert r.status_code == 200 and r.json()["status"] == "CANCELLED"
    assert s[2]["start_at"] in {x["start_at"] for x in slots(client, patient)}
    assert client.get("/notifications", headers=doctor).json()["items"][0]["kind"] == "APPOINTMENT_CANCELLED"
    assert client.post(f"/appointments/{latest['id']}/cancel", headers=patient).status_code == 409
    assert logs(client, admin, action="APPOINTMENT_RESCHEDULED") and logs(client, admin, action="APPOINTMENT_CANCELLED")


def test_cannot_change_an_appointment_that_has_started(client, doctor, patient):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    with SessionLocal() as db:
        appt = db.get(Appointment, a["id"])
        appt.start_at, appt.end_at = datetime.now(timezone.utc) - timedelta(minutes=5), datetime.now(timezone.utc) + timedelta(minutes=15)
        db.commit()
    assert client.post(f"/appointments/{a['id']}/cancel", headers=patient).status_code == 409


def test_7_booking_does_not_create_a_previous_visit_or_record_access(client, doctor, patient3):
    # D001 has consent from P003 but no previous visit. Booking must not create a visit, and access stays
    # with consent: once P003 revokes it, a booked (even confirmed) appointment gives no access.
    client.delete("/patients/P003/consent/D001", headers=patient3)
    set_hours(client, doctor)
    with SessionLocal() as db:
        before = db.scalar(select(DoctorPatientRelationship).where(
            DoctorPatientRelationship.doctor_id == "D001", DoctorPatientRelationship.patient_id == "P003"))
    a = book(client, patient3, slots(client, patient3)[0]["start_at"]).json()
    client.patch(f"/appointments/{a['id']}", headers=doctor, json={"status": "CONFIRMED"})
    with SessionLocal() as db:
        after = db.scalar(select(DoctorPatientRelationship).where(
            DoctorPatientRelationship.doctor_id == "D001", DoctorPatientRelationship.patient_id == "P003"))
    assert before is None and after is None
    r = client.get("/patients/P003/records", headers=doctor)
    assert r.status_code == 403 and r.json()["detail"]["access"]["previous_visit"] is False
    # the doctor sees only minimal identity on the appointment
    seen = client.get(f"/appointments/{a['id']}", headers=doctor).json()
    assert set(seen["patient"]) == {"id", "name", "gender"}


def test_admin_sees_appointments_without_the_patients_reason(client, doctor, patient, admin):
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"]).json()
    seen = client.get(f"/appointments/{a['id']}", headers=admin).json()
    assert "reason" not in seen and seen["id"] == a["id"]
    assert client.patch(f"/appointments/{a['id']}", headers=admin, json={"status": "CONFIRMED"}).status_code == 404


# ---------------------------------------------------------------------------
# Notifications
# ---------------------------------------------------------------------------
def test_notifications_are_private_and_can_be_marked_read(client, doctor, doctor2, patient):
    set_hours(client, doctor)
    book(client, patient, slots(client, patient)[0]["start_at"])
    n = client.get("/notifications", headers=doctor).json()["items"][0]
    assert client.post(f"/notifications/{n['id']}/read", headers=doctor2).status_code == 404
    assert client.post(f"/notifications/{n['id']}/read", headers=doctor).json()["read"] is True
    client.post("/notifications/read-all", headers=patient)
    assert client.get("/notifications", headers=patient).json()["unread"] == 0


# ---------------------------------------------------------------------------
# Migrations produce exactly the schema defined in code
# ---------------------------------------------------------------------------
def test_alembic_migrations_match_the_models():
    from alembic import command
    from alembic.autogenerate import compare_metadata
    from alembic.config import Config
    from alembic.migration import MigrationContext

    import app.models  # noqa: F401
    from app.core.config import BACKEND_DIR
    from app.db.session import Base

    base = os.environ["DATABASE_URL"].rsplit("/", 1)[0]
    admin_engine = create_engine(f"{base}/postgres", isolation_level="AUTOCOMMIT")
    name = f"ddht_migrations_check_{getpass.getuser()}".replace(".", "_")
    try:
        with admin_engine.connect() as c:
            c.execute(text(f'DROP DATABASE IF EXISTS "{name}"'))
            c.execute(text(f'CREATE DATABASE "{name}"'))
    except Exception as exc:  # no permission to create databases
        pytest.skip(f"cannot create a scratch database: {exc}")
    engine = create_engine(f"{base}/{name}")
    try:
        with engine.begin() as conn:
            cfg = Config(str(BACKEND_DIR / "alembic.ini"))
            cfg.attributes["connection"] = conn
            command.upgrade(cfg, "head")
        with engine.connect() as conn:
            diffs = compare_metadata(MigrationContext.configure(conn, opts={"compare_type": True}), Base.metadata)
        assert diffs == [], diffs
    finally:
        engine.dispose()
        with admin_engine.connect() as c:
            c.execute(text(f'DROP DATABASE IF EXISTS "{name}"'))
        admin_engine.dispose()
