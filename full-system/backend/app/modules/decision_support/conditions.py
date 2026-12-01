""""Other conditions to consider": a short, checked AI suggestion list for the doctor.

The language model receives a few numbered facts and nothing else:
  S# symptoms (patient at booking / reception at check-in / doctor), V1 latest vitals, H# health background,
  M# results of the trained models and formulas (it may quote them but never change them), R# report passages
  found by document search, L# diseases common this month (admin-entered, with source) in the patient's city, a city they travelled to
  in the 3 weeks before booking, and the hospital's city.
It returns up to 5 conditions, each ranked "higher" or "possible" (never a percentage) with reasons that cite facts.
Every answer is checked: valid JSON, at least one valid citation per item, no percentages, no treatment advice,
no numbers that are not in the facts. One corrective retry, otherwise nothing is shown. The doctor decides.
"""

import json
import re
from datetime import date, datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.ai.llm import LLMUnavailableError
from app.modules.ai.tools import Toolbox
from app.modules.decision_support import explain as explain_mod
from app.models import LocalDiseasePattern, User
from app.modules.records import history as history_svc
from app.modules.booking import intake as intake_svc
from app.modules.records import patient_data as pdata
from app.modules.booking import questionnaire
from app.shared.access_control import AuthorizedPatientContext

MAX_ITEMS = 5
SYSTEM = (
    "You help a doctor think of conditions to consider. You do not diagnose, and the doctor decides. Use ONLY the "
    "numbered facts. Reply with JSON only: {\"conditions\": [{\"name\": \"...\", \"rank\": \"higher\" or \"possible\", "
    "\"why\": \"reasons citing facts like [S1][L1]\"}]}. At most 5 items, most likely first. Every reason must cite at "
    "least one fact id. Never give percentages or probabilities of your own (you may repeat a model result from an M fact "
    "exactly). Never suggest treatment, medicines, doses or tests to order. Mention a locally common disease only if the "
    "symptoms fit it. If the symptoms are too vague, return {\"conditions\": []}."
)
_PERCENT = re.compile(r"\d+(?:\.\d+)?\s*%|\bpercent\b|\bprobability of\b", re.I)
_EXTRA_ADVICE = re.compile(r"\b(prescribe|dose|dosage|\d+\s*mg\b|order (?:a |an )?(?:test|scan|x-ray|ct|mri)|"
                           r"start (?:on )?\w+|give \w+|treat (?:with|by))\b", re.I)


def _age(dob: date | None) -> str:
    if not dob:
        return "unknown age"
    t = date.today()
    return f"{t.year - dob.year - ((t.month, t.day) < (dob.month, dob.day))} years"


def build_facts(db: Session, ctx: AuthorizedPatientContext, doctor_user: User, analysis: dict) -> list[dict]:
    """Numbered facts, short on purpose: long inputs make models lose details and invent things."""
    facts: list[dict] = []

    def add(prefix, text, kind, **extra):
        n = sum(1 for f in facts if f["id"].startswith(prefix)) + 1
        facts.append({"id": f"{prefix}{n}", "text": text, "kind": kind, **extra})

    intake = intake_svc.recent_intake(db, ctx.patient_id)
    for e in intake["entries"][-6:]:
        who = {"PATIENT": "patient, when booking", "RECEPTION": "reception at check-in", "DOCTOR": "doctor"}.get(
            e["author_role"], e["author_role"].lower())
        extra = "; ".join(x for x in (e.get("duration") and f"for {e['duration']}", e.get("severity"),
                                       ", ".join(f["label"] for f in e["red_flags"])) if x)
        add("S", f"{e['text']}{' (' + extra + ')' if extra else ''} [{who}, {e['created_at'][:10]}]", "symptom")
    v = intake["latest_vitals"]
    if v:
        parts = [f"{k.replace('_', ' ')} {v[k]:g}" for k in intake_svc.VITAL_FIELDS if v.get(k) is not None]
        add("V", f"Vitals on {v['measured_at'][:10]}: " + ", ".join(parts), "vitals")
    p = pdata.get_patient(db, ctx)
    add("P", f"Patient: {_age(p.date_of_birth)}, {p.gender or 'sex not recorded'}", "patient")
    ans = questionnaire.latest(db, ctx.patient_id)
    if ans:
        add("P", questionnaire.summary(ans) + f" ({ans.created_at.date().isoformat()})", "patient")
    from app.modules.booking import intake_engine
    rec = intake_engine.latest_record(db, ctx.patient_id)
    if rec and (line := intake_engine.summary_line(rec)) != "Patient's intake answers: ":
        add("P", line + f" ({rec.created_at.date().isoformat()})", "patient")
    h = history_svc.health_history(db, ctx.patient_id)
    for c in h["conditions"]:
        add("H", f"Known condition: {c['name']}{' (' + c['detail'] + ')' if c['detail'] else ''}", "history")
    for s in h["surgeries"]:
        add("H", f"Past surgery: {s['name']}{' (' + s['detail'] + ')' if s['detail'] else ''}", "history")
    for f in h["family"]:
        add("H", f"Family history: {f['name']}{' (' + f['detail'] + ')' if f['detail'] else ''}", "history")
    for d in pdata.list_diagnoses(db, ctx)[:5]:
        add("H", f"Recorded diagnosis: {d.condition} ({d.status}, {d.diagnosis_date.isoformat()})", "history")
    for s in analysis["scores"]:
        if s["status"] == "ok":
            r = s["result"]
            val = f"{r['value']:g} {r['unit']}".strip() if r["value"] is not None else ""
            add("M", f"{s['title']}: {val + ', ' if val else ''}{r['category']} (measured by DDHT's tested model/formula)", "model")
    for f in analysis["findings"][:6]:
        add("M", f"Lab: {f['label']} {f['value']:g} {f['unit']} flagged {f['flag']} ({f['date'] or 'date unknown'})", "lab")
    symptom_text = " ".join(f["text"] for f in facts if f["kind"] == "symptom")
    if symptom_text:
        for b in Toolbox(db, ctx).document_retrieval(symptom_text, k=3)[:3]:
            add("R", f"{b.source.title} ({b.source.date}): {b.text[:300]}", "report")
    month = datetime.now(timezone.utc).month
    for city, why in _places(ans, doctor_user):
        for lp in db.scalars(select(LocalDiseasePattern).where(LocalDiseasePattern.city.ilike(city))):
            if lp.active_in(month):
                add("L", f"{lp.disease} is common in {lp.city} at this time of year ({lp.level.lower()}; {why}; "
                         f"source: {lp.source})", "local", city=lp.city)
    return facts


def _places(ans, doctor_user: User) -> list[tuple[str, str]]:
    """Cities whose seasonal diseases matter, each once, with why: the patient's (from the booking answers), a recent
    trip, then the hospital's."""
    hospital = doctor_user.doctor.hospital.city if doctor_user.doctor and doctor_user.doctor.hospital else None
    found: dict[str, list[str]] = {}
    for city, why in questionnaire.places(ans) + ([(hospital, "the hospital's city")] if hospital else []):
        found.setdefault(city.strip().lower(), [city]).append(why)
    return [(v[0], " and ".join(v[1:])) for v in found.values()]


def _prompt(facts: list[dict]) -> str:
    return "FACTS:\n" + "\n".join(f"[{f['id']}] {f['text']}" for f in facts)


def check(raw: str, facts: list[dict]) -> tuple[list[dict] | None, str | None]:
    """Returns (items, None) if the answer passes every check, otherwise (None, reason)."""
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        return None, "not JSON"
    try:
        items = json.loads(m.group(0)).get("conditions")
    except (ValueError, AttributeError):
        return None, "not JSON"
    if not isinstance(items, list):
        return None, "no list"
    ids = {f["id"] for f in facts}
    fact_text = " ".join(f["text"] for f in facts)
    out = []
    for it in items[:MAX_ITEMS]:
        if not isinstance(it, dict) or not str(it.get("name", "")).strip():
            return None, "item without a name"
        why = str(it.get("why", ""))
        cited = re.findall(r"\[([SVPHMRL]\d+)\]", why)
        if not cited or any(c not in ids for c in cited):
            return None, "missing or unknown citation"
        text = f"{it['name']} {why}"
        if _PERCENT.search(re.sub(r"\[[A-Z]\d+\]", "", text)) and not all(
                p in fact_text for p in _PERCENT.findall(text)):
            return None, "percentage that is not in the facts"
        if explain_mod._ADVICE.search(text) or _EXTRA_ADVICE.search(text):
            return None, "treatment or test advice"
        extra_numbers = explain_mod._numbers(re.sub(r"\[[A-Z]\d+\]", "", text)) - explain_mod._numbers(fact_text)
        if extra_numbers:
            return None, f"numbers not in the facts: {', '.join(sorted(extra_numbers)[:3])}"
        rank = "higher" if str(it.get("rank", "")).lower().startswith("h") else "possible"
        out.append({"name": str(it["name"]).strip()[:120], "rank": rank, "why": why.strip()[:600],
                    "cites": list(dict.fromkeys(cited))})
    return out, None


def suggest(db: Session, ctx: AuthorizedPatientContext, doctor_user: User, analysis: dict, llm_factory) -> dict:
    facts = build_facts(db, ctx, doctor_user, analysis)
    base = {"facts": facts, "conditions": [], "model": None, "status": "ok",
            "disclaimer": "Suggestions to consider, written by an AI from the facts listed. Not a diagnosis. The AI "
                          "gives no percentages; any number comes from the record or a tested model. The doctor decides."}
    if not any(f["kind"] == "symptom" for f in facts):
        return {**base, "status": "needs_symptoms",
                "message": "No symptoms are recorded yet. Add them (Additional symptoms) to get suggestions."}
    try:
        llm = llm_factory()
        raw = llm.complete(SYSTEM, _prompt(facts), max_tokens=900)
        items, problem = check(raw, facts)
        if problem:
            raw = llm.complete(SYSTEM, _prompt(facts) + f"\n\nYour previous answer was rejected ({problem}). "
                               "Follow the rules exactly.", max_tokens=900)
            items, problem = check(raw, facts)
    except LLMUnavailableError as e:
        return {**base, "status": "unavailable", "message": e.message}
    if problem:
        return {**base, "status": "rejected", "model": llm.model,
                "message": f"The AI's answer failed the safety check ({problem}), so it is not shown."}
    return {**base, "conditions": items, "model": llm.model}
