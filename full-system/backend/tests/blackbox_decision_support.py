"""Black-box system test of the Decision Support pipeline.

It only uses the public API (POST /decision-support/patients/{id}/analyze), like the doctor's screen does, and
compares each answer with the expected output in testing/2_system_testing/decision_support_blackbox/blackbox_cases.json.
Before each case it rewrites the demo patient P001 (age, sex, name, one lab report, medicines, diagnoses) in the
TEST database, so every case starts from a known, fictional patient.

Not collected by a plain `pytest` run (the file name does not start with test_). Run it on its own:
    cd full-system/backend && .venv/bin/python -m pytest tests/blackbox_decision_support.py -q
It writes results.csv and results_summary.md next to the dataset.
"""

import csv
import os
import sys
from collections import Counter
from datetime import date
from pathlib import Path

from sqlalchemy import delete, select

from app.db.session import SessionLocal
from app.models import Consultation, Diagnosis, Document, HealthAnswers, Patient, Prescription, VitalSigns

from .conftest import login

DATASET = Path(__file__).resolve().parents[3] / "testing" / "2_system_testing" / "decision_support_blackbox"
sys.path.insert(0, str(DATASET))
from build_dataset import CASES, LAB_NAMES  # noqa: E402  (the dataset is built from the same file it is saved from)

# BLACKBOX_DATASET=combined also runs the realistic synthetic Indian patients (build_combined.py)
COMBINED = os.environ.get("BLACKBOX_DATASET") == "combined"
if COMBINED:
    from build_combined import CASES  # noqa: E402,F811
RESULTS = "results_combined" if COMBINED else "results"

NEUTRAL_DIAGNOSES = ["Acute upper respiratory tract infection", "Seasonal allergic rhinitis"]


def set_patient(p: dict) -> None:
    """Make P001 look exactly like the fictional patient `p`."""
    with SessionLocal() as db:
        pat = db.get(Patient, "P001")
        today = date.today()
        pat.date_of_birth = date(today.year - p["age"], 1, 1)
        pat.gender = p["sex"].title()
        pat.user.full_name = p["name"]
        for d in db.scalars(select(Document).where(Document.patient_id == "P001")):
            d.extracted_text = None
        report = ["City Diagnostics Lab (FICTIONAL TEST DATA)", f"Report date: {today.isoformat()}"]
        report += [f"{LAB_NAMES[k][0]}: {v:g} {LAB_NAMES[k][1]}" for k, v in p["labs"].items()]
        report += p.get("extra_report_lines", [])
        db.get(Document, "DOC-001").extracted_text = "\n".join(report)
        rx = list(db.scalars(select(Prescription).where(Prescription.patient_id == "P001").order_by(Prescription.id)))
        assert len(p["medications"]) <= len(rx), "too many medicines for the demo patient"
        for r in rx:
            r.status = "Completed"
        for r, med in zip(rx, p["medications"]):
            r.medication, r.status = med, "Active"
        dx = list(db.scalars(select(Diagnosis).where(Diagnosis.patient_id == "P001").order_by(Diagnosis.id)))
        for r, cond in zip(dx, (p["diagnoses"] + NEUTRAL_DIAGNOSES)[:len(dx)]):
            r.condition = cond
        for c in db.scalars(select(Consultation).where(Consultation.patient_id == "P001")):
            c.notes, c.follow_up = "", None  # no blood pressure hidden in old notes
        db.execute(delete(VitalSigns).where(VitalSigns.patient_id == "P001"))
        db.execute(delete(HealthAnswers).where(HealthAnswers.patient_id == "P001"))
        db.commit()


def call(client, headers, patient_id, p, inputs):
    set_patient(p)
    return client.post(f"/decision-support/patients/{patient_id}/analyze", headers=headers, json=inputs)


def describe(card: dict) -> str:
    r = card.get("result") or {}
    bits = [card["status"]]
    if r.get("value") is not None:
        bits.append(f"{r['value']:g}")
    if r.get("category"):
        bits.append(r["category"])
    if card.get("model"):
        bits.append(f"model={card['model']['variant']}")
    if card["missing"]:
        bits.append("asks for: " + ", ".join(m["name"] for m in card["missing"]))
    if card["warnings"]:
        bits.append("warning: " + card["warnings"][0][:90])
    return " | ".join(bits)


def check_card(card: dict, e: dict) -> list[str]:
    errs = []
    r = card.get("result") or {}
    if "status" in e and card["status"] != e["status"]:
        errs.append(f"status {card['status']} != {e['status']}")
    if "value" in e and (r.get("value") is None or abs(r["value"] - e["value"]) > e.get("tolerance", 0) + 1e-9):
        errs.append(f"value {r.get('value')} != {e['value']}")
    if "value_between" in e and not (r.get("value") is not None and e["value_between"][0] <= r["value"] <= e["value_between"][1]):
        errs.append(f"value {r.get('value')} outside {e['value_between']}")
    if "category_contains" in e and e["category_contains"].lower() not in (r.get("category") or "").lower():
        errs.append(f"category '{r.get('category')}' lacks '{e['category_contains']}'")
    if "missing_includes" in e and e["missing_includes"] not in {m["name"] for m in card["missing"]}:
        errs.append(f"does not ask for {e['missing_includes']}")
    if "warning_contains" in e and not any(e["warning_contains"].lower() in w.lower() for w in card["warnings"]):
        errs.append(f"no warning about '{e['warning_contains']}'")
    if "variant" in e and (card.get("model") or {}).get("variant") != e["variant"]:
        errs.append(f"model {(card.get('model') or {}).get('variant')} != {e['variant']}")
    return errs


def check_meds(ms: dict, e: dict) -> tuple[list[str], str]:
    errs = []
    actual = (f"interactions: {[(i['drugs'], i['severity']) for i in ms['interactions']]}; "
              f"duplicates: {[d['note'] for d in ms['duplicates']]}; not recognised: {ms['not_recognised']}")
    if "interaction" in e:
        a, b = e["interaction"]
        hits = [i for i in ms["interactions"] if a in " ".join(i["drugs"]).lower() and b in " ".join(i["drugs"]).lower()]
        if not hits:
            errs.append(f"no {a}+{b} interaction")
        elif hits[0]["severity"] != e["severity"]:
            errs.append(f"severity {hits[0]['severity']} != {e['severity']}")
        elif e.get("involves_proposed") and not hits[0]["involves_proposed"]:
            errs.append("not marked as involving the proposed medicine")
    if "duplicate_class" in e and not any(e["duplicate_class"] in d["note"] for d in ms["duplicates"]):
        errs.append(f"no duplicate {e['duplicate_class']}")
    if e.get("no_interactions") and (ms["interactions"] or ms["duplicates"]):
        errs.append("flagged something")
    if "not_recognised_includes" in e and e["not_recognised_includes"] not in ms["not_recognised"]:
        errs.append(f"{e['not_recognised_includes']} not listed as unrecognised")
    return errs, actual


def run_single(client, headers, c) -> tuple[str, list[str]]:
    r = call(client, headers, c.get("patient_id", "P001"), c["patient"], c["inputs"])
    errs, actual = [], []
    for e in c["expect"]:
        if "http_status" in e:
            actual.append(f"HTTP {r.status_code}")
            if r.status_code != e["http_status"]:
                errs.append(f"HTTP {r.status_code} != {e['http_status']}")
            continue
        if r.status_code != 200:
            return f"HTTP {r.status_code}: {r.text[:120]}", [f"HTTP {r.status_code}"]
        body = r.json()
        if "meds" in e:
            me, ma = check_meds(body["medication_safety"], e["meds"])
            errs += me; actual.append(ma)
        else:
            card = {s["id"]: s for s in body["scores"]}[e["card"]]
            errs += check_card(card, e); actual.append(describe(card))
    return " / ".join(actual), errs


def run_pair(client, headers, c) -> tuple[str, list[str]]:
    outs = []
    for side in (c["base"], c["follow"]):
        r = call(client, headers, "P001", side["patient"], side["inputs"])
        assert r.status_code == 200, r.text
        outs.append({s["id"]: s for s in r.json()["scores"]})
    base, follow = outs
    e = c["expect"][0]
    if e["card"] == "*":
        diff = [k for k in base if (base[k]["status"], base[k]["result"]) != (follow[k]["status"], follow[k]["result"])]
        return ("all scores identical" if not diff else f"changed: {diff}"), ([f"changed: {diff}"] if diff else [])
    b, f = base[e["card"]], follow[e["card"]]
    if b["status"] != "ok" or f["status"] != "ok":
        return f"base {b['status']}, changed {f['status']}", ["not scored"]
    bv, fv = b["result"]["value"], f["result"]["value"]
    ok = {">": fv > bv, "<": fv < bv}[e["op"]]
    return f"{bv:g} -> {fv:g}", ([] if ok else [f"expected changed {e['op']} base"])


def test_blackbox_decision_support(client):
    headers = {"doctor": login(client, "doctor@ddht.demo", "doctor123"), "patient": login(client, "patient@ddht.demo", "patient123")}
    rows, failures = [], []
    for c in CASES:
        h = headers[c.get("role", "doctor")]
        actual, errs = run_pair(client, h, c) if "base" in c else run_single(client, h, c)
        result = "PASS" if not errs else "FAIL"
        rows.append([c["id"], c["area"], c["technique"], c["description"], actual, result, "; ".join(errs)])
        if errs:
            failures.append((c["id"], c["description"], actual, errs))

    with open(DATASET / f"{RESULTS}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Area", "Technique", "What is tested", "Actual output", "Result", "Why it failed"])
        w.writerows(rows)

    total, passed = len(rows), sum(r[5] == "PASS" for r in rows)
    lines = ["# Decision Support black-box results", "",
             f"Run on {date.today().isoformat()} against the test database. All patients are fictional.", "",
             f"**{passed} of {total} passed ({passed / total:.0%}).**", "", "| Area | Passed | Total |", "|---|---|---|"]
    by_area_total, by_area_pass = Counter(r[1] for r in rows), Counter(r[1] for r in rows if r[5] == "PASS")
    lines += [f"| {a} | {by_area_pass[a]} | {n} |" for a, n in by_area_total.items()]
    lines += ["", "| Technique | Passed | Total |", "|---|---|---|"]
    by_t_total, by_t_pass = Counter(r[2] for r in rows), Counter(r[2] for r in rows if r[5] == "PASS")
    lines += [f"| {t} | {by_t_pass[t]} | {n} |" for t, n in by_t_total.items()]
    lines += ["", "## Failed cases", ""]
    lines += [f"- **{i}** {d}. Actual: {a}. ({'; '.join(e)})" for i, d, a, e in failures] or ["None."]
    (DATASET / f"{RESULTS}_summary.md").write_text("\n".join(lines) + "\n")

    assert not failures, f"{len(failures)} black-box case(s) failed; see {DATASET / (RESULTS + '_summary.md')}"
