"""Decision Support API (doctors only). Every call goes through the same access check as the AI endpoints:
authenticate -> doctor role (verified) -> patient exists -> patient consent -> data. Patients and admins cannot use it.

Optional module: set DECISION_SUPPORT_ENABLED=false to switch it off, or delete this package (see README).
"""

from typing import Literal

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.core.deps import get_current_user, get_llm_factory
from app.db.session import get_db
from app.modules.decision_support import conditions as conditions_mod
from app.modules.decision_support import explain as explain_mod
from app.modules.decision_support import labs
from app.modules.decision_support import service
from app.models import Role, User
from app.modules.booking import intake_engine
from app.shared.access_control import resolve_patient_context
from app.shared.audit import Result, audit

def _read_labs(text, doc):
    """Lab values for the intake chat's "last known labs" (registered below, so intake doesn't depend on this module)."""
    return [(v.key, v.value, v.unit, v.date) for v in
            labs.parse_report(text, document_id=doc.id, document_title=doc.title, fallback_date=doc.document_date) if v.key]


intake_engine.LAB_READER = _read_labs

router = APIRouter(prefix="/decision-support", tags=["decision-support"])


class _Act:  # audit action names owned by this module, so removing it leaves nothing behind in shared code
    VIEWED = "DECISION_SUPPORT_VIEWED"
    EXPLAINED = "DECISION_SUPPORT_EXPLAINED"
    CONDITIONS = "CONDITIONS_SUGGESTED"

MODULES = [
    {"id": "findings", "label": "Key findings and trends from reports"},
    {"id": "ascvd_10y", "label": "10-year heart attack / stroke risk (Pooled Cohort Equations)"},
    {"id": "cad_cleveland", "label": "Coronary artery disease probability (logistic regression, UCI Cleveland data)"},
    {"id": "egfr", "label": "Kidney function (CKD-EPI 2021)"},
    {"id": "fib4", "label": "Liver fibrosis index (FIB-4)"},
    {"id": "anaemia", "label": "Anaemia check (WHO thresholds)"},
    {"id": "glycaemia", "label": "Blood sugar status (ADA criteria)"},
    {"id": "medication_safety", "label": "Medication safety (curated interactions, duplicates)"},
]


class AnalysisInputs(BaseModel):
    """Everything the doctor can add or override. Anything left out is read from the record, or reported as missing."""

    group: Literal["white", "aa"] | None = None
    sex: Literal["male", "female"] | None = None
    smoker: bool | None = None
    diabetes: bool | None = None
    bp_treated: bool | None = None
    pregnant: bool | None = None
    systolic_bp: float | None = Field(None, ge=60, le=260)
    creatinine_mg_dl: float | None = Field(None, ge=0.2, le=20)
    proposed_medications: list[str] = Field(default_factory=list, max_length=10)
    # cardiac model (SKM-1)
    chest_pain_type: Literal[1, 2, 3, 4] | None = None
    resting_ecg: Literal[0, 1, 2] | None = None
    fasting_sugar_over_120: bool | None = None
    max_heart_rate: float | None = Field(None, ge=60, le=220)
    exercise_angina: bool | None = None
    st_depression: float | None = Field(None, ge=0, le=7)
    st_slope: Literal[1, 2, 3] | None = None
    fluoroscopy_vessels: Literal[0, 1, 2, 3] | None = None
    thallium: Literal[3, 6, 7] | None = None


def _doctor_ctx(db: Session, user: User, patient_id: str, purpose: str, request: Request):
    return resolve_patient_context(db, user, patient_id, purpose, request, allowed_roles=(Role.DOCTOR,))


def _inputs(body: AnalysisInputs) -> dict:
    d = body.model_dump()
    d["proposed_medications"] = [m.strip()[:80] for m in d["proposed_medications"] if m.strip()]
    return d


@router.get("/status")
def status(user: User = Depends(get_current_user)):
    return {"enabled": True, "modules": MODULES}


@router.post("/patients/{patient_id}/analyze")
def analyze(patient_id: str, body: AnalysisInputs, request: Request, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ctx = _doctor_ctx(db, user, patient_id, "decision_support", request)
    result = service.analyze(db, ctx, _inputs(body))
    ok = sum(s["status"] == "ok" for s in result["scores"])
    audit(_Act.VIEWED, Result.SUCCESS, user=user, patient_id=patient_id, resource_type="decision_support",
          reason=f"scores={ok}/{len(result['scores'])}; findings={len(result['findings'])}; proposed_meds={len(body.proposed_medications)}",
          request=request)
    return result


@router.post("/patients/{patient_id}/explain")
def explain(patient_id: str, body: AnalysisInputs, request: Request, user: User = Depends(get_current_user),
            db: Session = Depends(get_db), llm_factory=Depends(get_llm_factory)):
    ctx = _doctor_ctx(db, user, patient_id, "decision_support_explain", request)
    result = explain_mod.explain(service.analyze(db, ctx, _inputs(body)), llm_factory)
    audit(_Act.EXPLAINED, Result.SUCCESS, user=user, patient_id=patient_id, resource_type="decision_support",
          reason=f"mode={result['mode']}; facts={len(result['facts'])}", request=request)
    return result


@router.post("/patients/{patient_id}/conditions")
def conditions(patient_id: str, body: AnalysisInputs, request: Request, user: User = Depends(get_current_user),
               db: Session = Depends(get_db), llm_factory=Depends(get_llm_factory)):
    """'Other conditions to consider': checked AI suggestions (no percentages) next to the measured results."""
    ctx = _doctor_ctx(db, user, patient_id, "decision_support_conditions", request)
    analysis = service.analyze(db, ctx, _inputs(body))
    result = conditions_mod.suggest(db, ctx, user, analysis, llm_factory)
    audit(_Act.CONDITIONS, Result.SUCCESS, user=user, patient_id=patient_id, resource_type="decision_support",
          reason=f"status={result['status']}; items={len(result['conditions'])}; facts={len(result['facts'])}",
          request=request)
    return {"analysis": analysis, **result}
