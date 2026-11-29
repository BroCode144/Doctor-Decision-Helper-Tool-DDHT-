"""AI endpoints. Order for every call:
authenticate -> doctor role (verified) -> patient exists -> patient consent
-> build agent with ONLY the authorized patient's context -> LLM -> sources.
"""

from collections.abc import Callable

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.modules.ai.agent import DDHTAgent
from app.modules.ai.embeddings import EmbeddingError
from app.modules.ai.llm import LLMClient, LLMUnavailableError
from app.modules.ai.vector_store import VectorStoreError
from app.core.deps import get_current_user, get_llm_factory
from app.core.errors import AppError
from app.db.session import get_db
from app.models import Role, User
from app.schemas import AskRequest, CompareRequest
from app.shared.access_control import resolve_patient_context
from app.shared.audit import Action, Result, audit

router = APIRouter(prefix="/ai/patients", tags=["ai"])


def _run(action: str, db: Session, user: User, patient_id: str, request: Request,
         llm_factory: Callable[[], LLMClient], fn, detail: str | None = None) -> dict:
    ctx = resolve_patient_context(db, user, patient_id, action.lower(), request, allowed_roles=(Role.DOCTOR,))
    agent = DDHTAgent(db, ctx, llm_factory)
    try:
        result = fn(agent)
    except LLMUnavailableError as exc:
        audit(action, Result.FAILURE, user=user, patient_id=patient_id, resource_type="ai", reason=exc.message, request=request)
        raise AppError(503, exc.code, exc.message)
    except EmbeddingError:
        audit(action, Result.FAILURE, user=user, patient_id=patient_id, resource_type="ai", reason="embedding failure", request=request)
        raise AppError(503, "EMBEDDING_UNAVAILABLE", "AI service is currently unavailable (the embedding service failed).")
    except VectorStoreError:
        audit(action, Result.FAILURE, user=user, patient_id=patient_id, resource_type="ai", reason="vector store failure", request=request)
        raise AppError(503, "VECTOR_DB_UNAVAILABLE", "The document search index (Chroma) is currently unavailable.")
    except LookupError:
        audit(action, Result.FAILURE, user=user, patient_id=patient_id, resource_type="ai", reason="report not found", request=request)
        raise AppError(404, "DOCUMENT_NOT_FOUND", "One of the selected reports was not found for this patient.")
    audit(action, Result.SUCCESS, user=user, patient_id=patient_id, resource_type="ai",
          reason="; ".join(x for x in [
              detail,
              f"sources={len(result['sources'])}",
              "insufficient_information" if result["insufficient_information"] else None,
              "safety_refusal" if result["safety_refusal"] else None,
          ] if x), request=request)
    return result


@router.post("/{patient_id}/summary")
def summary(patient_id: str, request: Request, user: User = Depends(get_current_user),
            db: Session = Depends(get_db), llm_factory=Depends(get_llm_factory)):
    return _run(Action.AI_SUMMARY, db, user, patient_id, request, llm_factory, lambda a: a.summary())


@router.post("/{patient_id}/ask")
def ask(patient_id: str, body: AskRequest, request: Request, user: User = Depends(get_current_user),
        db: Session = Depends(get_db), llm_factory=Depends(get_llm_factory)):
    q = body.question.strip()
    return _run(Action.AI_QUERY, db, user, patient_id, request, llm_factory, lambda a: {**a.ask(q), "question": q},
                detail=f"question: {q[:200]}")


@router.post("/{patient_id}/compare")
def compare(patient_id: str, body: CompareRequest, request: Request, user: User = Depends(get_current_user),
            db: Session = Depends(get_db), llm_factory=Depends(get_llm_factory)):
    if body.document_a_id == body.document_b_id:
        raise AppError(422, "SAME_REPORT", "Select two different reports to compare.")
    return _run(Action.REPORT_COMPARISON, db, user, patient_id, request, llm_factory,
                lambda a: a.compare(body.document_a_id, body.document_b_id),
                detail=f"{body.document_a_id} vs {body.document_b_id}")
