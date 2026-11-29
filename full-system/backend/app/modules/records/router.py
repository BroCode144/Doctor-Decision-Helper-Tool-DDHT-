from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, require_roles
from app.core.errors import AppError
from app.db.session import get_db
from app.models import (
    Doctor,
    DoctorPatientRelationship,
    MedicalRecord,
    Patient,
    PatientDoctorConsent,
    RecordType,
    Role,
    User,
    VerificationStatus,
)
from app.schemas import ConsentRequestCreate, ProfileUpdate, RecordCreate, RecordStatusUpdate
from app.modules.records import consent as consent_svc
from app.modules.records import patient_data as pdata
from app.shared.access_control import check_doctor_patient_access, resolve_patient_context
from app.shared.audit import Action, Result, audit

router = APIRouter(prefix="/patients", tags=["patients"])


def _ctx(db, user, patient_id, purpose, request, **kw):
    return resolve_patient_context(db, user, patient_id, purpose, request, **kw)


# ---------------------------------------------------------------------------
# Listing / search (identity only — never medical data)
# ---------------------------------------------------------------------------
@router.get("")
def list_patients(
    q: str | None = Query(None, max_length=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if user.role == Role.PATIENT:
        return [pdata.serialize_patient(user.patient, full=False)]

    base = select(Patient).join(User, Patient.user_id == User.id)
    if user.role == Role.ADMIN:
        if q:
            base = base.where(pdata.search_filter(q))
        rows = db.scalars(base.order_by(Patient.id).limit(200)).unique()
        return [{**pdata.serialize_patient(p, full=False), "email": p.user.email, "is_active": p.user.is_active}
                for p in rows]

    # DOCTOR: search by name/id, or default to patients linked to this doctor.
    doctor = user.doctor
    if q and len(q.strip()) >= 2:
        base = base.where(pdata.search_filter(q), User.is_active.is_(True))
    else:
        linked = select(DoctorPatientRelationship.patient_id).where(DoctorPatientRelationship.doctor_id == doctor.id)
        consented = select(PatientDoctorConsent.patient_id).where(PatientDoctorConsent.doctor_id == doctor.id)
        base = base.where(or_(Patient.id.in_(linked), Patient.id.in_(consented)))
    rows = db.scalars(base.order_by(Patient.id).limit(25)).unique()
    out = []
    for p in rows:
        decision = check_doctor_patient_access(db, doctor.id, p.id)
        out.append({**pdata.serialize_patient(p, full=False), "access": decision.as_dict(),
                    "consent_request": consent_svc.request_state(db, doctor.id, p.id, decision.granted)})
    return out


@router.get("/{patient_id}/access")
def access_check(patient_id: str, request: Request,
                 user: User = Depends(require_roles(Role.DOCTOR)), db: Session = Depends(get_db)):
    """Doctor-facing access decision (logged). Returns only identity + decision."""
    patient = db.get(Patient, patient_id)
    if patient is None:
        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
    decision = check_doctor_patient_access(db, user.doctor.id, patient_id)
    audit(Action.ACCESS_GRANTED if decision.granted else Action.ACCESS_DENIED,
          Result.SUCCESS if decision.granted else Result.DENIED,
          user=user, patient_id=patient_id, resource_type="patient_access_check",
          reason=decision.reason, request=request)
    return {"patient": pdata.serialize_patient(patient, full=False), "access": decision.as_dict(),
            "consent_request": consent_svc.request_state(db, user.doctor.id, patient_id, decision.granted)}


@router.post("/{patient_id}/consent-requests", status_code=201)
def request_consent(patient_id: str, body: ConsentRequestCreate, request: Request,
                    user: User = Depends(require_roles(Role.DOCTOR)), db: Session = Depends(get_db)):
    """A doctor without access asks the patient for it. Only identity is involved: no medical data."""
    if db.get(Patient, patient_id) is None:
        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
    decision = check_doctor_patient_access(db, user.doctor.id, patient_id)
    if decision.granted:
        raise AppError(409, "ALREADY_HAS_ACCESS", "You already have access to this patient's records.")
    req = consent_svc.create_request(db, user.doctor, patient_id, body.reason)
    audit(Action.CONSENT_REQUESTED, Result.SUCCESS, user=user, patient_id=patient_id,
          resource_type="consent_request", resource_id=str(req.id), request=request)
    return {"message": "Request sent. The patient will be notified.",
            "consent_request": consent_svc.request_state(db, user.doctor.id, patient_id, False)}


# ---------------------------------------------------------------------------
# Profile
# ---------------------------------------------------------------------------
@router.get("/{patient_id}")
def get_patient(patient_id: str, request: Request,
                user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if user.role == Role.ADMIN:
        p = db.get(Patient, patient_id)
        if p is None:
            raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
        return {**pdata.serialize_patient(p, full=False), "email": p.user.email, "is_active": p.user.is_active}
    ctx = _ctx(db, user, patient_id, "patient_profile", request)
    out = pdata.serialize_patient(pdata.get_patient(db, ctx))
    if ctx.decision:
        out["access"] = ctx.decision.as_dict()
    return out


@router.patch("/{patient_id}/profile")
def update_profile(patient_id: str, body: ProfileUpdate, request: Request,
                   user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "profile_update", request)
    p = pdata.get_patient(db, ctx)
    for k, v in body.model_dump(exclude_unset=True).items():
        setattr(p, k, v)
    db.commit()
    return pdata.serialize_patient(p)


# ---------------------------------------------------------------------------
# Medical data
# ---------------------------------------------------------------------------
@router.get("/{patient_id}/records")
def get_records(patient_id: str, request: Request, record_type: str | None = None,
                user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if record_type and record_type not in RecordType.__members__:
        raise AppError(422, "INVALID_RECORD_TYPE", "Invalid record type.")
    ctx = _ctx(db, user, patient_id, "records", request)
    return [pdata.serialize_record(r) for r in pdata.list_records(db, ctx, record_type)]


@router.post("/{patient_id}/records", status_code=201)
def create_record(patient_id: str, body: RecordCreate, request: Request,
                  user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "record_create", request)
    rec = MedicalRecord(
        patient_id=ctx.patient_id,
        doctor_id=user.doctor.id if user.role == Role.DOCTOR else None,
        hospital_id=user.doctor.hospital_id if user.role == Role.DOCTOR else None,
        record_type=body.record_type, title=body.title, record_date=body.record_date,
        description=body.description, status="ACTIVE", created_by_user_id=user.id,
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)
    audit(Action.RECORD_CREATED, Result.SUCCESS, user=user, patient_id=ctx.patient_id,
          resource_type="medical_record", resource_id=rec.id, request=request)
    return pdata.serialize_record(rec)


@router.get("/{patient_id}/records/{record_id}")
def get_record(patient_id: str, record_id: str, request: Request,
               user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "record_view", request, log_grant=False)
    rec = next((r for r in pdata.list_records(db, ctx) if r.id == record_id), None)
    if rec is None:
        raise AppError(404, "RECORD_NOT_FOUND", "Medical record not found.")
    audit(Action.RECORD_VIEWED, Result.SUCCESS, user=user, patient_id=patient_id,
          resource_type="medical_record", resource_id=record_id, request=request)
    return pdata.serialize_record(rec)


@router.patch("/{patient_id}/records/{record_id}/status")
def update_record_status(patient_id: str, record_id: str, body: RecordStatusUpdate, request: Request,
                         user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """Records are never deleted. Patients may restrict/archive/re-activate; doctors may archive/re-activate."""
    ctx = _ctx(db, user, patient_id, "record_status", request)
    rec = db.get(MedicalRecord, record_id)
    if rec is None or rec.patient_id != ctx.patient_id:
        raise AppError(404, "RECORD_NOT_FOUND", "Medical record not found.")
    if ctx.is_doctor and (body.status not in ("ACTIVE", "ARCHIVED") or rec.status == "RESTRICTED"):
        raise AppError(403, "FORBIDDEN", "Doctors may only archive or re-activate unrestricted records.")
    old = rec.status
    rec.status = body.status
    db.commit()
    audit(Action.RECORD_STATUS_CHANGED, Result.SUCCESS, user=user, patient_id=patient_id,
          resource_type="medical_record", resource_id=record_id,
          reason=f"{old} -> {body.status}" + (f": {body.reason}" if body.reason else ""), request=request)
    db.refresh(rec)
    return pdata.serialize_record(rec)


@router.get("/{patient_id}/timeline")
def timeline(patient_id: str, request: Request,
             user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "timeline", request)
    return pdata.build_timeline(db, ctx)


@router.get("/{patient_id}/diagnoses")
def diagnoses(patient_id: str, request: Request,
              user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "diagnoses", request)
    return [pdata.serialize_diagnosis(x) for x in pdata.list_diagnoses(db, ctx)]


@router.get("/{patient_id}/prescriptions")
def prescriptions(patient_id: str, request: Request,
                  user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "prescriptions", request)
    return [pdata.serialize_prescription(x) for x in pdata.list_prescriptions(db, ctx)]


@router.get("/{patient_id}/consultations")
def consultations(patient_id: str, request: Request,
                  user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "consultations", request)
    return [pdata.serialize_consultation(x) for x in pdata.list_consultations(db, ctx)]


@router.get("/{patient_id}/documents")
def documents(patient_id: str, request: Request,
              user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "documents", request)
    return [pdata.serialize_document(d) for d in pdata.list_documents(db, ctx)]


# ---------------------------------------------------------------------------
# Consent (patient only)
# ---------------------------------------------------------------------------
def _consent_view(db: Session, patient_id: str) -> list[dict]:
    doctors = db.scalars(select(Doctor).order_by(Doctor.id)).unique().all()
    rels = {r.doctor_id: r for r in db.scalars(
        select(DoctorPatientRelationship).where(DoctorPatientRelationship.patient_id == patient_id))}
    consents = {c.doctor_id: c for c in db.scalars(
        select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
    out = []
    for d in doctors:
        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
            continue
        rel, c = rels.get(d.id), consents.get(d.id)
        decision = check_doctor_patient_access(db, d.id, patient_id)
        out.append({
            "doctor": {
                "id": d.id, "name": d.full_name, "specialization": d.specialization,
                "hospital": d.hospital.name if d.hospital else None,
                "verification_status": d.verification_status.value,
            },
            "previous_visit": bool(rel and rel.has_previous_visit),
            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
            "consent_status": c.status.value if c else "NOT_GRANTED",
            "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
            "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
            "has_access": decision.granted,
            "access_reason": decision.reason,
        })
    return out


@router.get("/{patient_id}/consent")
def get_consent(patient_id: str, request: Request,
                user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "consent_view", request)
    return _consent_view(db, ctx.patient_id)


@router.post("/{patient_id}/consent/{doctor_id}")
def grant_consent(patient_id: str, doctor_id: str, request: Request,
                  user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "consent_grant", request)
    consent_svc.set_consent(db, ctx.patient_id, doctor_id, grant=True)
    audit(Action.CONSENT_GRANTED, Result.SUCCESS, user=user, patient_id=ctx.patient_id,
          resource_type="doctor", resource_id=doctor_id, request=request)
    decision = check_doctor_patient_access(db, doctor_id, ctx.patient_id)
    return {"message": "Access granted to doctor.", "access": decision.as_dict()}


@router.delete("/{patient_id}/consent/{doctor_id}")
def revoke_consent(patient_id: str, doctor_id: str, request: Request,
                   user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "consent_revoke", request)
    consent_svc.set_consent(db, ctx.patient_id, doctor_id, grant=False)
    audit(Action.CONSENT_REVOKED, Result.SUCCESS, user=user, patient_id=ctx.patient_id,
          resource_type="doctor", resource_id=doctor_id, request=request)
    decision = check_doctor_patient_access(db, doctor_id, ctx.patient_id)
    return {"message": "Access revoked from doctor.", "access": decision.as_dict()}


@router.get("/{patient_id}/consent-requests")
def list_consent_requests(patient_id: str, request: Request,
                          user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    ctx = _ctx(db, user, patient_id, "consent_requests", request)
    return consent_svc.pending_for_patient(db, ctx.patient_id)


@router.post("/{patient_id}/consent-requests/{request_id}/{answer}")
def answer_consent_request(patient_id: str, request_id: int, answer: str, request: Request,
                           user: User = Depends(require_roles(Role.PATIENT)), db: Session = Depends(get_db)):
    if answer not in ("approve", "decline"):
        raise AppError(404, "NOT_FOUND", "Not found.")
    ctx = _ctx(db, user, patient_id, "consent_request_answer", request)
    req = consent_svc.respond(db, ctx.patient_id, request_id, approve=answer == "approve")
    audit(Action.CONSENT_GRANTED if answer == "approve" else Action.CONSENT_REQUEST_DECLINED, Result.SUCCESS,
          user=user, patient_id=ctx.patient_id, resource_type="consent_request", resource_id=str(req.id),
          reason=f"Request from {req.doctor_id}", request=request)
    decision = check_doctor_patient_access(db, req.doctor_id, ctx.patient_id)
    return {"message": "Access granted to doctor." if answer == "approve" else "Request declined.",
            "access": decision.as_dict()}
