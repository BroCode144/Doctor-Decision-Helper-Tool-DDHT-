"""The single DDHT Patient-Record AI Agent.

One agent, several tools (record retrieval, document retrieval/RAG, timeline
retrieval, report comparison, source lookup) and one LLM (GPT-OSS 120B by default, MedGemma as backup; set in backend/.env).
There are no separate summary/diagnosis/prescription agents.

The agent can only be constructed with an AuthorizedPatientContext, so it
never sees data for a patient the doctor is not authorized to access.
"""

import re
from collections.abc import Callable
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.modules.ai.llm import LLMClient
from app.modules.ai.tools import ContextBlock, Toolbox
from app.shared.access_control import AuthorizedPatientContext

INSUFFICIENT = "The available patient records do not contain sufficient information to answer this question."

SAFETY_REFUSAL = (
    "DDHT provides information from the patient's records only. It does not generate diagnoses, "
    "treatment plans, prescribing or medication recommendations, or other medical decisions. "
    "Clinical decisions remain the responsibility of the treating doctor. You can ask what is "
    "documented instead, e.g. \"What prescriptions are recorded?\""
)

SYSTEM_PROMPT = """You are the DDHT Patient-Record Assistant, a records-retrieval assistant used by an authorized doctor.
You are NOT a doctor. Strict rules:
1. Use ONLY the numbered patient-record context provided. Never use outside knowledge about this patient.
2. Cite every factual statement with its source label in square brackets, e.g. [S2]. Only cite labels that exist in the context.
3. Never invent records, dates, lab values, medications, diagnoses or history.
4. Do NOT diagnose, do NOT recommend treatment, do NOT recommend or adjust medications or doses, do NOT make medical decisions.
5. Only report diagnoses that are explicitly recorded. Mark such facts as DOCUMENTED. If something is not in the records, say it is NOT AVAILABLE in the records. Never turn an inference into a diagnosis; if you mention anything not explicitly stated, label it INFERRED / NOT AVAILABLE.
6. If the context does not contain the information needed, reply exactly: "{insufficient}"
7. Be concise and factual. Use short headings and bullet points.""".format(insufficient=INSUFFICIENT)

_SAFETY_PATTERNS = [
    r"\bshould\s+(i|we|he|she|they|the\s+patient|this\s+patient)\b.{0,40}\b(prescribe|give|start|take|treat|use|increase|decrease|reduce|stop|switch|administer|operate)\b",
    r"\b(recommend|suggest|advise|propose)\w*\b.{0,60}\b(treatment|medication|medicine|drug|dose|dosage|therapy|prescription|surgery)\b",
    r"\bwhat\s+(medication|medicine|drug|treatment|therapy|dose|dosage)s?\b.{0,30}\b(should|would|to\s+(give|prescribe|use|start))\b",
    r"\bwhat\s+should\s+(i|we)\s+(prescribe|give|do)\b",
    r"\bhow\s+(should|do|can)\s+(i|we)\s+treat\b",
    r"\b(best|right|appropriate)\s+(treatment|medication|medicine|drug|dose|therapy)\b",
    r"\bdiagnose\s+(this|the)\s+patient\b",
]


def is_treatment_request(question: str) -> bool:
    q = question.lower()
    return any(re.search(p, q) for p in _SAFETY_PATTERNS)


def _format_context(blocks: list[ContextBlock]) -> str:
    return "\n\n".join(
        f"[{b.source.ref}] ({b.source.record_type}, {b.source.date}, id {b.source.source_id})\n{b.text}" for b in blocks
    )


_ODD_CITATION = re.compile(r"[【\[]\s*(S\d+)(?:\s*[†‡][^\]】]*)?\s*[】\]]")


_BRACKETED = re.compile(r"\[[^\]]*\]")
_BARE_REF = re.compile(r"(?<![\w\[])S(\d{1,3})(?![\w\]])")


def _normalize_citations(answer: str) -> str:
    """Different models format citations differently; make them all [S#].

    Handles 【S2】, 【S2†L1-L3】, [S2†...] and bare references such as "see S11, S15".
    """
    answer = _ODD_CITATION.sub(r"[\1]", answer)
    out, pos = [], 0
    for m in _BRACKETED.finditer(answer):  # leave text inside [...] untouched
        out.append(_BARE_REF.sub(r"[S\1]", answer[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_BARE_REF.sub(r"[S\1]", answer[pos:]))
    return "".join(out)


def _is_insufficient(answer: str) -> bool:
    """True only when the model's whole answer is the insufficient-information
    sentence. A real answer that also notes some detail is unavailable is kept."""
    text = re.sub(r"[^a-z ]", "", answer.lower()).strip()
    return "do not contain sufficient information" in text and len(text) <= len(INSUFFICIENT) + 40


class DDHTAgent:
    def __init__(self, db: Session, ctx: AuthorizedPatientContext, llm_factory: Callable[[], LLMClient]):
        if not isinstance(ctx, AuthorizedPatientContext) or not ctx.is_doctor:
            raise PermissionError("The DDHT AI agent requires an authorized doctor context.")
        self.ctx = ctx
        self.tools = Toolbox(db, ctx)
        self._llm_factory = llm_factory

    def _llm(self) -> LLMClient:
        return self._llm_factory()  # raises LLMUnavailableError if not configured

    def _result(self, answer: str, sources, *, insufficient=False, safety=False, model=None, extra=None) -> dict:
        return {
            "patient_id": self.ctx.patient_id,
            "answer": answer,
            "sources": [s.as_dict() for s in sources],
            "insufficient_information": insufficient,
            "safety_refusal": safety,
            "model": model,
            "tools_used": list(dict.fromkeys(self.tools.used)),
            "warnings": list(self.tools.warnings),
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "disclaimer": "AI-generated from the patient's records only. Not a diagnosis or treatment recommendation.",
            **(extra or {}),
        }

    # ------------------------------------------------------------------
    def summary(self) -> dict:
        blocks = self.tools.record_retrieval()
        timeline = self.tools.timeline_retrieval()
        blocks += self.tools.document_retrieval(
            "laboratory results imaging findings discharge summary history", k=10, max_distance=2.0
        )
        if not blocks:
            return self._result(INSUFFICIENT, [], insufficient=True)
        tl = "\n".join(f"- {e['date']}: {e['title']}" for e in timeline[:40])
        prompt = (
            "Write a PATIENT HISTORY SUMMARY using only the context below. Format rules: use '### ' Markdown headings "
            "in this order (omit a heading if nothing is documented): Previous Consultations; Recorded Diagnoses; "
            "Recorded Prescriptions; Laboratory Reports; Imaging Reports; Major Chronological Events; Recent Records; "
            "Relevant Documented Changes. Under each heading use '- ' bullets, one fact per bullet, starting with the "
            "date (YYYY-MM-DD). Include key documented values (e.g. lab results with units) where present. "
            "Do not add a title line. Cite sources like [S1].\n\n"
            f"CHRONOLOGICAL TIMELINE (for ordering only):\n{tl}\n\nCONTEXT:\n{_format_context(blocks)}"
        )
        llm = self._llm()
        answer = _normalize_citations(llm.complete(SYSTEM_PROMPT, prompt, max_tokens=2000))
        if _is_insufficient(answer):
            return self._result(INSUFFICIENT, [], insufficient=True, model=llm.model)
        return self._result(answer, self.tools.source_lookup(blocks, answer), model=llm.model)

    def ask(self, question: str) -> dict:
        if is_treatment_request(question):
            return self._result(SAFETY_REFUSAL, [], safety=True)
        blocks = self.tools.record_retrieval()
        blocks += self.tools.document_retrieval(question)
        if not blocks:
            return self._result(INSUFFICIENT, [], insufficient=True)
        prompt = (
            f"QUESTION FROM THE DOCTOR: {question}\n\n"
            "Answer using only the context below and cite sources like [S1]. Distinguish DOCUMENTED facts from "
            "anything NOT AVAILABLE in the records.\n\n"
            f"CONTEXT:\n{_format_context(blocks)}"
        )
        llm = self._llm()
        answer = _normalize_citations(llm.complete(SYSTEM_PROMPT, prompt))
        if _is_insufficient(answer):
            return self._result(INSUFFICIENT, [], insufficient=True, model=llm.model)
        return self._result(answer, self.tools.source_lookup(blocks, answer), model=llm.model)

    def compare(self, document_a_id: str, document_b_id: str) -> dict:
        a, b = self.tools.report_comparison(document_a_id, document_b_id)
        reports = {
            "report_a": {**a.source.as_dict(), "text": a.text},
            "report_b": {**b.source.as_dict(), "text": b.text},
        }
        if not a.text.strip() or not b.text.strip():
            return self._result(
                "One or both reports have no extractable text, so they cannot be compared. "
                + INSUFFICIENT, [a.source, b.source], insufficient=True, extra=reports)
        prompt = (
            "Compare REPORT A and REPORT B below using only their contents. Format rules (Markdown):\n"
            + (
                "1. These are different kinds of report; start with a '### Note' section saying so in one sentence.\n"
                if a.source.record_type != b.source.record_type
                else "1. Do not write any Note or introduction section.\n"
            )
            + "2. '### Value Changes': a Markdown table with columns | Parameter | Report A | Report B | Change | for every "
            "measured value present in BOTH reports (include units). Change is one of: Increased, Decreased, Unchanged. "
            "Omit this section if there are no shared measurements.\n"
            "3. '### Other Differences': '- ' bullets for differing dates, findings and documented observations.\n"
            "4. '### Similarities': '- ' bullets.\n"
            "Describe only what the reports state; do not interpret clinical significance and do not recommend treatment. "
            "Do not add a title line. Cite [" + a.source.ref + "] and [" + b.source.ref + "].\n\n"
            f"REPORT A [{a.source.ref}] — {a.source.title} ({a.source.date}):\n{a.text[:6000]}\n\n"
            f"REPORT B [{b.source.ref}] — {b.source.title} ({b.source.date}):\n{b.text[:6000]}"
        )
        llm = self._llm()
        answer = _normalize_citations(llm.complete(SYSTEM_PROMPT, prompt, max_tokens=1000))
        return self._result(answer, [a.source, b.source], insufficient=_is_insufficient(answer),
                            model=llm.model, extra=reports)
