"""Doctor availability, appointment booking and in-app notifications.

Rules (decided with the project owner):
- Patients may book any active, admin-VERIFIED doctor.
- A booking starts as REQUESTED; the assigned doctor confirms, reschedules or cancels (declines).
- Patients may cancel any time before the start, and move it to another free time up to
  PATIENT_RESCHEDULE_CUTOFF (6 hours) before the start. The doctor may do both any time before the start.
- Slots come from the doctor's weekly hours (in the doctor's time zone) split into the
  slot length the doctor chose, minus time off, past slots and taken slots.
- Bookable up to BOOKING_WINDOW_DAYS ahead.
- Booking an appointment is NOT a previous visit and grants no access to medical records.
- Double booking is prevented by PostgreSQL exclusion constraints (and checked here first
  for a friendly message). All times are stored in UTC.

Completing an appointment:
- After the start time, the assigned doctor marks the appointment COMPLETED (the consultation took place) or
  NO_SHOW (the patient did not attend). COMPLETED records a previous visit (audited); record access still needs the
  patient's own consent. A booking alone is never a visit.
"""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from fastapi import Request
from sqlalchemy import and_, or_, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.errors import AppError
from app.models import (
    HealthAnswers,
    IntakeRecord,
    ACTIVE_APPOINTMENT_STATUSES,
    Appointment,
    AppointmentStatus,
    Doctor,
    DoctorAvailability,
    DoctorPatientRelationship,
    DoctorTimeOff,
    Notification,
    Role,
    User,
    VerificationStatus,
)
from app.shared.audit import Action, Result, audit

ACTIVE = tuple(AppointmentStatus(s) for s in ACTIVE_APPOINTMENT_STATUSES)
CHANGEABLE = (AppointmentStatus.REQUESTED, AppointmentStatus.CONFIRMED)
PATIENT_RESCHEDULE_CUTOFF = timedelta(hours=6)  # a patient can move a booking only until 6 hours before it starts


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def zone(name: str) -> ZoneInfo:
    try:
        return ZoneInfo(name)
    except (ZoneInfoNotFoundError, ValueError, TypeError):
        raise AppError(422, "INVALID_TIMEZONE", f"Unknown time zone '{name}'.")


# ---------------------------------------------------------------------------
# Notifications (never contain clinical details: a short title + a portal link)
# ---------------------------------------------------------------------------
def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))


# ---------------------------------------------------------------------------
# Slots
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Slot:
    start_at: datetime
    end_at: datetime


def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
    doctor = db.get(Doctor, doctor_id)
    if doctor is None or not doctor.user.is_active:
        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
    if doctor.verification_status != VerificationStatus.VERIFIED:
        raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
    return doctor


def generate_slots(db: Session, doctor_id: str, *, days: int | None = None, ignore_appointment_id: str | None = None,
                   now: datetime | None = None) -> list[Slot]:
    """Free slots from now until `days` ahead (max BOOKING_WINDOW_DAYS)."""
    window = get_settings().booking_window_days
    days = min(days or window, window)
    now = now or now_utc()
    horizon = now + timedelta(days=days)
    rules = list(db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)))
    if not rules:
        return []
    time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
    taken = list(db.scalars(select(Appointment).where(
        Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
        Appointment.end_at > now, Appointment.start_at < horizon,
        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
    )))

    slots: list[Slot] = []
    for rule in rules:
        tz = zone(rule.timezone)
        day = now.astimezone(tz).date()
        last = horizon.astimezone(tz).date()
        while day <= last:
            if day.weekday() == rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
                start = datetime.combine(day, rule.start_time, tz)
                block_end = datetime.combine(day, rule.end_time, tz)
                step = timedelta(minutes=rule.slot_minutes)
                while start + step <= block_end:
                    s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
                    if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                        slots.append(Slot(s, e))
                    start += step
            day += timedelta(days=1)
    unique = {(s.start_at, s.end_at): s for s in slots}
    return sorted(unique.values(), key=lambda s: s.start_at)


def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
    if start_at.tzinfo is None:
        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
    start_at = start_at.astimezone(timezone.utc)
    for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
        if slot.start_at == start_at:
            return slot
    raise AppError(409, "SLOT_UNAVAILABLE",
                   "That time is not available any more. Please pick another slot.")


# ---------------------------------------------------------------------------
# Serialization
# ---------------------------------------------------------------------------
def _utc(dt: datetime | None) -> str | None:
    """API times are always UTC ISO-8601; the browser converts to the viewer's time zone."""
    return dt.astimezone(timezone.utc).isoformat() if dt else None


def serialize_appointment(a: Appointment, viewer: User) -> dict:
    out = {
        "id": a.id,
        "status": a.status.value,
        "appointment_type": a.appointment_type,
        "start_at": _utc(a.start_at),
        "end_at": _utc(a.end_at),
        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                   "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
        # Minimum necessary identity only; booking never exposes medical records.
        "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
        "rescheduled_from_id": a.rescheduled_from_id,
        "confirmed_at": _utc(a.confirmed_at),
        "cancelled_at": _utc(a.cancelled_at),
        "created_at": _utc(a.created_at),
        "can_cancel": False,
        "can_reschedule": False,
        "can_confirm": False,
    }
    if viewer.role != Role.ADMIN:  # reason is between patient and doctor
        out["reason"] = a.reason
        out["cancel_reason"] = a.cancel_reason
    upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
    is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                     (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
    if upcoming and is_participant:
        out["can_cancel"] = out["can_reschedule"] = True
        if viewer.role == Role.PATIENT:
            until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
            out["reschedule_until"] = _utc(until)
            out["can_reschedule"] = now_utc() < until
        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED

    now = now_utc()
    is_doctor = is_participant and viewer.role == Role.DOCTOR
    out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor and a.status == AppointmentStatus.CONFIRMED and a.start_at <= now)
    return out


# ---------------------------------------------------------------------------
# Access
# ---------------------------------------------------------------------------
def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
    a = db.get(Appointment, appointment_id)
    if a is None:
        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
    if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
        return a
    if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
        return a
    if user.role == Role.ADMIN and allow_admin:
        return a
    # Same answer as "not found" so other people's appointments can't be probed.
    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")


def list_appointments(db: Session, user: User, scope: str) -> list[Appointment]:
    q = select(Appointment)
    if user.role == Role.PATIENT:
        q = q.where(Appointment.patient_id == user.patient.id)
    elif user.role == Role.DOCTOR:
        q = q.where(Appointment.doctor_id == user.doctor.id)
    now = now_utc()
    if scope == "upcoming":
        # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
        still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
        q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
    elif scope == "past":
        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                    ).order_by(Appointment.start_at.desc())
    else:
        q = q.order_by(Appointment.start_at.desc())
    return list(db.scalars(q.limit(300)).unique())


# ---------------------------------------------------------------------------
# Booking actions
# ---------------------------------------------------------------------------
def _insert(db: Session, appt: Appointment) -> None:
    db.add(appt)
    try:
        db.flush()
    except IntegrityError as exc:
        db.rollback()
        text = str(exc.orig)
        if "ex_appointments_patient_overlap" in text:
            raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
        if "ex_appointments_doctor_overlap" in text:
            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
        raise


def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
         patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
    if user.role != Role.PATIENT or user.patient is None:
        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
    if patient_timezone:
        zone(patient_timezone)
    doctor = bookable_doctor(db, doctor_id)
    slot = find_slot(db, doctor.id, start_at)
    appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
                       patient_timezone=patient_timezone, created_by_user_id=user.id)
    _insert(db, appt)
    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
           f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
    notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
           f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
    if answers is not None:
        from app.modules.booking import questionnaire  # avoids a circular import

        questionnaire.save(db, appt.patient_id, appt.id, answers)
        if answers["red_flags"]:  # no clinical details in the notification
            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
    db.commit()
    db.refresh(appt)
    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
          request=request)
    return appt


def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
    if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
    if appt.status != AppointmentStatus.REQUESTED:
        raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
    if appt.start_at <= now_utc():
        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
    appt.status = AppointmentStatus.CONFIRMED
    appt.confirmed_at = now_utc()
    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
    db.commit()
    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
          resource_type="appointment", resource_id=appt.id, request=request)
    return appt


def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
    if appt.status not in CHANGEABLE:
        raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
    if appt.start_at <= now_utc():
        raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")


def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
    _check_changeable(user, appt, "cancelled")
    appt.status = AppointmentStatus.CANCELLED
    appt.cancelled_at = now_utc()
    appt.cancelled_by_user_id = user.id
    appt.cancel_reason = (reason or "").strip()[:500] or None
    if user.role == Role.DOCTOR:
        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
               f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
               f"/patient/appointments?focus={appt.id}")
    else:
        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
    db.commit()
    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
    return appt


def reschedule(db: Session, user: User, appt: Appointment, new_start: datetime, request: Request | None = None) -> Appointment:
    """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
    CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
    _check_changeable(user, appt, "rescheduled")
    if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
        raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                       f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                       "and book a new time.")
    slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
    appt.status = AppointmentStatus.RESCHEDULED
    db.flush()  # frees the old time range before the new one is inserted
    by_doctor = user.role == Role.DOCTOR
    new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                      status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
                      patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
    _insert(db, new)
    # the booking answers follow the visit to its new time
    db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
    db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
    if by_doctor:
        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
    else:
        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
    db.commit()
    db.refresh(new)
    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
          resource_type="appointment", resource_id=new.id,
          reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
          request=request)
    return new


# ---------------------------------------------------------------------------
# Doctor availability management
# ---------------------------------------------------------------------------
def serialize_rule(r: DoctorAvailability) -> dict:
    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}


def replace_weekly_hours(db: Session, user: User, rules: list[dict], request: Request | None = None) -> list[DoctorAvailability]:
    """Replace all weekly blocks at once (simplest for the editor UI). Existing appointments are kept."""
    doctor_id = user.doctor.id
    parsed = []
    for i, r in enumerate(rules):
        zone(r["timezone"])
        start, end = r["start_time"], r["end_time"]
        if not (0 <= r["weekday"] <= 6):
            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
        if start >= end:
            raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
        if not (5 <= r["slot_minutes"] <= 180):
            raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
        if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
        parsed.append(r)
    for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
        for b in parsed:
            if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
    for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
        db.delete(old)
    db.flush()
    new_rules = [DoctorAvailability(doctor_id=doctor_id, weekday=r["weekday"], start_time=r["start_time"],
                                    end_time=r["end_time"], slot_minutes=r["slot_minutes"], timezone=r["timezone"])
                 for r in parsed]
    db.add_all(new_rules)
    db.commit()
    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
    return new_rules


def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                 request: Request | None = None) -> DoctorTimeOff:
    if start > end:
        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
    db.add(row)
    db.commit()
    clashes = db.scalar(select(Appointment.id).where(
        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
    row.has_existing_appointments = bool(clashes)
    return row


# ---------------------------------------------------------------------------
# Completing an appointment (after it has taken place)
# ---------------------------------------------------------------------------
def record_visit(db: Session, doctor_id: str, patient_id: str, visit_date: date) -> None:
    rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
                                                            DoctorPatientRelationship.patient_id == patient_id))
    if rel is None:
        rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
        db.add(rel)
    rel.visit_count += 1
    rel.first_visit_date = min(filter(None, [rel.first_visit_date, visit_date]))
    rel.last_visit_date = max(filter(None, [rel.last_visit_date, visit_date]))


def _require_doctor(user: User, a: Appointment, verb: str) -> None:
    if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
        raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")


def _check_can_close(a: Appointment, verb: str) -> None:
    if a.status != AppointmentStatus.CONFIRMED:
        raise AppError(409, "INVALID_STATE", f"Only a confirmed appointment can be {verb} (this one is {a.status.value}).")
    if a.start_at > now_utc():
        raise AppError(409, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")


def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
    """The consultation took place: COMPLETED + previous visit recorded (audited)."""
    _require_doctor(user, a, "mark this appointment as completed")
    _check_can_close(a, "marked completed")
    a.status = AppointmentStatus.COMPLETED
    tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
    record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
    notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
           f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
    db.commit()
    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
          resource_type="appointment", resource_id=a.id, request=request)
    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
          reason=f"completed appointment {a.id}", request=request)
    return a


def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
    _require_doctor(user, a, "mark a no-show")
    _check_can_close(a, "marked as a no-show")
    a.status = AppointmentStatus.NO_SHOW
    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
           f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
           f"/patient/appointments?focus={a.id}")
    db.commit()
    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
          resource_type="appointment", resource_id=a.id, request=request)
    return a
