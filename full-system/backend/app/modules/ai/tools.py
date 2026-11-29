"""Tools used by the single DDHT AI agent.

Every tool is bound to an AuthorizedPatientContext at construction time and
can therefore only ever read the authorized patient's data. RAG hits coming
back from Chroma are re-verified against PostgreSQL before use.
"""

import re
from dataclasses import dataclass, field

from sqlalchemy.orm import Session

from app.modules.ai import vector_store
from app.modules.ai.embeddings import EmbeddingError
from app.core.config import get_settings
from app.modules.records import patient_data as pdata
from app.shared.access_control import AuthorizedPatientContext


@dataclass
class Source:
    ref: str  # "S1", "S2" ... citation label used in the prompt
    kind: str  # CONSULTATION / DIAGNOSIS / PRESCRIPTION / RECORD / DOCUMENT
    source_id: str
    record_id: str | None
    document_id: str | None
    date: str
    record_type: str
    title: str
    excerpt: str | None = None

    def as_dict(self) -> dict:
        return {
            "ref": self.ref, "kind": self.kind, "source_id": self.source_id,
            "record_id": self.record_id, "document_id": self.document_id,
            "date": self.date, "record_type": self.record_type,
            "record_type_label": pdata.RECORD_TYPE_LABEL.get(self.record_type, self.record_type.title()),
            "title": self.title, "excerpt": self.excerpt,
        }


@dataclass
class ContextBlock:
    source: Source
    text: str


@dataclass
class Toolbox:
    db: Session
    ctx: AuthorizedPatientContext
    used: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    _counter: int = 0

    def __post_init__(self):
        if not isinstance(self.ctx, AuthorizedPatientContext):
            raise PermissionError("DDHT AI tools require an authorized patient context.")

    def _next_ref(self) -> str:
        self._counter += 1
        return f"S{self._counter}"

    # --- Tool: Record Retrieval ------------------------------------------
    def record_retrieval(self) -> list[ContextBlock]:
        self.used.append("record_retrieval")
        blocks: list[ContextBlock] = []
        for c in pdata.list_consultations(self.db, self.ctx):
            src = Source(self._next_ref(), "CONSULTATION", c.id, c.record_id, None,
                         c.consultation_date.isoformat(), "CONSULTATION", c.reason)
            blocks.append(ContextBlock(src, (
                f"Consultation on {c.consultation_date} with {c.doctor.full_name if c.doctor else 'unknown doctor'}"
                f"{' at ' + c.hospital.name if c.hospital else ''}. Reason: {c.reason}. Notes: {c.notes or 'none'}. "
                f"Follow-up: {c.follow_up or 'none'}.")))
        for d in pdata.list_diagnoses(self.db, self.ctx):
            src = Source(self._next_ref(), "DIAGNOSIS", d.id, d.record_id, None,
                         d.diagnosis_date.isoformat(), "DIAGNOSIS", d.condition)
            blocks.append(ContextBlock(src, (
                f"Documented diagnosis on {d.diagnosis_date} by {d.doctor.full_name if d.doctor else 'unknown doctor'}: "
                f"{d.condition}. Status: {d.status}. Notes: {d.notes or 'none'}.")))
        for p in pdata.list_prescriptions(self.db, self.ctx):
            src = Source(self._next_ref(), "PRESCRIPTION", p.id, p.record_id, None,
                         p.prescribed_date.isoformat(), "PRESCRIPTION", p.medication)
            blocks.append(ContextBlock(src, (
                f"Prescription recorded on {p.prescribed_date} by {p.doctor.full_name if p.doctor else 'unknown doctor'}: "
                f"{p.medication}. Dosage: {p.dosage or 'n/a'}. Instructions: {p.instructions or 'n/a'}. Status: {p.status}.")))
        for r in pdata.list_records(self.db, self.ctx):
            if r.record_type.value in ("CONSULTATION", "DIAGNOSIS", "PRESCRIPTION") and not r.documents:
                continue
            src = Source(self._next_ref(), "RECORD", r.id, r.id, r.documents[0].id if r.documents else None,
                         r.record_date.isoformat(), r.record_type.value, r.title)
            blocks.append(ContextBlock(src, (
                f"Medical record {r.id} ({pdata.RECORD_TYPE_LABEL[r.record_type.value]}) dated {r.record_date}: "
                f"{r.title}. {r.description or ''} Status: {r.status}.")))
        return blocks

    # --- Tool: Timeline Retrieval ----------------------------------------
    def timeline_retrieval(self) -> list[dict]:
        self.used.append("timeline_retrieval")
        return pdata.build_timeline(self.db, self.ctx)

    # --- Tool: Document Retrieval (RAG) ----------------------------------
    def document_retrieval(self, query: str, k: int | None = None, max_distance: float | None = None) -> list[ContextBlock]:
        self.used.append("document_retrieval")
        settings = get_settings()
        max_distance = settings.rag_max_distance if max_distance is None else max_distance
        try:
            hits = vector_store.query(self.ctx, query, k or settings.rag_top_k)
        except (EmbeddingError, vector_store.VectorStoreError):
            # Degrade gracefully: answer from structured records only, and say so.
            msg = ("Document search is temporarily unavailable, so this answer uses the structured records "
                   "(consultations, diagnoses, prescriptions, record list) only, not the text inside uploaded documents.")
            if msg not in self.warnings:
                self.warnings.append(msg)
            return []
        blocks: list[ContextBlock] = []
        for h in hits:
            if h.distance > max_distance:
                continue
            # Re-verify against PostgreSQL: ownership + visibility (never trust vector metadata alone).
            doc = pdata.get_visible_document(self.db, self.ctx, h.document_id)
            if doc is None:
                continue
            src = Source(self._next_ref(), "DOCUMENT", doc.id, doc.record_id, doc.id,
                         (doc.document_date or doc.upload_date.date()).isoformat(), doc.document_type.value,
                         doc.title, excerpt=h.text[:280])
            blocks.append(ContextBlock(src, f"Excerpt from document {doc.id} '{doc.title}' dated {src.date}:\n{h.text}"))
        return blocks

    # --- Tool: Report Comparison -----------------------------------------
    def report_comparison(self, document_a_id: str, document_b_id: str) -> tuple[ContextBlock, ContextBlock]:
        self.used.append("report_comparison")
        out = []
        for doc_id in (document_a_id, document_b_id):
            doc = pdata.get_visible_document(self.db, self.ctx, doc_id)
            if doc is None:
                raise LookupError(doc_id)
            src = Source(self._next_ref(), "DOCUMENT", doc.id, doc.record_id, doc.id,
                         (doc.document_date or doc.upload_date.date()).isoformat(), doc.document_type.value, doc.title)
            out.append(ContextBlock(src, doc.extracted_text or ""))
        return out[0], out[1]

    # --- Tool: Source Lookup ---------------------------------------------
    def source_lookup(self, blocks: list[ContextBlock], answer: str) -> list[Source]:
        self.used.append("source_lookup")
        # Handles "[S1]" as well as grouped citations like "[S6, S7]".
        refs = {r for group in re.findall(r"\[([^\]]*)\]", answer) for r in re.findall(r"\bS\d+\b", group)}
        cited = [b.source for b in blocks if b.source.ref in refs]
        return cited or [b.source for b in blocks]
