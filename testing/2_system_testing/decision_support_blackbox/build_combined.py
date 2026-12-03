"""Combined black-box dataset: the 72 hand-designed cases + realistic synthetic Indian patients.

Best of both:
  * from build_dataset.py: the independent "answer key" (published formulas, no app code), the test techniques,
    requirement traceability and the runner's case format;
  * from datasets/synthetic_india: realistic, varied Indian patients (age, sex, place, lifestyle, condition, lab
    patterns such as low platelets in dengue or high creatinine in CKD), each with a hidden true condition.

Every patient is FICTIONAL.

    python3 build_combined.py              # 72 designed + 100 synthetic cases
    python3 build_combined.py --n 300      # more synthetic patients

Writes combined_cases.csv (readable table) and combined_cases.json (runner input). Run them against the app with:
    cd full-system/backend && BLACKBOX_DATASET=combined .venv/bin/python -m pytest tests/blackbox_decision_support.py -q
"""

import argparse
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
SYNTH = HERE.parents[2] / "datasets" / "synthetic_india"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(SYNTH))

from build_dataset import CASES as DESIGNED, REQ, inputs, oracle_anaemia, oracle_egfr, oracle_fib4, oracle_hba1c, oracle_pce  # noqa: E402
from build_synthetic import make_case  # noqa: E402

AREA = "Realistic patient (synthetic India)"
TECH = "Realistic population"
NAMES = {"male": ["Arjun", "Ravi", "Imran", "Suresh", "Harpreet", "Vikram", "Anil", "Joseph", "Mahesh", "Kiran"],
         "female": ["Priya", "Lakshmi", "Fatima", "Sunita", "Meera", "Anjali", "Kavya", "Rekha", "Gurpreet", "Mary"]}

# Category cut-offs: a value this close to one is too close to call after rounding, so only the number is checked
EDGES = {"egfr": [90, 60, 45, 30, 15], "fib4": [1.3, 2.0, 2.67], "ascvd": [5, 7.5, 20]}


def near_edge(kind, v, margin):
    return any(abs(v - e) <= margin for e in EDGES[kind])


def lipids(r, sex, case):
    """Total cholesterol and HDL are not in the synthetic dataset; drawn here (Indian adults: often low HDL)."""
    tc = r.gauss(185 + (12 if case["chronic_conditions"] else 0), 32)
    hdl = r.gauss(40 if sex == "male" else 46, 8) - (4 if case["smoking"] == "current" else 0)
    return int(min(max(tc, 140), 300)), int(min(max(hdl, 25), 90))


def synthetic_cases(n, seed):
    r = random.Random(seed)
    pool = defaultdict(list)
    i = 0
    while sum(len(v) for v in pool.values()) < n * 6 and i < 200000:  # draw enough people to stratify by condition
        i += 1
        c = make_case(r, i)
        if c["age"] >= 18 and all(c[k] != "" for k in ("hb", "creatinine", "sgot", "sgpt", "platelets")):
            pool[c["true_condition"]].append(c)
    picked, conds = [], sorted(pool)
    while len(picked) < n and any(pool.values()):  # round-robin so every condition is represented
        for k in conds:
            if pool[k] and len(picked) < n:
                picked.append(pool[k].pop(0))

    out = []
    for j, c in enumerate(picked, 1):
        sex, age = c["gender"], c["age"]
        tc, hdl = lipids(r, sex, c)
        labs = {"total_cholesterol": tc, "hdl": hdl, "creatinine": float(c["creatinine"]), "ast": int(c["sgot"]),
                "alt": int(c["sgpt"]), "platelets": max(1, round(int(c["platelets"]) / 1000)), "hemoglobin": float(c["hb"])}
        if c["hba1c"] != "":
            labs["hba1c"] = float(c["hba1c"])
        diabetic = "diabetes" in c["chronic_conditions"] or c["true_condition"] == "type2_diabetes_new"
        treated = "hypertension" in c["chronic_conditions"]
        sbp = int(c["sbp_true"])
        smoker = c["smoking"] == "current"
        inp = inputs(smoker=smoker, diabetes=diabetic, bp_treated=treated, systolic_bp=sbp,
                     chest_pain_type=1 if c["chest_pain"] == "1" else 3)

        expect, checks = [], []
        v, st = oracle_egfr(labs["creatinine"], age, sex)
        e = {"card": "egfr", "status": "ok", "value": v, "tolerance": 0.15}
        if not near_edge("egfr", v, .2):
            e["category_contains"] = st
        expect.append(e); checks.append(f"eGFR {v} ({st})")
        a = oracle_anaemia(labs["hemoglobin"], sex)
        expect.append({"card": "anaemia", "status": "ok", "category_contains": a}); checks.append(f"anaemia: {a}")
        v, cat = oracle_fib4(age, labs["ast"], labs["alt"], labs["platelets"])
        e = {"card": "fib4", "status": "ok", "value": v, "tolerance": 0.011}
        if not near_edge("fib4", v, .02):
            e["category_contains"] = cat
        expect.append(e); checks.append(f"FIB-4 {v} ({cat})")
        if "hba1c" in labs:
            g = oracle_hba1c(labs["hba1c"])
            expect.append({"card": "glycaemia", "status": "ok", "category_contains": f"HbA1c {labs['hba1c']:g}: {g}"})
            checks.append(f"HbA1c {labs['hba1c']:g}: {g}")
        else:
            expect.append({"card": "glycaemia", "status": "needs_input", "missing_includes": "hba1c"})
            checks.append("no sugar test: asks for HbA1c")
        if 40 <= age <= 79 and 90 <= sbp <= 200:
            v, cat = oracle_pce(age, sex, "white", tc, hdl, sbp, treated, smoker, diabetic)
            e = {"card": "ascvd_10y", "status": "ok", "value": v, "tolerance": 0.15}
            if not near_edge("ascvd", v, .2):
                e["category_contains"] = cat
            expect.append(e); checks.append(f"ASCVD {v}% ({cat})")
        else:
            expect.append({"card": "ascvd_10y", "status": "not_applicable"})
            checks.append("ASCVD not scored (age or BP outside the equation's range)")

        out.append({
            "id": f"REAL-{j:03d}", "area": AREA, "technique": TECH, "requirement": REQ,
            "description": f"{age} {sex}, {c['location']}: " + "; ".join(checks),
            "role": "doctor", "patient_id": "P001",
            "patient": {"age": age, "sex": sex, "name": f"Test Patient {r.choice(NAMES[sex])}", "labs": labs,
                        "medications": [], "diagnoses": []},
            "inputs": inp, "expect": expect,
            # context from the synthetic population: shown in the CSV, never sent to the app or checked
            "context": {"source_case_id": c["case_id"], "location": c["location"], "hidden_condition": c["true_condition"],
                        "urgency": c["urgency"], "bp_device": c["bp_source_device"]},
        })
    return out


def readable(c):
    if "base" in c:
        return "pair (change one thing)", "", ""
    p, i = c["patient"], c["inputs"]
    labs = ", ".join(f"{k}={v:g}" for k, v in p["labs"].items())
    flags = ", ".join(f"{k}={v}" for k, v in i.items())
    return f"{p['sex']} {p['age']} | labs: {labs} | doctor: {flags}", \
        "; ".join(", ".join(f"{k}={v}" for k, v in e.items()) for e in c["expect"]), ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    synth = synthetic_cases(a.n, a.seed)
    cases = [dict(c, source="designed") for c in DESIGNED] + [dict(c, source="synthetic_india") for c in synth]

    (HERE / "combined_cases.json").write_text(json.dumps({
        "about": "FICTIONAL test patients. 'designed' = hand-made edge cases; 'synthetic_india' = realistic patients from "
                 "datasets/synthetic_india. Expected answers come from published formulas in build_dataset.py, not app code.",
        "cases": cases}, indent=1))
    with (HERE / "combined_cases.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["ID", "Source", "Area", "Technique", "Requirement", "What is tested", "Input", "Expected output",
                    "Location", "Hidden true condition (not sent to app)", "Urgency (not sent to app)"])
        for c in cases:
            inp, exp, _ = readable(c)
            if "base" in c:
                exp = ", ".join(f"{k}={v}" for k, v in c["expect"][0].items())
            ctx = c.get("context", {})
            w.writerow([c["id"], c["source"], c["area"], c["technique"], c["requirement"], c["description"], inp, exp,
                        ctx.get("location", ""), ctx.get("hidden_condition", ""), ctx.get("urgency", "")])
    n_exp = sum(len(c["expect"]) for c in synth)
    print(f"{len(DESIGNED)} designed + {len(synth)} synthetic = {len(cases)} cases "
          f"({n_exp} expected answers on the synthetic patients)")


CASES = None  # filled when imported by the runner
if __name__ == "__main__":
    main()
else:
    CASES = [dict(c, source="designed") for c in DESIGNED] + [dict(c, source="synthetic_india") for c in synthetic_cases(100, 7)]
