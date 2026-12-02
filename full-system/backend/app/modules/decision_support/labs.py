"""Deterministic lab-value extraction from report text, plus trends and unit conversion.

No LLM is involved: numbers come from regular expressions over the text already extracted from each report, so
every value can be traced to a document and checked by eye. Flags (HIGH/LOW) come from the report itself: either the
lab's own flag word or the reference range printed in that report. We never invent a reference range.

Two layouts are understood:
  A) one line per result:   "HbA1c: 5.8 % (reference < 5.7) HIGH"
  B) a table flattened by the PDF text extractor, one cell per line: name / result / unit / reference range
Anything else is simply not extracted (the doctor sees the document itself next to the values).
"""

import re
from dataclasses import dataclass, field
from datetime import date

# canonical key -> (display label, canonical unit, regex over the lower-cased test name)
TESTS: dict[str, tuple[str, str, str]] = {
    "hemoglobin": ("Haemoglobin", "g/dL", r"^(hemoglobin|haemoglobin|hb|hgb)\b"),
    "wbc": ("White cell count", "/uL", r"^(total )?(wbc|white blood cell|leuk?ocyte)"),
    "platelets": ("Platelet count", "/uL", r"^(platelet|plt\b)"),
    "crp": ("C-reactive protein", "mg/L", r"\b(crp|c-reactive protein)\b"),
    "total_cholesterol": ("Total cholesterol", "mg/dL", r"^(total )?cholesterol(?!.*(ldl|hdl))|^total cholesterol"),
    "ldl": ("LDL cholesterol", "mg/dL", r"^ldl"),
    "hdl": ("HDL cholesterol", "mg/dL", r"^hdl"),
    "triglycerides": ("Triglycerides", "mg/dL", r"^triglyceride"),
    "fasting_glucose": ("Fasting glucose", "mg/dL", r"^(fasting (plasma |blood )?(glucose|sugar)|fbs|fpg)"),
    "hba1c": ("HbA1c", "%", r"^(hba1c|glycated h|glycosylated h|a1c)"),
    "alt": ("ALT (SGPT)", "U/L", r"^(alt|sgpt|alanine)"),
    "ast": ("AST (SGOT)", "U/L", r"^(ast|sgot|aspartate)"),
    "alp": ("Alkaline phosphatase", "U/L", r"^(alkaline phosphatase|alp\b)"),
    "bilirubin_total": ("Total bilirubin", "mg/dL", r"^(total bilirubin|bilirubin,? total)"),
    "bilirubin_direct": ("Direct bilirubin", "mg/dL", r"^(direct bilirubin|bilirubin,? direct)"),
    "albumin": ("Albumin", "g/dL", r"^(serum )?albumin"),
    "total_protein": ("Total protein", "g/dL", r"^total protein"),
    "creatinine": ("Creatinine", "mg/dL", r"^(serum )?creatinine"),
    "urea": ("Urea", "mg/dL", r"^(blood )?urea"),
    "sodium": ("Sodium", "mmol/L", r"^(serum )?sodium"),
    "potassium": ("Potassium", "mmol/L", r"^(serum )?potassium"),
}
# panels used for the "what is on record" overview
PANELS = {
    "Blood count": ("hemoglobin", "wbc", "platelets"),
    "Lipids": ("total_cholesterol", "ldl", "hdl", "triglycerides"),
    "Glucose / HbA1c": ("hba1c", "fasting_glucose"),
    "Liver": ("alt", "ast", "alp", "bilirubin_total", "albumin"),
    "Kidney": ("creatinine", "urea"),
}

_NUM = r"[-+]?\d[\d,]*\.?\d*"
_LINE_A = re.compile(
    rf"^(?P<name>[A-Za-z][A-Za-z0-9 ()/.,%+\-]*?)\s*:\s*(?P<value>{_NUM})\s*(?P<unit>[^\s(]*)\s*"
    rf"(?:\((?P<ref>[^)]*)\))?\s*(?P<flag>HIGH|LOW|CRITICAL\w*)?\s*$", re.I)
_UNIT = re.compile(r"^[A-Za-zµμ%/^0-9.*×x-]{1,16}$")
_RANGE = re.compile(rf"^[<>≤≥]?\s*{_NUM}(\s*[-–—]\s*{_NUM})?\s*[A-Za-z%/]*$")
_DATE_LABELS = re.compile(r"(?:sample collected|collection date|date collected|collected on|study date|report date)\W+(\d{4}-\d{2}-\d{2})", re.I)
_ISO = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


@dataclass
class LabValue:
    key: str | None          # canonical key, or None for tests we do not model
    name: str                # as printed in the report
    value: float
    unit: str
    low: float | None        # reference bounds taken from the report
    high: float | None
    ref_text: str | None
    flag: str | None         # "HIGH" / "LOW" / None, from the report or from its printed range
    flag_source: str | None  # "report flag" / "report range" / None
    date: date | None
    document_id: str
    document_title: str

    def as_dict(self) -> dict:
        return {"key": self.key, "name": self.name, "label": TESTS[self.key][0] if self.key else self.name,
                "value": self.value, "unit": self.unit, "reference": self.ref_text, "flag": self.flag,
                "flag_source": self.flag_source, "date": self.date.isoformat() if self.date else None,
                "document_id": self.document_id, "document_title": self.document_title}


def _num(s: str) -> float | None:
    try:
        return float(s.replace(",", "").replace("+", ""))
    except ValueError:
        return None


def canonical(name: str) -> str | None:
    n = re.sub(r"\s+", " ", name.strip().lower())
    for key, (_, _, pattern) in TESTS.items():
        if re.search(pattern, n):
            return key
    return None


def parse_reference(text: str | None) -> tuple[float | None, float | None]:
    """Reference bounds as printed: 'reference 13.0 - 17.0', 'desirable < 200', 'reference > 40', '7-56'."""
    if not text:
        return None, None
    t = text.replace("–", "-").replace("—", "-").replace("≤", "<").replace("≥", ">")
    m = re.search(rf"({_NUM})\s*(?:-|to)\s*({_NUM})", t)
    if m:
        lo, hi = _num(m.group(1)), _num(m.group(2))
        if lo is not None and hi is not None and lo <= hi:
            return lo, hi
    m = re.search(rf"<\s*({_NUM})", t)
    if m:
        return None, _num(m.group(1))
    m = re.search(rf">\s*({_NUM})", t)
    if m:
        return _num(m.group(1)), None
    return None, None


def _flag(value: float, low: float | None, high: float | None, word: str | None):
    if word and word.upper() in ("HIGH", "LOW"):
        return word.upper(), "report flag"
    if word and word.upper().startswith("CRITICAL"):
        return "CRITICAL", "report flag"
    if low is not None and value < low:
        return "LOW", "report range"
    if high is not None and value > high:
        return "HIGH", "report range"
    return None, None


def report_date(text: str, fallback: date | None) -> date | None:
    m = _DATE_LABELS.search(text)
    if m:
        try:
            return date.fromisoformat(m.group(1))
        except ValueError:
            pass
    return fallback


def parse_report(text: str | None, *, document_id: str, document_title: str, fallback_date: date | None = None) -> list[LabValue]:
    if not text:
        return []
    when = report_date(text, fallback_date)
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    found: list[LabValue] = []
    used: set[int] = set()

    def add(name, value, unit, ref, word):
        v = _num(value)
        if v is None:
            return
        low, high = parse_reference(ref)
        flag, src = _flag(v, low, high, word)
        found.append(LabValue(canonical(name), name.strip(), v, unit.strip().rstrip(".,;"), low, high, (ref or "").strip() or None,
                              flag, src, when, document_id, document_title))

    # layout A
    for i, ln in enumerate(lines):
        m = _LINE_A.match(ln)
        if m and not re.match(r"^(patient|sample|test|date|lab|report|dob|impression|valves|pericardium|study)\b", ln, re.I):
            add(m["name"], m["value"], m["unit"] or "", m["ref"], m["flag"])
            used.add(i)
    # layout B (cell per line): name, result, unit, reference range
    for i in range(len(lines) - 3):
        if any(j in used for j in range(i, i + 4)):
            continue
        name, val, unit, ref = lines[i : i + 4]
        if (re.match(r"^[A-Za-z]", name) and len(name) <= 60 and re.fullmatch(_NUM, val.replace(",", ""))
                and _UNIT.match(unit) and re.search(r"[A-Za-z%]", unit) and _RANGE.match(ref)):
            add(name, val, unit, ref, None)
            used.update(range(i, i + 4))
    return found


# ---------------------------------------------------------------------------
# Unit conversion to the units the score formulas use
# ---------------------------------------------------------------------------
def to_canonical(key: str, value: float, unit: str) -> tuple[float, bool]:
    """(value in canonical unit, converted?) Raises ValueError when the unit is not understood."""
    u = unit.lower().replace("µ", "u").replace("μ", "u").replace(" ", "")
    if key in ("total_cholesterol", "ldl", "hdl"):
        if "mmol" in u:
            return value * 38.67, True
    elif key == "triglycerides":
        if "mmol" in u:
            return value * 88.57, True
    elif key == "fasting_glucose":
        if "mmol" in u:
            return value * 18.016, True
    elif key == "creatinine":
        if "umol" in u:
            return value / 88.4, True
    elif key == "hemoglobin":
        if "g/l" in u and "dl" not in u:
            return value / 10, True
    elif key == "platelets":  # canonical here is 10^9/L for scoring (see platelets_10e9)
        pass
    return value, False


def platelets_10e9_l(value: float, unit: str) -> float:
    """Platelets in 10^9/L from /uL, /mm3, 10^3/uL, x10^9/L or lakh/uL."""
    u = unit.lower().replace("µ", "u").replace("μ", "u").replace(" ", "")
    if "lakh" in u:
        return value * 100
    if re.search(r"(10\^?3|x10\^?9|10\^?9|k/ul|thou)", u):
        return value
    if re.search(r"/(ul|mm3|mm\^3)", u) or value > 1000:
        return value / 1000
    return value


def latest_by_key(values: list[LabValue]) -> dict[str, LabValue]:
    out: dict[str, LabValue] = {}
    for v in sorted((x for x in values if x.key), key=lambda x: (x.date or date.min)):
        out[v.key] = v
    return out


@dataclass
class Trend:
    key: str
    label: str
    unit: str
    points: list[dict] = field(default_factory=list)

    def as_dict(self) -> dict:
        first, last = self.points[0], self.points[-1]
        delta = round(last["value"] - first["value"], 2)
        direction = "unchanged" if delta == 0 else "up" if delta > 0 else "down"
        return {"key": self.key, "label": self.label, "unit": self.unit, "points": self.points,
                "change": delta, "direction": direction, "n": len(self.points)}


def build_trends(values: list[LabValue]) -> list[dict]:
    by: dict[str, Trend] = {}
    for v in sorted((x for x in values if x.key and x.date), key=lambda x: x.date):
        t = by.setdefault(v.key, Trend(v.key, TESTS[v.key][0], v.unit))
        t.points.append({"date": v.date.isoformat(), "value": v.value, "flag": v.flag, "document_id": v.document_id})
    return [t.as_dict() for t in by.values() if len(t.points) >= 2]


def panel_overview(values: list[LabValue], today: date) -> list[dict]:
    latest = latest_by_key(values)
    out = []
    for panel, keys in PANELS.items():
        dates = [latest[k].date for k in keys if k in latest and latest[k].date]
        last = max(dates) if dates else None
        out.append({"panel": panel, "last_date": last.isoformat() if last else None,
                    "months_ago": round((today - last).days / 30.4, 1) if last else None})
    return out
