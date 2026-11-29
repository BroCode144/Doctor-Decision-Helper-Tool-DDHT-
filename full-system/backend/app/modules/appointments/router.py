"""Availability, appointments and notifications endpoints."""

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.core.config import get_settings
from app.core.errors import AppError
from app.db.session import get_db
from app.models import DoctorAvailability, DoctorTimeOff, Notification, Role, User
from app.schemas import AppointmentCancel, AppointmentCreate, AppointmentUpdate, AvailabilityUpdate, TimeOffCreate
from app.modules.appointments import service as svc
from app.modules.booking import intake_engine
from app.modules.records import consent as consent_svc
from app.modules.booking import questionnaire
from app.shared.audit import Action, Result, audit

router = APIRouter(tags=["appointments"])
doctor_only = require_roles(Role.DOCTOR)


# ---------------------------------------------------------------------------
# Doctor's own availability (declared before /doctors/{doctor_id}/... so "me" isn't read as an id)
# ---------------------------------------------------------------------------
@router.get("/doctors/me/availability")
def my_availability(user: User = Depends(doctor_only), db: Session = Depends(get_db)):
    rules = db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == user.doctor.id)
                       .order_by(DoctorAvailability.weekday, DoctorAvailability.start_time))
    time_off = db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == user.doctor.id)
                          .order_by(DoctorTimeOff.start_date))
    return {
        "weekly_hours": [svc.serialize_rule(r) for r in rules],
        "time_off": [{"id": t.id, "start_date": t.start_date.isoformat(), "end_date": t.end_date.isoformat(),
                      "reason": t.reason} for t in time_off],
        "booking_window_days": get_settings().booking_window_days,
    }


@router.put("/doctors/me/availability")
def set_my_availability(body: AvailabilityUpdate, request: Request,
                        user: User = Depends(doctor_only), db: Session = Depends(get_db)):
    rules = svc.replace_weekly_hours(db, user, [r.model_dump() for r in body.weekly_hours], request)
    return {"weekly_hours": [svc.serialize_rule(r) for r in rules]}


@router.post("/doctors/me/time-off", status_code=201)
def add_my_time_off(body: TimeOffCreate, request: Request,
                    user: User = Depends(doctor_only), db: Session = Depends(get_db)):
    row = svc.add_time_off(db, user, body.start_date, body.end_date, body.reason, request)
    return {"id": row.id, "start_date": row.start_date.isoformat(), "end_date": row.end_date.isoformat(),
            "reason": row.reason, "has_existing_appointments": row.has_existing_appointments}


@router.delete("/doctors/me/time-off/{time_off_id}")
def delete_my_time_off(time_off_id: int, user: User = Depends(doctor_only), db: Session = Depends(get_db)):
    row = db.get(DoctorTimeOff, time_off_id)
    if row is None or row.doctor_id != user.doctor.id:
        raise AppError(404, "NOT_FOUND", "Time off not found.")
    db.delete(row)
    db.commit()
    return {"message": "Time off removed."}


# ---------------------------------------------------------------------------
# Public (authenticated) slot lookup
# ---------------------------------------------------------------------------
@router.get("/doctors/{doctor_id}/availability")
def doctor_slots(doctor_id: str, days: int = Query(None, ge=1, le=365),
                 _: User = Depends(get_current_user), db: Session = Depends(get_db)):
    doctor = svc.bookable_doctor(db, doctor_id)
    slots = svc.generate_slots(db, doctor.id, days=days)
    return {
        "doctor": {"id": doctor.id, "name": doctor.full_name, "specialization": doctor.specialization,
                   "hospital": doctor.hospital.name if doctor.hospital else None},
        "booking_window_days": get_settings().booking_window_days,
        "slots": [{"start_at": s.start_at.isoformat(), "end_at": s.end_at.isoformat()} for s in slots],
    }


# ---------------------------------------------------------------------------
# Appointments
# ---------------------------------------------------------------------------
@router.post("/appointments", status_code=201)
def create_appointment(body: AppointmentCreate, request: Request,
                       user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if user.role != Role.PATIENT or user.patient is None:
        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
    answers = questionnaire.validate(user.patient, body.answers)  # 422 before anything is booked
    appt = svc.book(db, user, body.doctor_id, body.start_at, body.reason, body.timezone, request, answers=answers)
    if body.intake:  # the intake chat / form; saved only with the patient's consent
        rec = intake_engine.save(db, user, appt.id, body.intake.get("form"))
        if rec is not None:
            audit(Action.RECORD_CREATED, Result.SUCCESS, user=user, patient_id=appt.patient_id, resource_type="intake",
                  resource_id=str(rec.id), reason="Intake saved with the booking", request=request)
            if rec.red_flag and not answers["red_flags"]:  # no clinical details in the notification
                svc.notify(db, appt.doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                           "Warning signs were confirmed in the intake chat. Please review now.",
                           f"/doctor/appointments?focus={appt.id}")
                db.commit()
    if body.share_records:  # the patient ticked "Allow this doctor to see my records"
        consent_svc.set_consent(db, appt.patient_id, appt.doctor_id, grant=True)
        audit(Action.CONSENT_GRANTED, Result.SUCCESS, user=user, patient_id=appt.patient_id, resource_type="doctor",
              resource_id=appt.doctor_id, reason="Given while booking", request=request)
    return svc.serialize_appointment(appt, user)


@router.get("/booking/questions")
def booking_questions(user: User = Depends(require_roles(Role.PATIENT))):
    """The required booking questions for this patient (pregnancy only if the profile says female, etc.)."""
    return questionnaire.questions(user.patient)


@router.get("/appointments")
def list_appointments(scope: str = Query("upcoming", pattern="^(upcoming|past|all)$"),
                      user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return [svc.serialize_appointment(a, user) for a in svc.list_appointments(db, user, scope)]


@router.get("/appointments/{appointment_id}")
def get_appointment(appointment_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return svc.serialize_appointment(svc.get_for_participant(db, user, appointment_id, allow_admin=True), user)


@router.patch("/appointments/{appointment_id}")
def update_appointment(appointment_id: str, body: AppointmentUpdate, request: Request,
                       user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    appt = svc.get_for_participant(db, user, appointment_id)
    if body.status and body.start_at:
        raise AppError(422, "ONE_CHANGE", "Confirm and reschedule are separate actions.")
    if body.status == "CONFIRMED":
        return svc.serialize_appointment(svc.confirm(db, user, appt, request), user)
    if body.start_at:
        return svc.serialize_appointment(svc.reschedule(db, user, appt, body.start_at, request), user)
    raise AppError(422, "NOTHING_TO_UPDATE", "Send status=CONFIRMED or a new start_at.")


@router.post("/appointments/{appointment_id}/cancel")
def cancel_appointment(appointment_id: str, request: Request, body: AppointmentCancel | None = None,
                       user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    appt = svc.get_for_participant(db, user, appointment_id)
    return svc.serialize_appointment(svc.cancel(db, user, appt, body.reason if body else None, request), user)


# ---------------------------------------------------------------------------
# After the appointment: completed or no-show (assigned doctor only)
# ---------------------------------------------------------------------------
@router.post("/appointments/{appointment_id}/complete")
def complete_appointment(appointment_id: str, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    appt = svc.get_for_participant(db, user, appointment_id)
    return svc.serialize_appointment(svc.complete_appointment(db, user, appt, request), user)


@router.post("/appointments/{appointment_id}/no-show")
def no_show(appointment_id: str, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    appt = svc.get_for_participant(db, user, appointment_id)
    return svc.serialize_appointment(svc.mark_no_show(db, user, appt, request), user)


# ---------------------------------------------------------------------------
# Notifications
# ---------------------------------------------------------------------------
def _serialize_notification(n: Notification) -> dict:
    return {"id": n.id, "kind": n.kind, "title": n.title, "body": n.body, "link": n.link,
            "read": n.read_at is not None, "created_at": n.created_at.isoformat()}


@router.get("/notifications")
def notifications(unread_only: bool = False, limit: int = Query(30, ge=1, le=100),
                  user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    q = select(Notification).where(Notification.user_id == user.id)
    if unread_only:
        q = q.where(Notification.read_at.is_(None))
    rows = db.scalars(q.order_by(Notification.created_at.desc(), Notification.id.desc()).limit(limit))
    unread = db.scalar(select(func.count()).select_from(Notification)
                       .where(Notification.user_id == user.id, Notification.read_at.is_(None))) or 0
    return {"unread": unread, "items": [_serialize_notification(n) for n in rows]}


@router.post("/notifications/{notification_id}/read")
def mark_read(notification_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    n = db.get(Notification, notification_id)
    if n is None or n.user_id != user.id:
        raise AppError(404, "NOT_FOUND", "Notification not found.")
    n.read_at = n.read_at or datetime.now(timezone.utc)
    db.commit()
    return _serialize_notification(n)


@router.post("/notifications/read-all")
def mark_all_read(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)
    for n in db.scalars(select(Notification).where(Notification.user_id == user.id, Notification.read_at.is_(None))):
        n.read_at = now
    db.commit()
    return {"message": "All notifications marked as read."}
