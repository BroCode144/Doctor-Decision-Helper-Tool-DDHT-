"""Health background: allergies, past surgeries, long-term conditions, family history.

Shown at the top of the doctor's view of a patient. "No known allergies" is an explicit entry, because an empty
list must never be read as "no allergies". Items are removed by setting removed_at, never deleted.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.errors import AppError
from app.models import HealthHistoryItem, Role, User
from app.modules.appointments.service import _utc, now_utc

KINDS = ("ALLERGY", "SURGERY", "CONDITION", "FAMILY", "MEDICATION")  # MEDICATION = patient-reported regular medicine
NKA = "NO_KNOWN_ALLERGIES"


def _active(db: Session, patient_id: str) -> list[HealthHistoryItem]:
    return db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == patient_id,
                                                      HealthHistoryItem.removed_at.is_(None))
                      .order_by(HealthHistoryItem.created_at)).all()


def _serialize(i: HealthHistoryItem) -> dict:
    return {"id": i.id, "kind": i.kind, "name": i.name, "detail": i.detail, "added_by_role": i.added_by_role,
            "added_by_name": i.added_by.full_name, "created_at": _utc(i.created_at)}


def health_history(db: Session, patient_id: str) -> dict:
    items = _active(db, patient_id)
    of = lambda kind: [_serialize(i) for i in items if i.kind == kind]  # noqa: E731
    out = {"allergies": of("ALLERGY"), "surgeries": of("SURGERY"), "conditions": of("CONDITION"), "family": of("FAMILY"),
           "medications": of("MEDICATION")}
    nka = next((i for i in items if i.kind == NKA), None)
    status = "RECORDED" if out["allergies"] else "NONE_KNOWN" if nka else "NOT_RECORDED"
    out["allergy_status"] = status
    out["no_known_allergies"] = _serialize(nka) if nka and status == "NONE_KNOWN" else None
    return out


def add_item(db: Session, user: User, patient_id: str, kind: str, name: str | None, detail: str | None) -> HealthHistoryItem:
    name = (name or "").strip()
    active = _active(db, patient_id)
    if kind == NKA:
        if any(i.kind == "ALLERGY" for i in active):
            raise AppError(409, "HAS_ALLERGIES", "Allergies are recorded. Remove them first if they are wrong.")
        if any(i.kind == NKA for i in active):
            raise AppError(409, "ALREADY_RECORDED", "\"No known allergies\" is already recorded.")
        name = "No known allergies"
    elif len(name) < 2:
        raise AppError(422, "NAME_REQUIRED", "Enter a name (e.g. the medicine or food, or the operation).")
    item = HealthHistoryItem(patient_id=patient_id, kind=kind, name=name, detail=(detail or "").strip() or None,
                             added_by_user_id=user.id, added_by_role=user.role.value)
    db.add(item)
    if kind == "ALLERGY":  # a real allergy replaces an earlier "no known allergies"
        for i in active:
            if i.kind == NKA:
                i.removed_at, i.removed_by_user_id = now_utc(), user.id
    db.commit()
    db.refresh(item)
    return item


def remove_item(db: Session, user: User, patient_id: str, item_id: int) -> HealthHistoryItem:
    item = db.get(HealthHistoryItem, item_id)
    if item is None or item.patient_id != patient_id or item.removed_at is not None:
        raise AppError(404, "ITEM_NOT_FOUND", "Item not found.")
    # Patients can remove what they added; a doctor's entry stays until a doctor removes it.
    if user.role == Role.PATIENT and item.added_by_role != Role.PATIENT.value:
        raise AppError(403, "FORBIDDEN", "This was added by a doctor. Ask your doctor to change it.")
    item.removed_at, item.removed_by_user_id = now_utc(), user.id
    db.commit()
    return item
