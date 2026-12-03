"""Extra unit tests for appointments/service.py (part 3), written to kill surviving mutants.

Covers serialize_appointment, complete_appointment, list_appointments, mark_no_show, get_for_participant,
record_visit, _require_doctor, notify, _check_can_close and zone. All data is fictional demo data.
"""

from datetime import date, datetime, timedelta, timezone

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.db.session import SessionLocal
from app.models import (
    Appointment,
    AppointmentStatus,
    Doctor,
    DoctorPatientRelationship,
    Notification,
    Patient,
    User,
)
from app.modules.appointments import service as svc


def now():
    return datetime.now(timezone.utc)


def user(db, email):
    return db.scalar(select(User).where(User.email == email))


def make(db, *, patient_id="P003", doctor_id="D001", start=None, minutes=20, status=AppointmentStatus.CONFIRMED,
         tz="Asia/Kolkata", reason="Fictional test visit", cancel_reason=None):
    start = start or now() - timedelta(minutes=30)
    a = Appointment(patient_id=patient_id, doctor_id=doctor_id, start_at=start, end_at=start + timedelta(minutes=minutes),
                    status=status, reason=reason, cancel_reason=cancel_reason, patient_timezone=tz,
                    created_by_user_id=db.get(Patient, patient_id).user_id)
    db.add(a)
    db.commit()
    db.refresh(a)
    return a


def code(exc):
    return exc.value.code if hasattr(exc.value, "code") else exc.value.detail["code"]


def err(exc):
    e = exc.value
    return getattr(e, "status_code", None), getattr(e, "code", None), getattr(e, "message", None)


# --------------------------------------------------------------------------- zone
def test_zone_returns_the_named_zone_and_rejects_unknown(client):
    assert svc.zone("Asia/Kolkata").key == "Asia/Kolkata"
    for bad in ("Not/AZone", "", None):
        with pytest.raises(AppError) as e:
            svc.zone(bad)
        assert err(e)[:2] == (422, "INVALID_TIMEZONE")
    with pytest.raises(AppError) as e:
        svc.zone("Mars/Base")
    assert err(e)[2] == "Unknown time zone 'Mars/Base'."


# --------------------------------------------------------------------------- notify
def test_notify_stores_exact_fields_and_truncates(client):
    with SessionLocal() as db:
        uid = user(db, "aman@ddht.demo").id
        svc.notify(db, uid, "KIND_A", "T" * 250, "B" * 600, "/x")
        svc.notify(db, uid, "KIND_B", "Short", None, None)
        svc.notify(db, uid, "KIND_C", "Empty body", "", None)
        db.commit()
        rows = {n.kind: n for n in db.scalars(select(Notification).where(Notification.user_id == uid,
                                                                       Notification.kind.like("KIND_%")))}
        assert rows["KIND_A"].title == "T" * 200 and rows["KIND_A"].body == "B" * 500 and rows["KIND_A"].link == "/x"
        assert rows["KIND_A"].user_id == uid
        assert rows["KIND_B"].title == "Short" and rows["KIND_B"].body is None and rows["KIND_B"].link is None
        assert rows["KIND_C"].body is None
        assert rows["KIND_A"].read_at is None


# --------------------------------------------------------------------------- record_visit
def test_record_visit_creates_then_updates_dates_and_count(client):
    with SessionLocal() as db:
        svc.record_visit(db, "D002", "P003", date(2026, 5, 10))
        db.commit()
        rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D002",
                                                                DoctorPatientRelationship.patient_id == "P003"))
        assert (rel.visit_count, rel.first_visit_date, rel.last_visit_date) == (1, date(2026, 5, 10), date(2026, 5, 10))
        svc.record_visit(db, "D002", "P003", date(2026, 3, 1))   # earlier: moves first, keeps last
        db.commit()
        assert (rel.visit_count, rel.first_visit_date, rel.last_visit_date) == (2, date(2026, 3, 1), date(2026, 5, 10))
        svc.record_visit(db, "D002", "P003", date(2026, 8, 20))  # later: moves last, keeps first
        db.commit()
        assert (rel.visit_count, rel.first_visit_date, rel.last_visit_date) == (3, date(2026, 3, 1), date(2026, 8, 20))
        n = len(list(db.scalars(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D002",
                                                                        DoctorPatientRelationship.patient_id == "P003"))))
        assert n == 1


# --------------------------------------------------------------------------- _require_doctor / _check_can_close
def test_require_doctor_messages_and_roles(client):
    with SessionLocal() as db:
        a = make(db)
        svc._require_doctor(user(db, "doctor@ddht.demo"), a, "x")  # assigned doctor: no error
        for email in ("anjali@ddht.demo", "aman@ddht.demo", "admin@ddht.demo"):
            with pytest.raises(AppError) as e:
                svc._require_doctor(user(db, email), a, "do the thing")
            assert err(e) == (403, "FORBIDDEN", "Only the assigned doctor can do the thing.")


def test_check_can_close_states_and_start_time(client):
    with SessionLocal() as db:
        svc._check_can_close(make(db), "closed")  # confirmed + started: fine
        started_now = make(db, start=now() - timedelta(seconds=1), patient_id="P002")
        svc._check_can_close(started_now, "closed")
        for i, st in enumerate((AppointmentStatus.REQUESTED, AppointmentStatus.CANCELLED, AppointmentStatus.COMPLETED,
                                AppointmentStatus.NO_SHOW)):
            a = make(db, status=st, patient_id="P001", start=now() - timedelta(hours=3 + i))
            with pytest.raises(AppError) as e:
                svc._check_can_close(a, "closed")
            assert err(e) == (409, "INVALID_STATE", f"Only a confirmed appointment can be closed (this one is {st.value}).")
        future = make(db, start=now() + timedelta(hours=2), patient_id="P001")
        with pytest.raises(AppError) as e:
            svc._check_can_close(future, "closed")
        assert err(e) == (409, "NOT_STARTED", "An appointment can be closed only after its start time.")


# --------------------------------------------------------------------------- complete / no-show
def test_complete_appointment_full_effects(client):
    with SessionLocal() as db:
        doc = user(db, "doctor@ddht.demo")
        start = datetime(2026, 1, 1, 20, 0, tzinfo=timezone.utc)  # 1:30 next day in Asia/Kolkata
        a = make(db, start=start)
        before = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D001",
                                                                   DoctorPatientRelationship.patient_id == "P003"))
        assert before is None
        out = svc.complete_appointment(db, doc, a)
        assert out is a and a.status == AppointmentStatus.COMPLETED
        db.expire_all()
        assert db.get(Appointment, a.id).status == AppointmentStatus.COMPLETED
        rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D001",
                                                                DoctorPatientRelationship.patient_id == "P003"))
        assert rel.visit_count == 1 and rel.first_visit_date == date(2026, 1, 2) == rel.last_visit_date
        n = db.scalar(select(Notification).where(Notification.user_id == db.get(Patient, "P003").user_id,
                                                 Notification.kind == "CONSULTATION_COMPLETED"))
        assert n.title == "Consultation completed"
        assert n.body == f"Your consultation with {db.get(Doctor, 'D001').full_name} has been marked as completed."
        assert n.link == f"/patient/appointments?focus={a.id}"


def test_complete_uses_utc_date_without_patient_timezone(client):
    with SessionLocal() as db:
        a = make(db, start=datetime(2026, 1, 1, 20, 0, tzinfo=timezone.utc), tz=None)
        svc.complete_appointment(db, user(db, "doctor@ddht.demo"), a)
        rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D001",
                                                                DoctorPatientRelationship.patient_id == "P003"))
        assert rel.first_visit_date == date(2026, 1, 1)


def test_complete_and_no_show_refuse_wrong_user_and_state(client):
    with SessionLocal() as db:
        a = make(db)
        with pytest.raises(AppError) as e:
            svc.complete_appointment(db, user(db, "anjali@ddht.demo"), a)
        assert err(e) == (403, "FORBIDDEN", "Only the assigned doctor can mark this appointment as completed.")
        with pytest.raises(AppError) as e:
            svc.mark_no_show(db, user(db, "aman@ddht.demo"), a)
        assert err(e) == (403, "FORBIDDEN", "Only the assigned doctor can mark a no-show.")
        doc = user(db, "doctor@ddht.demo")
        req = make(db, status=AppointmentStatus.REQUESTED, patient_id="P002", start=now() - timedelta(hours=2))
        with pytest.raises(AppError) as e:
            svc.complete_appointment(db, doc, req)
        assert err(e) == (409, "INVALID_STATE", "Only a confirmed appointment can be marked completed (this one is REQUESTED).")
        with pytest.raises(AppError) as e:
            svc.mark_no_show(db, doc, req)
        assert err(e) == (409, "INVALID_STATE",
                          "Only a confirmed appointment can be marked as a no-show (this one is REQUESTED).")
        fut = make(db, start=now() + timedelta(hours=1), patient_id="P001")
        with pytest.raises(AppError) as e:
            svc.mark_no_show(db, doc, fut)
        assert err(e) == (409, "NOT_STARTED", "An appointment can be marked as a no-show only after its start time.")
        with pytest.raises(AppError) as e:
            svc.complete_appointment(db, doc, fut)
        assert err(e) == (409, "NOT_STARTED", "An appointment can be marked completed only after its start time.")
        assert a.status == AppointmentStatus.CONFIRMED and fut.status == AppointmentStatus.CONFIRMED


def test_mark_no_show_full_effects(client):
    with SessionLocal() as db:
        a = make(db)
        out = svc.mark_no_show(db, user(db, "doctor@ddht.demo"), a)
        assert out is a
        db.expire_all()
        assert db.get(Appointment, a.id).status == AppointmentStatus.NO_SHOW
        assert db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == "D001",
                                                                 DoctorPatientRelationship.patient_id == "P003")) is None
        n = db.scalar(select(Notification).where(Notification.user_id == db.get(Patient, "P003").user_id,
                                                 Notification.kind == "CONSULTATION_NO_SHOW"))
        assert n.title == "Missed appointment"
        assert n.body == f"{db.get(Doctor, 'D001').full_name} marked your appointment as missed. You can book a new time."
        assert n.link == f"/patient/appointments?focus={a.id}"


# --------------------------------------------------------------------------- get_for_participant
def test_get_for_participant_who_may_see(client):
    with SessionLocal() as db:
        a = make(db)
        assert svc.get_for_participant(db, user(db, "aman@ddht.demo"), a.id) is a
        assert svc.get_for_participant(db, user(db, "doctor@ddht.demo"), a.id) is a
        adm = user(db, "admin@ddht.demo")
        assert svc.get_for_participant(db, adm, a.id, allow_admin=True) is a
        for u, kw in ((adm, {}), (user(db, "anjali@ddht.demo"), {}), (user(db, "priya@ddht.demo"), {}),
                      (user(db, "anjali@ddht.demo"), {"allow_admin": True}),
                      (user(db, "priya@ddht.demo"), {"allow_admin": True})):
            with pytest.raises(AppError) as e:
                svc.get_for_participant(db, u, a.id, **kw)
            assert err(e) == (404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
        with pytest.raises(AppError) as e:
            svc.get_for_participant(db, adm, "no-such-id", allow_admin=True)
        assert err(e) == (404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")


# --------------------------------------------------------------------------- list_appointments
def test_list_appointments_filters_and_orders(client):
    with SessionLocal() as db:
        t = now()
        fut_req = make(db, start=t + timedelta(days=2), status=AppointmentStatus.REQUESTED)
        fut_conf = make(db, start=t + timedelta(days=1), status=AppointmentStatus.CONFIRMED)
        open_conf = make(db, start=t - timedelta(hours=2))                        # started, still CONFIRMED
        old_req = make(db, start=t - timedelta(days=1, hours=3), status=AppointmentStatus.REQUESTED)  # ended
        done = make(db, start=t - timedelta(days=2), status=AppointmentStatus.COMPLETED)
        fut_cancel = make(db, start=t + timedelta(days=3), status=AppointmentStatus.CANCELLED)
        other_doc = make(db, doctor_id="D002", start=t + timedelta(days=4), status=AppointmentStatus.REQUESTED)
        other_pat = make(db, patient_id="P002", start=t + timedelta(days=5), status=AppointmentStatus.REQUESTED)
        mine = {fut_req.id, fut_conf.id, open_conf.id, old_req.id, done.id, fut_cancel.id, other_doc.id}

        pat = user(db, "aman@ddht.demo")
        up = [a.id for a in svc.list_appointments(db, pat, "upcoming")]
        assert set(up) & mine == {open_conf.id, fut_conf.id, fut_req.id, other_doc.id}
        assert [i for i in up if i in mine] == [open_conf.id, fut_conf.id, fut_req.id, other_doc.id]  # oldest first
        assert other_pat.id not in up

        past = [a.id for a in svc.list_appointments(db, pat, "past")]
        assert set(past) & mine == {old_req.id, done.id, fut_cancel.id}
        assert [i for i in past if i in mine] == [fut_cancel.id, old_req.id, done.id]  # newest first
        assert open_conf.id not in past and other_pat.id not in past

        everything = [a.id for a in svc.list_appointments(db, pat, "all")]
        assert set(everything) >= mine and other_pat.id not in everything
        assert [i for i in everything if i in mine] == [other_doc.id, fut_cancel.id, fut_req.id, fut_conf.id,
                                                        open_conf.id, old_req.id, done.id]

        doc = user(db, "doctor@ddht.demo")
        dup = [a.id for a in svc.list_appointments(db, doc, "upcoming")]
        assert other_doc.id not in dup and other_pat.id in dup and fut_req.id in dup
        assert all(a.doctor_id == "D001" for a in svc.list_appointments(db, doc, "all"))
        assert all(a.patient_id == "P003" for a in svc.list_appointments(db, pat, "all"))

        adm = [a.id for a in svc.list_appointments(db, user(db, "admin@ddht.demo"), "all")]
        assert set(adm) >= mine | {other_pat.id}


def test_list_past_includes_ended_requested_but_not_open_confirmed_boundary(client):
    with SessionLocal() as db:
        t = now()
        ended_conf = make(db, start=t - timedelta(hours=5), minutes=20)  # CONFIRMED and ended: still "upcoming"
        pat = user(db, "aman@ddht.demo")
        assert ended_conf.id in [a.id for a in svc.list_appointments(db, pat, "upcoming")]
        assert ended_conf.id not in [a.id for a in svc.list_appointments(db, pat, "past")]
        running_req = make(db, start=t - timedelta(minutes=5), minutes=60, status=AppointmentStatus.REQUESTED,
                           patient_id="P002")
        p2 = user(db, "priya@ddht.demo")
        assert running_req.id in [a.id for a in svc.list_appointments(db, p2, "upcoming")]
        assert running_req.id not in [a.id for a in svc.list_appointments(db, p2, "past")]


# --------------------------------------------------------------------------- serialize_appointment
def test_serialize_every_field_for_the_patient_upcoming_requested(client):
    with SessionLocal() as db:
        start = (now() + timedelta(days=2)).replace(microsecond=0)
        a = make(db, start=start, minutes=25, status=AppointmentStatus.REQUESTED, reason="Cough",
                 cancel_reason=None)
        pat = user(db, "aman@ddht.demo")
        d = db.get(Doctor, "D001")
        out = svc.serialize_appointment(a, pat)
        assert out == {
            "id": a.id, "status": "REQUESTED", "appointment_type": a.appointment_type,
            "start_at": start.isoformat(), "end_at": (start + timedelta(minutes=25)).isoformat(),
            "duration_minutes": 25,
            "doctor": {"id": "D001", "name": d.full_name, "specialization": d.specialization,
                       "hospital": d.hospital.name if d.hospital else None},
            "patient": {"id": "P003", "name": a.patient.full_name, "gender": a.patient.gender},
            "rescheduled_from_id": None, "confirmed_at": None, "cancelled_at": None,
            "created_at": a.created_at.astimezone(timezone.utc).isoformat(),
            "can_cancel": True, "can_reschedule": True, "can_confirm": False,
            "reason": "Cough", "cancel_reason": None,
            "reschedule_until": (start - timedelta(hours=6)).isoformat(),
            "can_complete": False, "can_mark_no_show": False,
        }
        assert out["start_at"].endswith("+00:00")


def test_serialize_for_doctor_admin_and_outsiders(client):
    with SessionLocal() as db:
        start = (now() + timedelta(days=2)).replace(microsecond=0)
        a = make(db, start=start, status=AppointmentStatus.REQUESTED, reason="Fever", cancel_reason="n/a")
        doc = svc.serialize_appointment(a, user(db, "doctor@ddht.demo"))
        assert (doc["can_cancel"], doc["can_reschedule"], doc["can_confirm"]) == (True, True, True)
        assert "reschedule_until" not in doc and doc["reason"] == "Fever" and doc["cancel_reason"] == "n/a"
        assert doc["can_complete"] is False and doc["can_mark_no_show"] is False

        adm = svc.serialize_appointment(a, user(db, "admin@ddht.demo"))
        assert "reason" not in adm and "cancel_reason" not in adm and "reschedule_until" not in adm
        assert (adm["can_cancel"], adm["can_reschedule"], adm["can_confirm"], adm["can_complete"]) == (False,) * 4

        for email in ("anjali@ddht.demo", "priya@ddht.demo"):
            o = svc.serialize_appointment(a, user(db, email))
            assert (o["can_cancel"], o["can_reschedule"], o["can_confirm"], o["can_mark_no_show"]) == (False,) * 4
            assert "reschedule_until" not in o and o["reason"] == "Fever"

        a.status = AppointmentStatus.CONFIRMED
        a.confirmed_at = start - timedelta(days=1)
        doc = svc.serialize_appointment(a, user(db, "doctor@ddht.demo"))
        assert doc["can_confirm"] is False and doc["can_cancel"] is True
        assert doc["confirmed_at"] == (start - timedelta(days=1)).isoformat()


def test_serialize_patient_inside_cutoff_and_past_and_closed(client):
    with SessionLocal() as db:
        pat = user(db, "aman@ddht.demo")
        doc = user(db, "doctor@ddht.demo")
        soon = make(db, start=now() + timedelta(hours=3), status=AppointmentStatus.CONFIRMED)
        o = svc.serialize_appointment(soon, pat)
        assert o["can_cancel"] is True and o["can_reschedule"] is False and o["can_confirm"] is False
        assert o["reschedule_until"] == (soon.start_at - timedelta(hours=6)).astimezone(timezone.utc).isoformat()
        d = svc.serialize_appointment(soon, doc)
        assert d["can_reschedule"] is True and d["can_complete"] is False

        started = make(db, start=now() - timedelta(minutes=10), patient_id="P002")
        d = svc.serialize_appointment(started, doc)
        assert d["can_complete"] is True and d["can_mark_no_show"] is True
        assert d["can_cancel"] is False and d["can_reschedule"] is False and d["can_confirm"] is False
        p = svc.serialize_appointment(started, user(db, "priya@ddht.demo"))
        assert p["can_complete"] is False and p["can_mark_no_show"] is False and "reschedule_until" not in p
        assert svc.serialize_appointment(started, user(db, "anjali@ddht.demo"))["can_complete"] is False

        started_req = make(db, start=now() - timedelta(hours=4), status=AppointmentStatus.REQUESTED, patient_id="P001")
        assert svc.serialize_appointment(started_req, doc)["can_complete"] is False

        future_cancel = make(db, start=now() + timedelta(days=3), status=AppointmentStatus.CANCELLED)
        future_cancel.cancelled_at = datetime(2026, 1, 5, 10, 0, tzinfo=timezone.utc)
        o = svc.serialize_appointment(future_cancel, pat)
        assert o["can_cancel"] is False and o["can_reschedule"] is False and "reschedule_until" not in o
        assert o["cancelled_at"] == "2026-01-05T10:00:00+00:00" and o["status"] == "CANCELLED"


def test_serialize_converts_times_to_utc_and_duration(client):
    with SessionLocal() as db:
        ist = timezone(timedelta(hours=5, minutes=30))
        start = datetime(2026, 1, 1, 10, 0, tzinfo=ist)
        a = make(db, start=start, minutes=45, status=AppointmentStatus.COMPLETED)
        o = svc.serialize_appointment(a, user(db, "doctor@ddht.demo"))
        assert o["start_at"] == "2026-01-01T04:30:00+00:00" and o["end_at"] == "2026-01-01T05:15:00+00:00"
        assert o["duration_minutes"] == 45 and o["can_complete"] is False
