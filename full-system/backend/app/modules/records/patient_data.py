"""Patient medical-data queries.

Every function takes an AuthorizedPatientContext — obtained only after the
centralized authorization check — and filters by ctx.patient_id. Records the
patient has RESTRICTED are hidden from doctors (and therefore from the AI).
"""

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.models import (
    Consultation,
    Diagnosis,
    Document,
    DocumentCategory,
    MedicalRecord,
    Patient,
    Prescription,
    RecordType,
)
from app.shared.access_control import AuthorizedPatientContext

VISIBLE_TO_DOCTOR = ("ACTIVE", "ARCHIVED")
RECORD_TYPE_LABEL = {
    "DIAGNOSIS": "Diagnosis",
    "PRESCRIPTION": "Prescription",
    "CONSULTATION": "Consultation",
    "LAB_REPORT": "Lab Report",
    "IMAGING": "Imaging",
    "DISCHARGE_SUMMARY": "Discharge Summary",
    "MEDICAL_HISTORY": "Medical History",
    "OTHER": "Other",
}


def _require_ctx(ctx: AuthorizedPatientContext) -> None:
    if not isinstance(ctx, AuthorizedPatientContext):
        raise PermissionError("An authorized patient context is required.")


def _hidden_record_ids(db: Session, ctx: AuthorizedPatientContext) -> set[str]:
    if ctx.is_patient:
        return set()
    rows = db.scalars(
        select(MedicalRecord.id).where(
            MedicalRecord.patient_id == ctx.patient_id, MedicalRecord.status.not_in(VISIBLE_TO_DOCTOR)
        )
    )
    return set(rows)


def _visible(obj_record_id: str | None, hidden: set[str]) -> bool:
    return obj_record_id is None or obj_record_id not in hidden


# ---------------------------------------------------------------------------
# Serializers
# ---------------------------------------------------------------------------
def doctor_brief(d) -> dict | None:
    if d is None:
        return None
    return {"id": d.id, "name": d.full_name, "specialization": d.specialization}


def serialize_patient(p: Patient, *, full: bool = True) -> dict:
    base = {"id": p.id, "name": p.full_name, "gender": p.gender}
    if not full:
        return base
    return {
        **base,
        "email": p.user.email,
        "date_of_birth": p.date_of_birth.isoformat() if p.date_of_birth else None,
        "phone": p.phone,
        "blood_group": p.blood_group,
        "address": p.address,
        "emergency_contact": p.emergency_contact,
        "is_active": p.user.is_active,
        "registered_at": p.created_at.isoformat(),
    }


def serialize_record(r: MedicalRecord) -> dict:
    return {
        "id": r.id,
        "patient_id": r.patient_id,
        "record_type": r.record_type.value,
        "record_type_label": RECORD_TYPE_LABEL[r.record_type.value],
        "title": r.title,
        "record_date": r.record_date.isoformat(),
        "description": r.description,
        "status": r.status,
        "doctor": doctor_brief(r.doctor),
        "hospital": {"id": r.hospital.id, "name": r.hospital.name} if r.hospital else None,
        "document_ids": [d.id for d in r.documents],
        # The upload behind this record (if any): lets the UI offer "Delete upload".
        "upload": ({"document_id": r.documents[0].id, "uploaded_by_user_id": r.documents[0].uploaded_by,
                    "deletable_until": _deletable_until(r.documents[0])} if r.documents else None),
        "created_at": r.created_at.isoformat(),
        "updated_at": r.updated_at.isoformat(),
    }


def _deletable_until(d: Document) -> str:
    from datetime import timedelta

    from app.core.config import get_settings

    return (d.upload_date + timedelta(days=get_settings().upload_undo_days)).isoformat()


def serialize_document(d: Document, *, include_text: bool = False) -> dict:
    out = {
        "deletable_until": _deletable_until(d),
        "id": d.id,
        "patient_id": d.patient_id,
        "record_id": d.record_id,
        "category": d.category.value,
        "title": d.title,
        "filename": d.original_filename,
        "mime_type": d.mime_type,
        "size_bytes": d.size_bytes,
        "document_type": d.document_type.value,
        "document_type_label": RECORD_TYPE_LABEL[d.document_type.value],
        "document_date": d.document_date.isoformat() if d.document_date else None,
        "description": d.description,
        "uploaded_by": {"id": d.uploader.id, "name": d.uploader.full_name, "role": d.uploader_role.value},
        "uploader_role": d.uploader_role.value,
        "upload_date": d.upload_date.isoformat(),
        "processing_status": d.processing_status,
        "extraction_status": d.extraction_status,
        "index_status": d.index_status,
        "processing_message": d.processing_message,
        "content_check": d.content_check,
        "content_check_note": d.content_check_note,
        "page_count": d.page_count,
        "chunk_count": d.chunk_count,
        "created_at": d.created_at.isoformat(),
    }
    if include_text:
        out["extracted_text"] = d.extracted_text
    return out


def serialize_diagnosis(x: Diagnosis) -> dict:
    return {
        "id": x.id, "record_id": x.record_id, "date": x.diagnosis_date.isoformat(),
        "condition": x.condition, "notes": x.notes, "status": x.status, "doctor": doctor_brief(x.doctor),
    }


def serialize_prescription(x: Prescription) -> dict:
    return {
        "id": x.id, "record_id": x.record_id, "date": x.prescribed_date.isoformat(),
        "medication": x.medication, "dosage": x.dosage, "instructions": x.instructions,
        "status": x.status, "doctor": doctor_brief(x.doctor),
    }


def serialize_consultation(x: Consultation) -> dict:
    return {
        "id": x.id, "record_id": x.record_id, "date": x.consultation_date.isoformat(),
        "reason": x.reason, "notes": x.notes, "follow_up": x.follow_up,
        "doctor": doctor_brief(x.doctor),
        "hospital": {"id": x.hospital.id, "name": x.hospital.name} if x.hospital else None,
    }


# ---------------------------------------------------------------------------
# Queries
# ---------------------------------------------------------------------------
def get_patient(db: Session, ctx: AuthorizedPatientContext) -> Patient:
    _require_ctx(ctx)
    return db.get(Patient, ctx.patient_id)


def list_records(db: Session, ctx: AuthorizedPatientContext, record_type: str | None = None) -> list[MedicalRecord]:
    _require_ctx(ctx)
    q = select(MedicalRecord).where(MedicalRecord.patient_id == ctx.patient_id)
    if ctx.is_doctor:
        q = q.where(MedicalRecord.status.in_(VISIBLE_TO_DOCTOR))
    if record_type:
        q = q.where(MedicalRecord.record_type == RecordType(record_type))
    return list(db.scalars(q.order_by(MedicalRecord.record_date.desc(), MedicalRecord.created_at.desc())).unique())


def list_diagnoses(db: Session, ctx: AuthorizedPatientContext) -> list[Diagnosis]:
    _require_ctx(ctx)
    hidden = _hidden_record_ids(db, ctx)
    rows = db.scalars(select(Diagnosis).where(Diagnosis.patient_id == ctx.patient_id)
                      .order_by(Diagnosis.diagnosis_date.desc())).unique()
    return [r for r in rows if _visible(r.record_id, hidden)]


def list_prescriptions(db: Session, ctx: AuthorizedPatientContext) -> list[Prescription]:
    _require_ctx(ctx)
    hidden = _hidden_record_ids(db, ctx)
    rows = db.scalars(select(Prescription).where(Prescription.patient_id == ctx.patient_id)
                      .order_by(Prescription.prescribed_date.desc())).unique()
    return [r for r in rows if _visible(r.record_id, hidden)]


def list_consultations(db: Session, ctx: AuthorizedPatientContext) -> list[Consultation]:
    _require_ctx(ctx)
    hidden = _hidden_record_ids(db, ctx)
    rows = db.scalars(select(Consultation).where(Consultation.patient_id == ctx.patient_id)
                      .order_by(Consultation.consultation_date.desc())).unique()
    return [r for r in rows if _visible(r.record_id, hidden)]


def list_documents(db: Session, ctx: AuthorizedPatientContext) -> list[Document]:
    _require_ctx(ctx)
    hidden = _hidden_record_ids(db, ctx)
    rows = db.scalars(
        select(Document).where(Document.patient_id == ctx.patient_id, Document.category == DocumentCategory.MEDICAL)
        .order_by(Document.document_date.desc().nulls_last(), Document.upload_date.desc())
    ).unique()
    return [d for d in rows if _visible(d.record_id, hidden)]


def get_visible_document(db: Session, ctx: AuthorizedPatientContext, document_id: str) -> Document | None:
    """Document only if it belongs to ctx.patient_id and is visible to the actor."""
    _require_ctx(ctx)
    d = db.get(Document, document_id)
    if d is None or d.patient_id != ctx.patient_id or d.category != DocumentCategory.MEDICAL:
        return None
    if not _visible(d.record_id, _hidden_record_ids(db, ctx)):
        return None
    return d


def build_timeline(db: Session, ctx: AuthorizedPatientContext) -> list[dict]:
    """Chronological (newest first) timeline. Independent of AI."""
    _require_ctx(ctx)
    events: list[dict] = []
    structured_record_ids: set[str] = set()

    for c in list_consultations(db, ctx):
        structured_record_ids.add(c.record_id or "")
        events.append({
            "id": c.id, "date": c.consultation_date.isoformat(), "kind": "CONSULTATION",
            "title": f"Consultation — {c.reason}", "description": c.notes,
            "doctor": c.doctor.full_name if c.doctor else None,
            "hospital": c.hospital.name if c.hospital else None,
            "record_id": c.record_id, "document_id": None,
        })
    for d in list_diagnoses(db, ctx):
        structured_record_ids.add(d.record_id or "")
        events.append({
            "id": d.id, "date": d.diagnosis_date.isoformat(), "kind": "DIAGNOSIS",
            "title": f"Diagnosis — {d.condition}", "description": f"{d.notes or ''} (Status: {d.status})".strip(),
            "doctor": d.doctor.full_name if d.doctor else None, "hospital": None,
            "record_id": d.record_id, "document_id": None,
        })
    for p in list_prescriptions(db, ctx):
        structured_record_ids.add(p.record_id or "")
        events.append({
            "id": p.id, "date": p.prescribed_date.isoformat(), "kind": "PRESCRIPTION",
            "title": f"Prescription — {p.medication}",
            "description": "; ".join(x for x in [p.dosage, p.instructions, f"Status: {p.status}"] if x),
            "doctor": p.doctor.full_name if p.doctor else None, "hospital": None,
            "record_id": p.record_id, "document_id": None,
        })
    record_event_ids: set[str] = set()
    for r in list_records(db, ctx):
        if r.id in structured_record_ids:
            continue  # already represented by its consultation/diagnosis/prescription
        record_event_ids.add(r.id)
        doc = r.documents[0] if r.documents else None
        uploaded = (f" Document uploaded by {doc.uploader.full_name} ({doc.uploader_role.value.title()})."
                    if doc else "")
        events.append({
            "id": r.id, "date": r.record_date.isoformat(), "kind": r.record_type.value,
            "title": f"{RECORD_TYPE_LABEL[r.record_type.value]} — {r.title}",
            "description": ((r.description or "") + uploaded).strip() or None,
            "doctor": r.doctor.full_name if r.doctor else None,
            "hospital": r.hospital.name if r.hospital else None,
            "record_id": r.id, "document_id": doc.id if doc else None,
        })
    for doc in list_documents(db, ctx):
        if doc.record_id in record_event_ids:
            continue  # shown on its record's event above
        events.append({
            "id": doc.id, "date": (doc.document_date or doc.upload_date.date()).isoformat(),
            "kind": "DOCUMENT_UPLOAD", "title": f"Document — {doc.title}",
            "description": f"{RECORD_TYPE_LABEL[doc.document_type.value]} uploaded by "
                           f"{doc.uploader.full_name} ({doc.uploader_role.value.title()})",
            "doctor": None, "hospital": None, "record_id": doc.record_id, "document_id": doc.id,
        })
    events.sort(key=lambda e: (e["date"], e["id"]), reverse=True)
    return events


def search_filter(q: str):
    like = f"%{q.strip()}%"
    from app.models import User

    return or_(Patient.id.ilike(like), User.full_name.ilike(like))
