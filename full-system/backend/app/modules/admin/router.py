"""Admin endpoints + access logs + reference data.

Admin authorization model (see ARCHITECTURE.md):
- Admins manage users, verify doctors, record doctor-patient visits, view
  statistics/audit logs and upload documents.
- Admins do NOT get a bypass to patient medical data: they cannot read
  records, timelines, document contents or use AI (403 + ACCESS_DENIED log).
- Admin uploads of patient documents need the explicit
  `can_manage_patient_documents` permission and a justification.
- Every admin mutation is audit-logged (ADMIN_OPERATION / DOCTOR_VERIFIED).
"""

from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.core.errors import AppError
from app.db.session import get_db
from app.models import (
    AccessLog,
    Doctor,
    DoctorAvailability,
    DoctorPatientRelationship,
    DoctorVerification,
    Document,
    Hospital,
    MedicalRecord,
    Patient,
    Role,
    User,
    VerificationStatus,
)
from app.schemas import UserStatusUpdate, VerifyDoctorRequest, VisitCreate
from app.modules.records import patient_data as pdata
from app.shared.audit import Action, Result, audit

router = APIRouter(tags=["admin"])
admin_only = require_roles(Role.ADMIN)


def serialize_log(log: AccessLog, names: dict[str, str]) -> dict:
    return {
        "id": log.id, "timestamp": log.timestamp.isoformat(), "user_id": log.user_id,
        "user_name": names.get(log.user_id) if log.user_id else None, "user_role": log.user_role,
        "user_email": log.user_email, "action": log.action, "result": log.result,
        "patient_id": log.patient_id, "patient_name": names.get(f"P:{log.patient_id}") if log.patient_id else None,
        "resource_type": log.resource_type, "resource_id": log.resource_id,
        "reason": log.reason, "ip_address": log.ip_address,
    }


def _name_map(db: Session, logs: list[AccessLog]) -> dict[str, str]:
    uids = {l.user_id for l in logs if l.user_id}
    pids = {l.patient_id for l in logs if l.patient_id}
    names = {u.id: u.full_name for u in db.scalars(select(User).where(User.id.in_(uids)))} if uids else {}
    if pids:
        for p in db.scalars(select(Patient).where(Patient.id.in_(pids))).unique():
            names[f"P:{p.id}"] = p.full_name
    return names


def serialize_doctor(d: Doctor) -> dict:
    return {
        "id": d.id, "user_id": d.user_id, "name": d.full_name, "email": d.user.email,
        "specialization": d.specialization, "license_number": d.license_number,
        "hospital": {"id": d.hospital.id, "name": d.hospital.name} if d.hospital else None,
        "verification_status": d.verification_status.value, "is_active": d.user.is_active,
        "registered_at": d.created_at.isoformat(),
    }


def serialize_user(u: User) -> dict:
    linked = u.patient.id if u.patient else u.doctor.id if u.doctor else u.admin.id if u.admin else None
    return {
        "id": u.id, "email": u.email, "full_name": u.full_name, "role": u.role.value, "linked_id": linked,
        "is_active": u.is_active, "created_at": u.created_at.isoformat(),
        "last_login_at": u.last_login_at.isoformat() if u.last_login_at else None,
    }


# ---------------------------------------------------------------------------
@router.get("/access-logs")
def access_logs(
    action: str | None = None, result: str | None = None, patient_id: str | None = None,
    limit: int = Query(200, ge=1, le=1000),
    user: User = Depends(get_current_user), db: Session = Depends(get_db),
):
    q = select(AccessLog)
    if user.role == Role.DOCTOR:
        q = q.where(AccessLog.user_id == user.id)
    elif user.role == Role.PATIENT:
        q = q.where(AccessLog.patient_id == user.patient.id)  # who touched MY data
    if action:
        q = q.where(AccessLog.action == action)
    if result:
        q = q.where(AccessLog.result == result)
    if patient_id:
        q = q.where(AccessLog.patient_id == patient_id)
    logs = list(db.scalars(q.order_by(AccessLog.timestamp.desc(), AccessLog.id.desc()).limit(limit)))
    names = _name_map(db, logs)
    return [serialize_log(l, names) for l in logs]


@router.get("/hospitals")
def hospitals(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return [{"id": h.id, "name": h.name, "city": h.city} for h in db.scalars(select(Hospital).order_by(Hospital.name))]


@router.get("/doctors")
def doctors_directory(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(Doctor).where(Doctor.verification_status == VerificationStatus.VERIFIED)
                      .order_by(Doctor.id)).unique().all()
    with_hours = set(db.scalars(select(DoctorAvailability.doctor_id).distinct()))
    return [{"id": d.id, "name": d.full_name, "specialization": d.specialization,
             "hospital": d.hospital.name if d.hospital else None,
             "bookable": d.id in with_hours and d.user.is_active} for d in rows]


# ---------------------------------------------------------------------------
@router.get("/admin/stats")
def stats(_: User = Depends(admin_only), db: Session = Depends(get_db)):
    count = lambda stmt: db.scalar(stmt) or 0  # noqa: E731
    since = datetime.now(timezone.utc) - timedelta(days=1)
    recent = list(db.scalars(select(AccessLog).where(AccessLog.action.in_(["ACCESS_GRANTED", "ACCESS_DENIED"]))
                             .order_by(AccessLog.timestamp.desc()).limit(10)))
    uploads = list(db.scalars(select(AccessLog).where(AccessLog.action.in_(["DOCUMENT_UPLOADED", "DOCUMENT_UPLOAD_REJECTED"]))
                              .order_by(AccessLog.timestamp.desc()).limit(10)))
    names = _name_map(db, recent + uploads)
    by_role = dict(db.execute(select(Document.uploader_role, func.count()).group_by(Document.uploader_role)).all())
    return {
        "users": count(select(func.count(User.id))),
        "active_users": count(select(func.count(User.id)).where(User.is_active.is_(True))),
        "patients": count(select(func.count(Patient.id))),
        "doctors": count(select(func.count(Doctor.id))),
        "verified_doctors": count(select(func.count(Doctor.id)).where(Doctor.verification_status == VerificationStatus.VERIFIED)),
        "pending_doctors": count(select(func.count(Doctor.id)).where(Doctor.verification_status == VerificationStatus.PENDING)),
        "records": count(select(func.count(MedicalRecord.id))),
        "documents": count(select(func.count(Document.id))),
        "uploads_by_role": {k.value: v for k, v in by_role.items()},
        "access_denied_24h": count(select(func.count(AccessLog.id)).where(
            AccessLog.action == "ACCESS_DENIED", AccessLog.timestamp >= since)),
        "access_granted_24h": count(select(func.count(AccessLog.id)).where(
            AccessLog.action == "ACCESS_GRANTED", AccessLog.timestamp >= since)),
        "recent_access": [serialize_log(l, names) for l in recent],
        "recent_uploads": [serialize_log(l, names) for l in uploads],
    }


@router.get("/admin/users")
def list_users(role: str | None = None, q: str | None = Query(None, max_length=100),
               _: User = Depends(admin_only), db: Session = Depends(get_db)):
    stmt = select(User)
    if role:
        if role not in Role.__members__:
            raise AppError(422, "INVALID_ROLE", "Invalid role.")
        stmt = stmt.where(User.role == Role(role))
    if q:
        like = f"%{q}%"
        stmt = stmt.where(User.full_name.ilike(like) | User.email.ilike(like))
    return [serialize_user(u) for u in db.scalars(stmt.order_by(User.role, User.full_name)).unique()]


@router.patch("/admin/users/{user_id}/status")
def set_user_status(user_id: str, body: UserStatusUpdate, request: Request,
                    admin: User = Depends(admin_only), db: Session = Depends(get_db)):
    target = db.get(User, user_id)
    if target is None:
        raise AppError(404, "USER_NOT_FOUND", "User not found.")
    if target.id == admin.id and not body.is_active:
        raise AppError(422, "CANNOT_DEACTIVATE_SELF", "You cannot deactivate your own account.")
    target.is_active = body.is_active
    if not body.is_active:
        target.token_version += 1  # kill existing sessions
    db.commit()
    audit(Action.ADMIN_OPERATION, Result.SUCCESS, user=admin,
          patient_id=target.patient.id if target.patient else None, resource_type="user_status",
          resource_id=target.id, reason=f"is_active={body.is_active}", request=request)
    return serialize_user(target)


@router.get("/admin/doctors")
def list_doctors(status: str | None = None, _: User = Depends(admin_only), db: Session = Depends(get_db)):
    stmt = select(Doctor)
    if status:
        if status not in VerificationStatus.__members__:
            raise AppError(422, "INVALID_STATUS", "Invalid verification status.")
        stmt = stmt.where(Doctor.verification_status == VerificationStatus(status))
    return [serialize_doctor(d) for d in db.scalars(stmt.order_by(Doctor.id)).unique()]


@router.post("/admin/doctors/{doctor_id}/verify")
def verify_doctor(doctor_id: str, request: Request, body: VerifyDoctorRequest | None = None,
                  admin: User = Depends(admin_only), db: Session = Depends(get_db)):
    body = body or VerifyDoctorRequest()
    d = db.get(Doctor, doctor_id)
    if d is None:
        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
    status = VerificationStatus(body.status)
    d.verification_status = status
    db.add(DoctorVerification(doctor_id=d.id, status=status, reviewed_by_user_id=admin.id, notes=body.notes))
    db.commit()
    audit(Action.DOCTOR_VERIFIED, Result.SUCCESS, user=admin, resource_type="doctor", resource_id=d.id,
          reason=f"status={status.value}" + (f"; {body.notes}" if body.notes else ""), request=request)
    return serialize_doctor(d)


@router.get("/admin/doctors/{doctor_id}/verification-history")
def verification_history(doctor_id: str, _: User = Depends(admin_only), db: Session = Depends(get_db)):
    rows = db.scalars(select(DoctorVerification).where(DoctorVerification.doctor_id == doctor_id)
                      .order_by(DoctorVerification.created_at.desc()))
    return [{"id": r.id, "status": r.status.value, "notes": r.notes, "reviewed_by": r.reviewed_by_user_id,
             "created_at": r.created_at.isoformat()} for r in rows]


@router.get("/admin/uploads")
def uploads(_: User = Depends(admin_only), db: Session = Depends(get_db)):
    """Upload activity (metadata only — admins never receive medical document text)."""
    docs = db.scalars(select(Document).order_by(Document.upload_date.desc()).limit(300)).unique()
    return [pdata.serialize_document(d) for d in docs]


@router.get("/admin/relationships")
def relationships(_: User = Depends(admin_only), db: Session = Depends(get_db)):
    rows = db.scalars(select(DoctorPatientRelationship).order_by(DoctorPatientRelationship.doctor_id,
                                                                  DoctorPatientRelationship.patient_id))
    return [{"doctor_id": r.doctor_id, "patient_id": r.patient_id, "visit_count": r.visit_count,
             "first_visit_date": r.first_visit_date.isoformat() if r.first_visit_date else None,
             "last_visit_date": r.last_visit_date.isoformat() if r.last_visit_date else None} for r in rows]


@router.post("/admin/relationships", status_code=201)
def record_visit(body: VisitCreate, request: Request, admin: User = Depends(admin_only), db: Session = Depends(get_db)):
    """Record that a doctor saw a patient (e.g. from hospital check-in). Creates the previous-visit fact."""
    if db.get(Doctor, body.doctor_id) is None:
        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
    if db.get(Patient, body.patient_id) is None:
        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
    rel = db.scalar(select(DoctorPatientRelationship).where(
        DoctorPatientRelationship.doctor_id == body.doctor_id, DoctorPatientRelationship.patient_id == body.patient_id))
    if rel is None:
        rel = DoctorPatientRelationship(doctor_id=body.doctor_id, patient_id=body.patient_id, visit_count=0)
        db.add(rel)
    rel.visit_count += 1
    rel.first_visit_date = min(filter(None, [rel.first_visit_date, body.visit_date]))
    rel.last_visit_date = max(filter(None, [rel.last_visit_date, body.visit_date]))
    db.commit()
    audit(Action.ADMIN_OPERATION, Result.SUCCESS, user=admin, patient_id=body.patient_id,
          resource_type="doctor_patient_visit", resource_id=body.doctor_id,
          reason=f"Visit recorded on {body.visit_date}", request=request)
    return {"doctor_id": rel.doctor_id, "patient_id": rel.patient_id, "visit_count": rel.visit_count,
            "first_visit_date": rel.first_visit_date.isoformat(), "last_visit_date": rel.last_visit_date.isoformat()}
