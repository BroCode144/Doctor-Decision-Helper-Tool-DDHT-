"""Extra tests for booking actions (app/modules/appointments/service.py, Harsh), part 1:
book, confirm, cancel, reschedule, find_slot and _check_changeable.

Written after mutation testing showed the existing (API) tests checked status codes but rarely the exact error code and
message, the fields saved, the notifications sent, the audit entry, or the edges of the time rules. These tests call the
service directly and pin all of that. "Now" is frozen where a time boundary is tested (exactly at the start, exactly
6 hours before it, one microsecond either side).

Equivalent mutants (no test can tell them apart from the real code):
  - find_slot: start_at.astimezone(timezone.utc) -> astimezone(None) : converts to local time instead of UTC, but
    aware datetimes compare equal across zones, so the same slot is found.
  - cancel / reschedule: _check_changeable(user, ...) -> _check_changeable(None, ...) : the user argument is unused.
  - The 6-hour cut-off message builds the hour count with `// 3600`; mutants that only change the type of the result
    (e.g. `/ 3600` wrapped in int()) print the same "6".
"""

from datetime import timedelta
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import (AccessLog, Appointment, AppointmentStatus, Doctor, HealthAnswers, IntakeRecord, Notification,
                        Patient)
from app.modules.appointments import service
from tests.test_appointments import ANSWERS, set_hours

S = AppointmentStatus
US = timedelta(microseconds=1)
REQ = SimpleNamespace(client=SimpleNamespace(host="10.1.2.3"))  # stands in for the FastAPI request (audit keeps the IP)


@pytest.fixture
def hours(client, doctor):
    set_hours(client, doctor)  # D001: every day 10:00-13:00 Asia/Kolkata, 20-minute slots


def _people(db):
    return SimpleNamespace(pat=db.get(Patient, "P001").user, pat2=db.get(Patient, "P002").user,
                           doc=db.get(Doctor, "D001").user, doc2=db.get(Doctor, "D002").user)


def _slots(db):
    return service.generate_slots(db, "D001")


def _err(exc_info):
    e = exc_info.value
    return e.status_code, e.code, e.message


def _notes(db, appt_id):
    rows = db.scalars(select(Notification).where(Notification.link.like(f"%focus={appt_id}")).order_by(Notification.id))
    return [(n.user_id, n.kind, n.title, n.body, n.link) for n in rows]


def _audit(action, resource_id):
    with SessionLocal() as db:
        rows = list(db.scalars(select(AccessLog).where(AccessLog.action == action, AccessLog.resource_id == resource_id)))
        return [(r.user_id, r.user_role, r.result, r.patient_id, r.resource_type, r.reason, r.ip_address) for r in rows]


def _freeze(monkeypatch, t):
    monkeypatch.setattr(service, "now_utc", lambda: t)


def _book(db, p, slot, user=None, reason="Cough", tz="Asia/Kolkata", answers=None):
    return service.book(db, user or p.pat, "D001", slot.start_at, reason, tz, request=REQ, answers=answers)


# --- find_slot -------------------------------------------------------------------------------------------
def test_find_slot_needs_a_time_zone(hours):
    with SessionLocal() as db:
        naive = _slots(db)[0].start_at.replace(tzinfo=None)
        with pytest.raises(AppError) as e:
            service.find_slot(db, "D001", naive)
    assert _err(e) == (422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")


def test_find_slot_accepts_any_zone_and_returns_the_utc_slot(hours):
    with SessionLocal() as db:
        slot = _slots(db)[3]
        ist = slot.start_at.astimezone(service.zone("Asia/Kolkata"))
        found = service.find_slot(db, "D001", ist)
    assert found == slot
    assert found.start_at.utcoffset() == timedelta(0) and found.end_at - found.start_at == timedelta(minutes=20)


def test_find_slot_rejects_a_time_between_slots(hours):
    with SessionLocal() as db:
        off = _slots(db)[0].start_at + timedelta(minutes=1)
        with pytest.raises(AppError) as e:
            service.find_slot(db, "D001", off)
    assert _err(e) == (409, "SLOT_UNAVAILABLE", "That time is not available any more. Please pick another slot.")


def test_taken_slot_is_unavailable_unless_it_is_the_one_being_moved(hours):
    with SessionLocal() as db:
        p = _people(db)
        slot = _slots(db)[0]
        appt = _book(db, p, slot)
        with pytest.raises(AppError) as e:
            service.find_slot(db, "D001", slot.start_at)
        assert _err(e)[1] == "SLOT_UNAVAILABLE"
        assert service.find_slot(db, "D001", slot.start_at, ignore_appointment_id=appt.id) == slot


# --- book ------------------------------------------------------------------------------------------------
def test_only_patients_can_book(hours):
    with SessionLocal() as db:
        p = _people(db)
        with pytest.raises(AppError) as e:
            _book(db, p, _slots(db)[0], user=p.doc)
    assert _err(e) == (403, "FORBIDDEN_ROLE", "Only patients can book appointments.")


def test_patient_role_without_a_patient_profile_cannot_book(hours):
    with SessionLocal() as db:
        ghost = SimpleNamespace(role=_people(db).pat.role, patient=None, id="U-X", full_name="Nobody")
        with pytest.raises(AppError) as e:
            service.book(db, ghost, "D001", _slots(db)[0].start_at, None, None)
    assert _err(e) == (403, "FORBIDDEN_ROLE", "Only patients can book appointments.")


def test_booking_with_an_unknown_time_zone_is_refused(hours):
    with SessionLocal() as db:
        p = _people(db)
        with pytest.raises(AppError) as e:
            _book(db, p, _slots(db)[0], tz="Mars/Olympus")
        assert db.scalars(select(Appointment)).all() == []
    assert _err(e) == (422, "INVALID_TIMEZONE", "Unknown time zone 'Mars/Olympus'.")


def test_unverified_doctor_cannot_be_booked(hours):
    with SessionLocal() as db:
        p = _people(db)
        with pytest.raises(AppError) as e:
            service.book(db, p.pat, "D003", _slots(db)[0].start_at, None, None)
    assert _err(e)[:2] == (409, "DOCTOR_NOT_BOOKABLE")


def test_booking_saves_every_field_notifies_both_and_audits(hours):
    with SessionLocal() as db:
        p = _people(db)
        slot = _slots(db)[2]
        appt = _book(db, p, slot, reason="  Cough for 3 days  ")
        aid = appt.id
        assert (appt.patient_id, appt.doctor_id, appt.start_at, appt.end_at, appt.status) == \
            ("P001", "D001", slot.start_at, slot.end_at, S.REQUESTED)
        assert (appt.reason, appt.patient_timezone, appt.created_by_user_id) == ("Cough for 3 days", "Asia/Kolkata", p.pat.id)
        assert (appt.confirmed_at, appt.cancelled_at, appt.rescheduled_from_id) == (None, None, None)
        assert _notes(db, aid) == [
            (p.doc.id, "APPOINTMENT_REQUESTED", "New appointment request",
             "Rahul Sharma requested an online consultation.", f"/doctor/appointments?focus={aid}"),
            (p.pat.id, "APPOINTMENT_REQUESTED", "Appointment requested",
             "Waiting for Dr. Raj Mehta to confirm.", f"/patient/appointments?focus={aid}")]
        assert db.scalars(select(HealthAnswers).where(HealthAnswers.appointment_id == aid)).all() == []
        start = appt.start_at.isoformat()
    with SessionLocal() as db:  # really saved, not only in the session
        saved = db.get(Appointment, aid)
        assert (saved.status, saved.reason, saved.start_at) == (S.REQUESTED, "Cough for 3 days", slot.start_at)
    assert _audit("APPOINTMENT_REQUESTED", aid) == [
        (p.pat.id, "PATIENT", "SUCCESS", "P001", "appointment", f"doctor=D001; start={start}", "10.1.2.3")]


@pytest.mark.parametrize("reason", [None, "", "    "])
def test_blank_reason_and_no_zone_are_stored_as_empty(hours, reason):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0], reason=reason, tz=None)
        assert (appt.reason, appt.patient_timezone) == (None, None)


def test_booking_answers_are_saved_and_red_flags_alert_the_doctor(hours):
    with SessionLocal() as db:
        p = _people(db)
        answers = {**ANSWERS, "pregnant": "no", "red_flags": ["FAINTING", "BREATHLESS_AT_REST"]}
        appt = _book(db, p, _slots(db)[0], answers=answers)
        aid = appt.id
        row, = db.scalars(select(HealthAnswers).where(HealthAnswers.appointment_id == aid))
        assert (row.patient_id, row.red_flags, row.duration) == ("P001", "FAINTING,BREATHLESS_AT_REST", "1_4_weeks")
        notes = _notes(db, aid)
        assert len(notes) == 3
        assert notes[2] == (p.doc.id, "URGENT_BOOKING", "Urgent: Rahul Sharma reported warning signs",
                            "Warning signs were ticked when booking. Please review now.",
                            f"/doctor/appointments?focus={aid}")


def test_answers_without_red_flags_send_no_urgent_alert(hours):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0], answers={**ANSWERS, "pregnant": "no"})
        assert [n[1] for n in _notes(db, appt.id)] == ["APPOINTMENT_REQUESTED", "APPOINTMENT_REQUESTED"]
        assert len(db.scalars(select(HealthAnswers).where(HealthAnswers.appointment_id == appt.id)).all()) == 1


def test_second_patient_cannot_take_the_same_slot(hours):
    with SessionLocal() as db:
        p = _people(db)
        slot = _slots(db)[0]
        _book(db, p, slot)
        with pytest.raises(AppError) as e:
            _book(db, p, slot, user=p.pat2)
    assert _err(e) == (409, "SLOT_UNAVAILABLE", "That time is not available any more. Please pick another slot.")


# --- confirm ---------------------------------------------------------------------------------------------
def test_only_the_assigned_doctor_can_confirm(hours):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        for who in (p.pat, p.doc2):
            with pytest.raises(AppError) as e:
                service.confirm(db, who, appt)
            assert _err(e) == (403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
        assert appt.status == S.REQUESTED and appt.confirmed_at is None


@pytest.mark.parametrize("status", [S.CONFIRMED, S.CANCELLED, S.RESCHEDULED, S.COMPLETED])
def test_only_requested_appointments_can_be_confirmed(hours, status):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        appt.status = status
        with pytest.raises(AppError) as e:
            service.confirm(db, p.doc, appt)
    assert _err(e) == (409, "INVALID_STATE",
                       f"Only requested appointments can be confirmed (this one is {status.name}).")


def test_confirm_at_the_start_time_is_too_late(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        _freeze(monkeypatch, appt.start_at)
        with pytest.raises(AppError) as e:
            service.confirm(db, p.doc, appt)
    assert _err(e) == (409, "APPOINTMENT_STARTED", "This appointment time has already passed.")


def test_confirm_just_before_the_start_saves_status_time_note_and_audit(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        aid, now = appt.id, appt.start_at - US
        _freeze(monkeypatch, now)
        assert service.confirm(db, p.doc, appt, REQ) is appt
        assert _notes(db, aid)[2:] == [
            (p.pat.id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
             "Dr. Raj Mehta confirmed your appointment.", f"/patient/appointments?focus={aid}")]
    with SessionLocal() as db:
        saved = db.get(Appointment, aid)
        assert (saved.status, saved.confirmed_at) == (S.CONFIRMED, now)
    assert _audit("APPOINTMENT_CONFIRMED", aid) == [(p.doc.id, "DOCTOR", "SUCCESS", "P001", "appointment", None, "10.1.2.3")]


# --- _check_changeable -----------------------------------------------------------------------------------
@pytest.mark.parametrize("status", [S.RESCHEDULED, S.CANCELLED, S.IN_PROGRESS, S.COMPLETED, S.NO_SHOW])
def test_closed_appointments_cannot_be_changed(status, monkeypatch):
    start = service.now_utc() + timedelta(days=2)
    with pytest.raises(AppError) as e:
        service._check_changeable(None, SimpleNamespace(status=status, start_at=start), "moved")
    assert _err(e) == (409, "INVALID_STATE", f"This appointment can't be moved (it is {status.name}).")


@pytest.mark.parametrize("status", [S.REQUESTED, S.CONFIRMED])
def test_open_appointments_can_be_changed_until_the_start(status, monkeypatch):
    start = service.now_utc() + timedelta(days=2)
    _freeze(monkeypatch, start - US)
    assert service._check_changeable(None, SimpleNamespace(status=status, start_at=start), "moved") is None
    _freeze(monkeypatch, start)
    with pytest.raises(AppError) as e:
        service._check_changeable(None, SimpleNamespace(status=status, start_at=start), "moved")
    assert _err(e) == (409, "APPOINTMENT_STARTED", "This appointment has already started and can't be moved.")


# --- cancel ----------------------------------------------------------------------------------------------
def test_patient_cancels(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        aid, now = appt.id, appt.start_at - US
        _freeze(monkeypatch, now)
        assert service.cancel(db, p.pat, appt, "  " + "x" * 600 + "  ", REQ) is appt
        assert _notes(db, aid)[2:] == [
            (p.doc.id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
             "Rahul Sharma cancelled their appointment.", f"/doctor/appointments?focus={aid}")]
    with SessionLocal() as db:
        a = db.get(Appointment, aid)
        assert (a.status, a.cancelled_at, a.cancelled_by_user_id, a.cancel_reason) == \
            (S.CANCELLED, now, p.pat.id, "x" * 500)
    assert _audit("APPOINTMENT_CANCELLED", aid) == [(p.pat.id, "PATIENT", "SUCCESS", "P001", "appointment", "by PATIENT", "10.1.2.3")]


@pytest.mark.parametrize("reason", [None, "", "   "])
def test_doctor_cancels_without_a_reason(hours, reason):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        aid = appt.id
        service.cancel(db, p.doc, appt, reason, REQ)
        assert _notes(db, aid)[2:] == [
            (p.pat.id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
             "Dr. Raj Mehta cancelled your appointment. You can book another time.",
             f"/patient/appointments?focus={aid}")]
    with SessionLocal() as db:
        a = db.get(Appointment, aid)
        assert (a.status, a.cancelled_by_user_id, a.cancel_reason) == (S.CANCELLED, p.doc.id, None)
    assert _audit("APPOINTMENT_CANCELLED", aid) == [(p.doc.id, "DOCTOR", "SUCCESS", "P001", "appointment", "by DOCTOR", "10.1.2.3")]


def test_cancelled_appointment_cannot_be_cancelled_again(hours):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        service.cancel(db, p.pat, appt, None)
        with pytest.raises(AppError) as e:
            service.cancel(db, p.pat, appt, None)
    assert _err(e) == (409, "INVALID_STATE", "This appointment can't be cancelled (it is CANCELLED).")


def test_cancel_after_the_start_is_refused(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        appt = _book(db, p, _slots(db)[0])
        _freeze(monkeypatch, appt.start_at)
        with pytest.raises(AppError) as e:
            service.cancel(db, p.pat, appt, None)
        assert appt.status == S.REQUESTED
    assert _err(e) == (409, "APPOINTMENT_STARTED", "This appointment has already started and can't be cancelled.")


# --- reschedule ------------------------------------------------------------------------------------------
TOO_LATE = ("Appointments can be moved up to 6 hours before they start. You can still cancel this one "
            "and book a new time.")


def _api_booking_with_intake(client, patient, start):
    r = client.post("/appointments", headers=patient, json={
        "doctor_id": "D001", "start_at": start.isoformat(), "reason": "Cough", "timezone": "Asia/Kolkata",
        "answers": {**ANSWERS, "pregnant": "no"},
        "intake": {"form": {"main_symptoms_narrative": "Cough", "cough": True, "consent_processing": True}}})
    assert r.status_code == 201, r.text
    return r.json()["id"]


def test_patient_moves_a_booking(client, hours, patient, monkeypatch):
    with SessionLocal() as db:
        s = _slots(db)
    old_id = _api_booking_with_intake(client, patient, s[-1].start_at)
    with SessionLocal() as db:
        p = _people(db)
        old = db.get(Appointment, old_id)
        _freeze(monkeypatch, old.start_at - timedelta(hours=6) - US)  # just inside the patient's window
        new = service.reschedule(db, p.pat, old, s[-2].start_at, REQ)
        nid = new.id
        assert nid != old_id
        assert (new.patient_id, new.doctor_id, new.start_at, new.end_at, new.status, new.confirmed_at) == \
            ("P001", "D001", s[-2].start_at, s[-2].end_at, S.REQUESTED, None)
        assert (new.reason, new.patient_timezone, new.created_by_user_id, new.rescheduled_from_id) == \
            ("Cough", "Asia/Kolkata", p.pat.id, old_id)
        assert _notes(db, nid) == [
            (p.doc.id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
             "Rahul Sharma asked to move their appointment.", f"/doctor/appointments?focus={nid}")]
        reason = f"from {old_id} ({old.start_at.isoformat()}) to {new.start_at.isoformat()} by PATIENT"
    with SessionLocal() as db:
        assert db.get(Appointment, old_id).status == S.RESCHEDULED
        assert db.scalar(select(HealthAnswers.appointment_id).where(HealthAnswers.patient_id == "P001")) == nid
        assert [r.appointment_id for r in db.scalars(select(IntakeRecord).where(IntakeRecord.patient_id == "P001"))] == [nid]
    assert _audit("APPOINTMENT_RESCHEDULED", nid) == [(p.pat.id, "PATIENT", "SUCCESS", "P001", "appointment", reason, "10.1.2.3")]


def test_patient_exactly_six_hours_before_is_too_late(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        s = _slots(db)
        old = _book(db, p, s[-1])
        _freeze(monkeypatch, old.start_at - timedelta(hours=6))
        with pytest.raises(AppError) as e:
            service.reschedule(db, p.pat, old, s[-2].start_at)
        assert old.status == S.REQUESTED
    assert _err(e) == (409, "TOO_LATE_TO_RESCHEDULE", TOO_LATE)


def test_doctor_moves_a_booking_late_and_it_is_confirmed(hours, monkeypatch):
    with SessionLocal() as db:
        p = _people(db)
        s = _slots(db)
        old = _book(db, p, s[-1])
        old_id = old.id
        now = old.start_at - timedelta(hours=1)  # inside 6 hours: allowed for the doctor
        _freeze(monkeypatch, now)
        new = service.reschedule(db, p.doc, old, s[-2].start_at, REQ)
        nid = new.id
        assert (new.status, new.confirmed_at, new.created_by_user_id, new.rescheduled_from_id) == \
            (S.CONFIRMED, now, p.doc.id, old_id)
        assert _notes(db, nid) == [
            (p.pat.id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
             "Dr. Raj Mehta moved your appointment to a new time.", f"/patient/appointments?focus={nid}")]
        reason = f"from {old_id} ({old.start_at.isoformat()}) to {new.start_at.isoformat()} by DOCTOR"
    with SessionLocal() as db:
        assert db.get(Appointment, old_id).status == S.RESCHEDULED
    assert _audit("APPOINTMENT_RESCHEDULED", nid) == [(p.doc.id, "DOCTOR", "SUCCESS", "P001", "appointment", reason, "10.1.2.3")]


def test_a_booking_can_be_moved_to_a_slot_that_overlaps_itself(hours):
    """Its own time does not count as taken (ignore_appointment_id), and the old range is freed first."""
    with SessionLocal() as db:
        p = _people(db)
        s = _slots(db)
        old = _book(db, p, s[-1])
        new = service.reschedule(db, p.doc, old, s[-1].start_at)
        assert (new.start_at, new.status, old.status) == (s[-1].start_at, S.CONFIRMED, S.RESCHEDULED)


def test_moving_to_a_taken_slot_changes_nothing(hours):
    with SessionLocal() as db:
        p = _people(db)
        s = _slots(db)
        mine = _book(db, p, s[-1])
        _book(db, p, s[-2], user=p.pat2)
        with pytest.raises(AppError) as e:
            service.reschedule(db, p.pat, mine, s[-2].start_at)
        assert mine.status == S.REQUESTED
    assert _err(e) == (409, "SLOT_UNAVAILABLE", "That time is not available any more. Please pick another slot.")


def test_cancelled_booking_cannot_be_rescheduled(hours):
    with SessionLocal() as db:
        p = _people(db)
        s = _slots(db)
        appt = _book(db, p, s[-1])
        service.cancel(db, p.pat, appt, None)
        with pytest.raises(AppError) as e:
            service.reschedule(db, p.pat, appt, s[-2].start_at)
    assert _err(e) == (409, "INVALID_STATE", "This appointment can't be rescheduled (it is CANCELLED).")
