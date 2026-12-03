"""Extra tests for app/modules/appointments/service.py (part 2): exact outputs of add_time_off,
replace_weekly_hours, generate_slots, _insert, serialize_rule and bookable_doctor.
They call the service directly with fixed times, so every boundary is checked exactly."""
from datetime import date, datetime, time, timedelta, timezone

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import Appointment, AppointmentStatus, DoctorAvailability, DoctorTimeOff, User
from app.modules.appointments import service as svc

UTC = timezone.utc


def rule(weekday=0, start="10:00", end="11:00", slot=20, tz="UTC"):
    return {"weekday": weekday, "start_time": time.fromisoformat(start), "end_time": time.fromisoformat(end),
            "slot_minutes": slot, "timezone": tz}


def doctor_user(db, email="doctor@ddht.demo"):
    return db.scalar(select(User).where(User.email == email))


def err(fn, *a, **k):
    with pytest.raises(AppError) as e:
        fn(*a, **k)
    return e.value.status_code, e.value.code, e.value.message


def next_monday():
    d = datetime.now(UTC).date() + timedelta(days=2)
    return d + timedelta(days=(7 - d.weekday()) % 7)


def at(d, hh, mm=0):
    return datetime.combine(d, time(hh, mm), UTC)


# --- serialize_rule ----------------------------------------------------------------
def test_serialize_rule_exact_dict(client):
    with SessionLocal() as db:
        r = svc.replace_weekly_hours(db, doctor_user(db), [rule(3, "09:05", "17:45", 25, "Asia/Kolkata")])[0]
        assert svc.serialize_rule(r) == {"id": r.id, "weekday": 3, "start_time": "09:05", "end_time": "17:45",
                                         "slot_minutes": 25, "timezone": "Asia/Kolkata"}


# --- replace_weekly_hours --------------------------------------------------------------
@pytest.mark.parametrize("rows,code,msg", [
    ([rule(weekday=-1)], "INVALID_WEEKDAY", "Row 1: weekday must be 0 (Mon) to 6 (Sun)."),
    ([rule(), rule(weekday=7, start="12:00", end="13:00")], "INVALID_WEEKDAY", "Row 2: weekday must be 0 (Mon) to 6 (Sun)."),
    ([rule(start="11:00", end="11:00")], "INVALID_HOURS", "Row 1: start time must be before end time."),
    ([rule(start="12:00", end="11:00")], "INVALID_HOURS", "Row 1: start time must be before end time."),
    ([rule(slot=4)], "INVALID_SLOT_LENGTH", "Row 1: appointment length must be 5-180 minutes."),
    ([rule(start="08:00", end="12:00", slot=181)], "INVALID_SLOT_LENGTH", "Row 1: appointment length must be 5-180 minutes."),
    ([rule(start="10:00", end="10:19", slot=20)], "BLOCK_TOO_SHORT", "Row 1: the hours are shorter than one appointment."),
    ([rule(start="10:00", end="12:00"), rule(start="11:59", end="13:00")], "OVERLAPPING_HOURS",
     "Two blocks overlap on the same day. Please adjust them."),
    ([rule(start="10:00", end="12:00"), rule(start="09:00", end="10:01")], "OVERLAPPING_HOURS",
     "Two blocks overlap on the same day. Please adjust them."),
])
def test_replace_weekly_hours_rejects_with_exact_message(client, rows, code, msg):
    with SessionLocal() as db:
        assert err(svc.replace_weekly_hours, db, doctor_user(db), rows) == (422, code, msg)


def test_replace_weekly_hours_invalid_timezone(client):
    with SessionLocal() as db:
        assert err(svc.replace_weekly_hours, db, doctor_user(db), [rule(tz="Mars/Base")]) == (
            422, "INVALID_TIMEZONE", "Unknown time zone 'Mars/Base'.")


def test_replace_weekly_hours_accepts_boundaries_and_replaces_old_rows(client):
    rows = [rule(0, "10:00", "10:05", 5), rule(6, "00:00", "03:00", 180), rule(0, "10:05", "11:00", 20),
            rule(1, "10:00", "12:00", 20)]  # adjacent blocks on Monday are fine; same hours on another day too
    with SessionLocal() as db:
        u = doctor_user(db)
        svc.replace_weekly_hours(db, u, [rule(4), rule(5)])
        out = svc.replace_weekly_hours(db, u, rows)
        assert [(r.weekday, r.start_time, r.end_time, r.slot_minutes, r.timezone) for r in out] == [
            (r["weekday"], r["start_time"], r["end_time"], r["slot_minutes"], r["timezone"]) for r in rows]
        stored = db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == u.doctor.id)).all()
        assert sorted((r.weekday, r.start_time) for r in stored) == sorted((r["weekday"], r["start_time"]) for r in rows)
        assert all(r.doctor_id == u.doctor.id for r in stored)
        assert svc.replace_weekly_hours(db, u, []) == []
        assert db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == u.doctor.id)).all() == []


def test_replace_weekly_hours_only_touches_own_rows(client):
    with SessionLocal() as db:
        d1, d2 = doctor_user(db), doctor_user(db, "anjali@ddht.demo")
        if d2 is None:
            pytest.skip("second demo doctor not found")
        svc.replace_weekly_hours(db, d2, [rule(2)])
        svc.replace_weekly_hours(db, d1, [rule(3)])
        assert [r.weekday for r in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == d2.doctor.id))] == [2]


# --- add_time_off ------------------------------------------------------------------
def test_add_time_off_rejects_reversed_dates(client):
    with SessionLocal() as db:
        assert err(svc.add_time_off, db, doctor_user(db), date(2030, 1, 2), date(2030, 1, 1), None) == (
            422, "INVALID_DATES", "The start date must be on or before the end date.")


@pytest.mark.parametrize("reason,stored", [("  Conference  ", "Conference"), ("   ", None), ("", None), (None, None)])
def test_add_time_off_single_day_and_reason(client, reason, stored):
    with SessionLocal() as db:
        u = doctor_user(db)
        row = svc.add_time_off(db, u, date(2030, 1, 1), date(2030, 1, 1), reason)
        assert (row.doctor_id, row.start_date, row.end_date, row.reason) == (u.doctor.id, date(2030, 1, 1), date(2030, 1, 1), stored)
        assert row.has_existing_appointments is False
        assert db.get(DoctorTimeOff, row.id).reason == stored


def _appt(db, u, start, status=AppointmentStatus.REQUESTED, patient_id="P001"):
    patient_user = db.scalar(select(User).where(User.email == "patient@ddht.demo"))
    a = Appointment(patient_id=patient_id, doctor_id=u.doctor.id, start_at=start, end_at=start + timedelta(minutes=20),
                    status=status, created_by_user_id=patient_user.id)
    db.add(a); db.commit()
    return a


@pytest.mark.parametrize("start_off,end_off,expected", [
    (0, 0, True),     # same day
    (-1, 0, True),    # range ending that day
    (0, 2, True),     # range starting that day
    (1, 3, False),    # starts the day after
    (-3, -1, False),  # ends the day before
])
def test_add_time_off_flags_clashing_appointments(client, start_off, end_off, expected):
    d = date(2030, 3, 6)
    with SessionLocal() as db:
        u = doctor_user(db)
        _appt(db, u, at(d, 0))  # midnight UTC: the very first moment of the day
        _appt(db, u, at(d, 23, 40), patient_id="P002")  # last slot of the day
        row = svc.add_time_off(db, u, d + timedelta(days=start_off), d + timedelta(days=end_off), None)
        assert row.has_existing_appointments is expected


def test_add_time_off_ignores_cancelled_and_other_doctors(client):
    d = date(2030, 4, 10)
    with SessionLocal() as db:
        u = doctor_user(db)
        _appt(db, u, at(d, 9), status=AppointmentStatus.CANCELLED)
        assert svc.add_time_off(db, u, d, d, None).has_existing_appointments is False
        _appt(db, u, at(d, 10))
        assert svc.add_time_off(db, u, d, d, None).has_existing_appointments is True
        d2 = doctor_user(db, "anjali@ddht.demo")
        if d2 is not None:
            assert svc.add_time_off(db, d2, d, d, None).has_existing_appointments is False


# --- generate_slots -------------------------------------------------------------------
def _hours(db, *rows):
    u = doctor_user(db)
    svc.replace_weekly_hours(db, u, list(rows))
    return u.doctor.id


def starts(slots):
    return [(s.start_at, s.end_at) for s in slots]


def test_generate_slots_exact_list_for_one_day(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "11:00", 20))
        got = svc.generate_slots(db, did, days=1, now=at(mon, 0))
        assert starts(got) == [(at(mon, 10), at(mon, 10, 20)), (at(mon, 10, 20), at(mon, 10, 40)), (at(mon, 10, 40), at(mon, 11))]
        assert all(isinstance(s, svc.Slot) and s.start_at.tzinfo is not None for s in got)


def test_generate_slots_partial_last_slot_is_dropped(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "10:50", 20))
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=at(mon, 0))] == [at(mon, 10), at(mon, 10, 20)]


def test_generate_slots_now_and_horizon_are_exclusive(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "11:00", 20))
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=at(mon, 10))] == [at(mon, 10, 20), at(mon, 10, 40)]
        # horizon = Monday 10:20: the 10:00 slot is in, the 10:20 slot is not
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=at(mon, 10, 20) - timedelta(days=1))] == [at(mon, 10)]


def test_generate_slots_days_default_and_cap(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, *[rule(w, "10:00", "11:00", 30) for w in range(7)])
        now = at(mon, 0)
        week = svc.generate_slots(db, did, days=7, now=now)
        assert len(week) == 14 and week[0].start_at == at(mon, 10) and week[-1].start_at == at(mon + timedelta(days=6), 10, 30)
        full = svc.generate_slots(db, did, now=now)
        assert len(full) == 60  # 30 days x 2
        assert starts(svc.generate_slots(db, did, days=999, now=now)) == starts(full)
        assert starts(svc.generate_slots(db, did, days=0, now=now)) == starts(full)  # 0 means "use the window"
        assert len(svc.generate_slots(db, did, days=2, now=now)) == 4


def test_generate_slots_no_rules_means_no_slots(client):
    with SessionLocal() as db:
        did = _hours(db)
        assert svc.generate_slots(db, did, now=at(next_monday(), 0)) == []


def test_generate_slots_uses_the_rule_time_zone(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "10:30", 30, "Asia/Kolkata"))
        assert starts(svc.generate_slots(db, did, days=2, now=at(mon, 0) - timedelta(hours=6))) == [
            (at(mon, 4, 30), at(mon, 5))]


def test_generate_slots_skips_time_off_days_inclusive(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, *[rule(w, "10:00", "10:30", 30) for w in range(7)])
        u = doctor_user(db)
        svc.add_time_off(db, u, mon + timedelta(days=1), mon + timedelta(days=2), None)
        got = [s.start_at.date() for s in svc.generate_slots(db, did, days=4, now=at(mon, 0))]
        assert got == [mon, mon + timedelta(days=3)]


def test_generate_slots_old_time_off_is_ignored_and_recent_kept(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, *[rule(w, "10:00", "10:30", 30) for w in range(7)])
        u = doctor_user(db)
        svc.add_time_off(db, u, mon - timedelta(days=5), mon - timedelta(days=2), None)
        assert [s.start_at.date() for s in svc.generate_slots(db, did, days=2, now=at(mon, 0))] == [mon, mon + timedelta(days=1)]
        svc.add_time_off(db, u, mon, mon, None)
        assert [s.start_at.date() for s in svc.generate_slots(db, did, days=2, now=at(mon, 0))] == [mon + timedelta(days=1)]


def test_generate_slots_removes_taken_and_can_ignore_one(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "11:00", 20))
        u = doctor_user(db)
        a = _appt(db, u, at(mon, 10, 20))
        _appt(db, u, at(mon, 10, 40), status=AppointmentStatus.CANCELLED, patient_id="P002")
        now = at(mon, 0)
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=now)] == [at(mon, 10), at(mon, 10, 40)]
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=now, ignore_appointment_id=a.id)] == [
            at(mon, 10), at(mon, 10, 20), at(mon, 10, 40)]


def test_generate_slots_partial_overlap_blocks_both_neighbours(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "10:00", "11:00", 20))
        u = doctor_user(db)
        a = _appt(db, u, at(mon, 10, 10))  # 10:10-10:30 overlaps the 10:00 and 10:20 slots
        assert [s.start_at for s in svc.generate_slots(db, did, days=1, now=at(mon, 0))] == [at(mon, 10, 40)]
        a.start_at, a.end_at = at(mon, 9, 40), at(mon, 10)  # touching the start only: no overlap
        db.commit()
        assert len(svc.generate_slots(db, did, days=1, now=at(mon, 0))) == 3


def test_generate_slots_are_sorted_and_unique(client):
    mon = next_monday()
    with SessionLocal() as db:
        did = _hours(db, rule(0, "11:00", "12:00", 30), rule(0, "09:00", "10:00", 30))
        got = svc.generate_slots(db, did, days=1, now=at(mon, 0))
        assert [s.start_at for s in got] == [at(mon, 9), at(mon, 9, 30), at(mon, 11), at(mon, 11, 30)]


# --- bookable_doctor -------------------------------------------------------------------
def test_bookable_doctor_cases(client):
    with SessionLocal() as db:
        assert svc.bookable_doctor(db, "D001").id == "D001"
        assert err(svc.bookable_doctor, db, "D999") == (404, "DOCTOR_NOT_FOUND", "Doctor not found.")
        assert err(svc.bookable_doctor, db, "D003") == (
            409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
        doc = svc.bookable_doctor(db, "D001")
        doc.user.is_active = False
        db.flush()
        assert err(svc.bookable_doctor, db, "D001") == (404, "DOCTOR_NOT_FOUND", "Doctor not found.")
        db.rollback()


# --- _insert -----------------------------------------------------------------------------
def test_insert_maps_overlap_errors(client):
    mon = next_monday()
    with SessionLocal() as db:
        u = doctor_user(db)
        _appt(db, u, at(mon, 10))
        pu = db.scalar(select(User).where(User.email == "patient@ddht.demo")).id

        def new(patient_id, doctor_id, start):
            return Appointment(patient_id=patient_id, doctor_id=doctor_id, start_at=start, end_at=start + timedelta(minutes=20),
                               status=AppointmentStatus.REQUESTED, created_by_user_id=pu)
        assert err(svc._insert, db, new("P002", u.doctor.id, at(mon, 10, 10))) == (
            409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
        d2 = doctor_user(db, "anjali@ddht.demo")
        if d2 is not None:
            assert err(svc._insert, db, new("P001", d2.doctor.id, at(mon, 10, 10))) == (
                409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
        ok = new("P002", u.doctor.id, at(mon, 10, 20))
        assert svc._insert(db, ok) is None and ok.id and db.get(Appointment, ok.id) is ok


def test_insert_reraises_other_integrity_errors(client):
    from sqlalchemy.exc import IntegrityError
    with SessionLocal() as db:
        pu = db.scalar(select(User).where(User.email == "patient@ddht.demo")).id
        bad = Appointment(patient_id="P999", doctor_id="D001", start_at=at(date(2030, 5, 1), 10),
                          end_at=at(date(2030, 5, 1), 10, 20), status=AppointmentStatus.REQUESTED, created_by_user_id=pu)
        with pytest.raises(IntegrityError):
            svc._insert(db, bad)


# --- audit entries --------------------------------------------------------------------
def _last_log(db):
    from app.models import AccessLog
    db.expire_all()
    return db.scalars(select(AccessLog).order_by(AccessLog.id.desc()).limit(1)).one()


def test_weekly_hours_and_time_off_are_audited_exactly(client):
    with SessionLocal() as db:
        u = doctor_user(db)
        svc.replace_weekly_hours(db, u, [rule(0), rule(1)])
        log = _last_log(db)
        assert (log.action, log.result, log.user_id, log.user_email, log.resource_type, log.resource_id, log.reason) == (
            "AVAILABILITY_UPDATED", "SUCCESS", u.id, u.email, "availability", u.doctor.id, "2 weekly block(s)")
        row = svc.add_time_off(db, u, date(2030, 6, 1), date(2030, 6, 3), "Trip")
        log = _last_log(db)
        assert (log.action, log.result, log.user_id, log.user_email, log.resource_type, log.resource_id, log.reason) == (
            "AVAILABILITY_UPDATED", "SUCCESS", u.id, u.email, "time_off", str(row.id), "2030-06-01..2030-06-03")
