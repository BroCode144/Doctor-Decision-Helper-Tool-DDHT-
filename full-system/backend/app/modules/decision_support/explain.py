"""Optional AI paragraph for the Decision Support view.

The LLM never calculates anything. It receives a numbered list of facts already produced by the formulas and the
lab parser, and may only restate and connect them. Its answer is then checked:
  - every number it writes must appear in the facts,
  - every [F#] citation must exist and at least one must be present,
  - it must contain no advice wording (recommend / should start / ...).
If any check fails, or the AI service is unavailable, a plain template built from the same facts is returned.
"""

import re

from app.modules.ai.llm import LLMClient, LLMUnavailableError

SYSTEM = """You are the DDHT decision-support writer for an authorized doctor. You are NOT a doctor.
Rules:
1. Use ONLY the numbered facts provided. Do not use outside knowledge about this patient.
2. Cite every statement with its fact label in square brackets, e.g. [F3]. Only cite labels that exist.
3. Do not write any number, date or unit that is not in the facts. Do not calculate anything.
4. Do not diagnose. Do not recommend, start, stop or change any treatment or medicine. Do not say what the doctor should do.
5. If a score could not be calculated, say what is missing. Never guess missing inputs.
6. Be brief: at most 150 words, as short Markdown bullets under these headings (omit a heading with nothing to say):
### What stands out
### Scores
### Medicines
### Gaps in the record"""

_NUM = re.compile(r"\d+(?:\.\d+)?")
_ADVICE = re.compile(r"\b(recommend\w*|should (?:start|stop|prescribe|take|increase|reduce|switch|consider|be (?:started|stopped|given))|"
                     r"consider (?:starting|stopping|prescribing|adding)|(?:start|stop|prescribe|initiate) (?:a |an |the )?\w*(?:statin|therapy|medication|drug)\b)", re.I)


def build_facts(a: dict) -> list[str]:
    facts: list[str] = []
    for f in a["findings"][:12]:
        t = f.get("trend")
        trend = f"; previous results show it {t['direction']} by {abs(t['change']):g} across {t['n']} reports" if t and t["direction"] != "unchanged" else ""
        facts.append(f"{f['label']} {f['value']:g} {f['unit']} was flagged {f['flag']} in the report (reference: {f['reference'] or 'not printed'}) "
                     f"on {f['date'] or 'an unknown date'} [document {f['document_id']}]{trend}.")
    for s in a["scores"]:
        if s["status"] == "ok":
            r = s["result"]
            val = f"{r['value']:g} {r['unit']}".strip() if r["value"] is not None else ""
            facts.append(f"{s['title']}: {val + ', ' if val else ''}{r['category']}. Method: {s['formula']}.")
        elif s["status"] == "not_applicable":
            facts.append(f"{s['title']} is not applicable: {' '.join(s['warnings'])}")
        else:
            facts.append(f"{s['title']} could not be calculated; missing: " + "; ".join(m["label"] for m in s["missing"]) + ".")
    ms = a["medication_safety"]
    for i in ms["interactions"]:
        facts.append(f"Medicine interaction ({i['severity']}): {' + '.join(i['drugs'])}. {i['effect']} Source: {i['source']}.")
    for d in ms["duplicates"]:
        facts.append(f"Possible duplicate: {', '.join(d['drugs'])}. {d['note']}")
    if not ms["interactions"] and not ms["duplicates"]:
        facts.append(f"No interactions or duplicates were found among the {len(ms['checked_medicines'])} recognised medicines "
                     f"(the checker's list is short and not exhaustive).")
    for p in a["panels"]:
        facts.append(f"{p['panel']}: " + (f"last result {p['last_date']} ({p['months_ago']:g} months ago)." if p["last_date"] else "no result on record."))
    return facts


_THOUSANDS = re.compile(r"(?<=\d)[,\u202f\u00a0 ](?=\d{3}(?!\d))")
_CITE_GROUP = re.compile(r"[\[(]\s*(F\d+(?:\s*[,;&]\s*F\d+)*)\s*[\])]")


def normalise_citations(answer: str) -> str:
    """'[F1, F2]' and '(F3)' become '[F1][F2]' and '[F3]'. Nothing else is changed."""
    return _CITE_GROUP.sub(lambda m: "".join(f"[{f}]" for f in re.findall(r"F\d+", m.group(1))), answer)


def _numbers(text: str) -> set[str]:
    # 11,800 and 11800 are the same number; so are the non-breaking hyphens/spaces some models emit
    text = _THOUSANDS.sub("", text.replace("\u2011", "-").replace("\u2212", "-"))
    return {n.lstrip("0") or "0" for n in _NUM.findall(text)}


def check_answer(answer: str, facts: list[str]) -> str | None:
    """None if the answer passes every check, otherwise the reason it failed."""
    body = re.sub(r"\[F\d+\]", "", answer)  # answer is expected to be normalised already
    cited = {int(n) for n in re.findall(r"\[F(\d+)\]", answer)}
    if not cited:
        return "no citations"
    if any(n < 1 or n > len(facts) for n in cited):
        return "cites a fact that does not exist"
    allowed = _numbers("\n".join(facts))
    extra = _numbers(body) - allowed
    if extra:
        return f"contains numbers not in the facts: {sorted(extra)[:4]}"
    if _ADVICE.search(body):
        return "contains advice wording"
    return None


def template_summary(facts: list[str]) -> str:
    return "\n".join(f"- {f} [F{i}]" for i, f in enumerate(facts, 1))


def explain(analysis: dict, llm_factory) -> dict:
    facts = build_facts(analysis)
    numbered = "\n".join(f"[F{i}] {f}" for i, f in enumerate(facts, 1))
    out = {"facts": [{"label": f"F{i}", "text": f} for i, f in enumerate(facts, 1)], "model": None, "mode": "template", "notice": None}
    prompt = f"FACTS:\n{numbered}\n\nWrite the summary now."
    try:
        llm: LLMClient = llm_factory()
        problem = None
        for attempt in range(2):  # one corrective retry, then fall back to the plain facts
            answer = normalise_citations(llm.complete(SYSTEM, prompt, max_tokens=900).strip())
            problem = check_answer(answer, facts)
            if problem is None:
                out.update(text=answer, model=llm.model, mode="ai")
                return out
            prompt = (f"FACTS:\n{numbered}\n\nYour previous answer was rejected because it {problem}. Write it again, following every "
                      f"rule: cite each statement with [F#] labels from the facts, use only numbers that appear in the facts, no advice.")
    except LLMUnavailableError as exc:
        out["text"], out["notice"] = template_summary(facts), f"AI service unavailable ({exc.message}); showing the plain list of facts."
        return out
    out["text"], out["notice"] = template_summary(facts), f"The AI paragraph was rejected by the safety check ({problem}); showing the plain list of facts."
    return out
