"""Centralized authorization for patient medical data.

THE CORE RULE — a doctor may access (or upload to) a patient's medical data
ONLY IF the patient has authorized that doctor (patient_doctor_consent.status == GRANTED).
A previous visit is no longer required, so a patient can share their records with a new doctor;
the previous-visit flag is still reported for information. Doctors can ask for consent with a
consent request (app/modules/records/consent.py), which the patient approves or declines.
Additionally the doctor account must exist, be active and be VERIFIED by an
admin (stricter than the core rule, never looser).

Every route, upload, timeline, AI and RAG operation obtains an
`AuthorizedPatientContext` through `resolve_patient_context()`. AI tools and
the retrieval layer *require* that context object, so unauthorized patient data
cannot reach them. Access decisions are always made from the database, never
from values supplied by the frontend.
"""

from dataclasses import dataclass, field

from fastapi import Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import (
    ConsentStatus,
    Doctor,
    DoctorPatientRelationship,
    Patient,
    PatientDoctorConsent,
    Role,
    User,
    VerificationStatus,
)
from app.shared.audit import Action, Result, audit

REASON_NO_CONSENT = "Patient has not authorized this doctor."
REASON_NOT_VERIFIED = "This doctor's account has not been verified by an administrator."
REASON_INACTIVE = "This doctor's account is inactive."


@dataclass(frozen=True)
class AccessDecision:
    granted: bool
    doctor_id: str
    patient_id: str
    previous_visit: bool
    consent: bool
    doctor_verified: bool
    reason: str | None

    @property
    def status(self) -> str:
        return "AUTHORIZED" if self.granted else "DENIED"

    def as_dict(self) -> dict:
        return {
            "status": self.status,
            "granted": self.granted,
            "doctor_id": self.doctor_id,
            "patient_id": self.patient_id,
            "previous_visit": self.previous_visit,
            "consent": self.consent,
            "doctor_verified": self.doctor_verified,
            "reason": self.reason,
        }


def check_doctor_patient_access(db: Session, doctor_id: str, patient_id: str) -> AccessDecision:
    """Pure decision function: doctor exists, patient exists, doctor role, active, verified, patient consent.
    The previous treatment relationship is reported but does not decide access. No side effects."""
    doctor = db.get(Doctor, doctor_id)
    patient = db.get(Patient, patient_id)
    if doctor is None:
        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
    if patient is None:
        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")

    is_doctor = doctor.user.role == Role.DOCTOR
    active = doctor.user.is_active
    verified = doctor.verification_status == VerificationStatus.VERIFIED

    rel = db.scalar(
        select(DoctorPatientRelationship).where(
            DoctorPatientRelationship.doctor_id == doctor_id,
            DoctorPatientRelationship.patient_id == patient_id,
        )
    )
    previous_visit = bool(rel and rel.has_previous_visit)

    consent_row = db.scalar(
        select(PatientDoctorConsent).where(
            PatientDoctorConsent.doctor_id == doctor_id,
            PatientDoctorConsent.patient_id == patient_id,
        )
    )
    consent = bool(consent_row and consent_row.status == ConsentStatus.GRANTED)

    reason: str | None = None
    if not is_doctor:
        reason = "User is not a doctor."
    elif not active:
        reason = REASON_INACTIVE
    elif not consent:
        reason = REASON_NO_CONSENT
    elif not verified:
        reason = REASON_NOT_VERIFIED

    granted = is_doctor and active and consent and verified
    return AccessDecision(
        granted=granted,
        doctor_id=doctor_id,
        patient_id=patient_id,
        previous_visit=previous_visit,
        consent=consent,
        doctor_verified=verified,
        reason=None if granted else reason,
    )


_ISSUER = object()


@dataclass(frozen=True)
class AuthorizedPatientContext:
    """Proof that the actor passed authorization for `patient_id`.

    Can only be constructed by `resolve_patient_context`. Downstream services
    (records, timeline, RAG retrieval, the DDHT AI agent) accept this object
    instead of a raw patient id.
    """

    patient_id: str
    actor: User
    purpose: str
    decision: AccessDecision | None = None
    _issuer: object = field(default=None, repr=False, compare=False)

    def __post_init__(self):
        if self._issuer is not _ISSUER:
            raise RuntimeError("AuthorizedPatientContext must be created by resolve_patient_context()")

    @property
    def is_doctor(self) -> bool:
        return self.actor.role == Role.DOCTOR

    @property
    def is_patient(self) -> bool:
        return self.actor.role == Role.PATIENT


def denied_error(decision: AccessDecision) -> AppError:
    return AppError(
        403,
        "ACCESS_DENIED",
        "ACCESS DENIED",
        reason=decision.reason,
        access=decision.as_dict(),
    )


def resolve_patient_context(
    db: Session,
    user: User,
    patient_id: str,
    purpose: str,
    request: Request | None = None,
    *,
    allowed_roles: tuple[Role, ...] = (Role.PATIENT, Role.DOCTOR),
    log_grant: bool = True,
) -> AuthorizedPatientContext:
    """Authorize `user` for `patient_id` or raise 403/404 (and audit-log it)."""
    if user.role not in allowed_roles:
        reason = (
            "Administrators cannot view patient medical records."
            if user.role == Role.ADMIN
            else "Your role is not permitted to perform this action."
        )
        audit(Action.ACCESS_DENIED, Result.DENIED, user=user, patient_id=_existing(db, patient_id),
              resource_type=purpose, reason=reason, request=request)
        raise AppError(403, "FORBIDDEN_ROLE", reason)

    if user.role == Role.PATIENT:
        own = user.patient.id if user.patient else None
        if own != patient_id:
            reason = "Patients can only access their own medical records."
            audit(Action.ACCESS_DENIED, Result.DENIED, user=user, patient_id=_existing(db, patient_id),
                  resource_type=purpose, reason=reason, request=request)
            raise AppError(403, "ACCESS_DENIED", "ACCESS DENIED", reason=reason)
        return AuthorizedPatientContext(patient_id=patient_id, actor=user, purpose=purpose, _issuer=_ISSUER)

    if user.role == Role.DOCTOR:
        if user.doctor is None:
            raise AppError(403, "FORBIDDEN_ROLE", "Doctor profile missing.")
        decision = check_doctor_patient_access(db, user.doctor.id, patient_id)
        if not decision.granted:
            audit(Action.ACCESS_DENIED, Result.DENIED, user=user, patient_id=patient_id,
                  resource_type=purpose, reason=decision.reason, request=request)
            raise denied_error(decision)
        if log_grant:
            audit(Action.ACCESS_GRANTED, Result.SUCCESS, user=user, patient_id=patient_id,
                  resource_type=purpose, request=request)
        return AuthorizedPatientContext(
            patient_id=patient_id, actor=user, purpose=purpose, decision=decision, _issuer=_ISSUER
        )

    # ADMIN (only reachable when a caller explicitly allows it, e.g. uploads)
    if db.get(Patient, patient_id) is None:
        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
    return AuthorizedPatientContext(patient_id=patient_id, actor=user, purpose=purpose, _issuer=_ISSUER)


def _existing(db: Session, patient_id: str) -> str | None:
    """Only reference patient ids that exist (FK on access_logs)."""
    return patient_id if db.get(Patient, patient_id) is not None else None
