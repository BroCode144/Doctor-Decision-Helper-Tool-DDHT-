"""Builds the black-box test dataset for the Decision Support pipeline.

Every patient here is FICTIONAL. Expected answers are worked out in THIS file, from the published formulas and
cut-offs, without importing any app code. That makes this file the "oracle": if the app and this file disagree,
one of them is wrong and the test shows it.

Run:   python3 build_dataset.py
Writes blackbox_cases.json (read by the runner) and blackbox_cases.csv (the readable test-case table).
"""

import csv
import json
import math
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).parent


# ---------------------------------------------------------------------------------------------------
# Oracle: published formulas, written out independently
# ---------------------------------------------------------------------------------------------------
# 2013 ACC/AHA Pooled Cohort Equations, Goff DC Jr et al., Circulation 2014, Table A.
# (coefficient per term, mean of the sum, baseline 10-year survival)
PCE = {
    ("female", "white"): (dict(ln_age=-29.799, ln_age2=4.884, ln_tc=13.540, ln_age_tc=-3.114, ln_hdl=-13.578,
                               ln_age_hdl=3.149, trt=2.019, untrt=1.957, smoker=7.574, age_smoker=-1.665, dm=0.661), -29.18, 0.9665),
    ("female", "aa"): (dict(ln_age=17.114, ln_tc=0.940, ln_hdl=-18.920, ln_age_hdl=4.475, trt=29.291, age_trt=-6.432,
                            untrt=27.820, age_untrt=-6.087, smoker=0.691, dm=0.874), 86.61, 0.9533),
    ("male", "white"): (dict(ln_age=12.344, ln_tc=11.853, ln_age_tc=-2.664, ln_hdl=-7.990, ln_age_hdl=1.769,
                             trt=1.797, untrt=1.764, smoker=7.837, age_smoker=-1.795, dm=0.658), 61.18, 0.9144),
    ("male", "aa"): (dict(ln_age=2.469, ln_tc=0.302, ln_hdl=-0.307, trt=1.916, untrt=1.809, smoker=0.549, dm=0.645), 19.54, 0.8954),
}


def oracle_pce(age, sex, group, tc, hdl, sbp, treated, smoker, diabetes):
    c, mean, s0 = PCE[(sex, group)]
    la, lt, lh, ls = math.log(age), math.log(tc), math.log(hdl), math.log(sbp)
    terms = dict(ln_age=la, ln_age2=la * la, ln_tc=lt, ln_age_tc=la * lt, ln_hdl=lh, ln_age_hdl=la * lh,
                 trt=ls if treated else 0, age_trt=la * ls if treated else 0,
                 untrt=0 if treated else ls, age_untrt=0 if treated else la * ls,
                 smoker=1 if smoker else 0, age_smoker=la if smoker else 0, dm=1 if diabetes else 0)
    s = sum(c.get(k, 0) * v for k, v in terms.items())
    pct = round((1 - s0 ** math.exp(s - mean)) * 100, 1)
    cat = "low" if pct < 5 else "borderline" if pct < 7.5 else "intermediate" if pct < 20 else "high"
    return pct, cat


def oracle_egfr(cr, age, sex):
    """CKD-EPI 2021 (Inker LA et al., NEJM 2021)."""
    k, a = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
    v = 142 * min(cr / k, 1) ** a * max(cr / k, 1) ** -1.2 * 0.9938 ** age * (1.012 if sex == "female" else 1)
    v = round(v, 1)
    stage = "G1" if v >= 90 else "G2" if v >= 60 else "G3a" if v >= 45 else "G3b" if v >= 30 else "G4" if v >= 15 else "G5"
    return v, stage


def oracle_fib4(age, ast, alt, plt):
    """Sterling 2006; age 65+ lower cut-off 2.0 (McPherson 2017)."""
    v = round(age * ast / (plt * math.sqrt(alt)), 2)
    low = 2.0 if age >= 65 else 1.3
    return v, "low probability" if v < low else "indeterminate" if v <= 2.67 else "high probability"


def oracle_anaemia(hb, sex, pregnant=False):
    """WHO 2011 thresholds, adults."""
    cut = 13.0 if sex == "male" else 11.0 if pregnant else 12.0
    if hb >= cut:
        return "no anaemia"
    if pregnant:
        return "mild" if hb >= 10 else "moderate" if hb >= 7 else "severe"
    return "mild" if hb >= 11 else "moderate" if hb >= 8 else "severe"


def oracle_hba1c(v):
    return "normal" if v < 5.7 else "prediabetes" if v < 6.5 else "diabetes"


def oracle_fpg(v):
    return "normal" if v < 100 else "prediabetes" if v < 126 else "diabetes"


# ---------------------------------------------------------------------------------------------------
# Fictional patients
# ---------------------------------------------------------------------------------------------------
LAB_NAMES = {  # how each test is printed on the (fictional) lab report
    "total_cholesterol": ("Total cholesterol", "mg/dL"), "hdl": ("HDL cholesterol", "mg/dL"),
    "creatinine": ("Creatinine", "mg/dL"), "ast": ("AST", "U/L"), "alt": ("ALT", "U/L"),
    "platelets": ("Platelet count", "10^3/uL"), "hemoglobin": ("Hemoglobin", "g/dL"),
    "hba1c": ("HbA1c", "%"), "fasting_glucose": ("Fasting glucose", "mg/dL"),
}
BASE_PATIENT = {
    "age": 55, "sex": "male", "name": "Test Patient Arjun",
    "labs": {"total_cholesterol": 213, "hdl": 50, "creatinine": 1.0, "ast": 30, "alt": 30, "platelets": 250,
             "hemoglobin": 14.5, "hba1c": 5.4, "fasting_glucose": 92},
    "medications": [], "diagnoses": [],
}
BASE_INPUTS = {"group": "white", "smoker": False, "diabetes": False, "bp_treated": False, "systolic_bp": 120,
               "chest_pain_type": 3, "resting_ecg": 0, "fasting_sugar_over_120": False}
EXERCISE = {"max_heart_rate": 150, "exercise_angina": False, "st_depression": 1.0, "st_slope": 1,
            "fluoroscopy_vessels": 0, "thallium": 3}


def patient(**changes):
    p = deepcopy(BASE_PATIENT)
    labs = changes.pop("labs", None)
    drop = changes.pop("drop_labs", [])
    p.update(changes)
    if labs:
        p["labs"].update(labs)
    for k in drop:
        p["labs"].pop(k, None)
    return p


def inputs(**changes):
    d = deepcopy(BASE_INPUTS)
    for k, v in changes.items():
        if v is None:
            d.pop(k, None)
        else:
            d[k] = v
    return d


CASES: list[dict] = []


def case(id_, area, technique, requirement, description, p, i, expect, *, role="doctor", patient_id="P001"):
    CASES.append({"id": id_, "area": area, "technique": technique, "requirement": requirement, "description": description,
                  "role": role, "patient_id": patient_id, "patient": p, "inputs": i, "expect": expect})


def pair(id_, area, technique, requirement, description, base, follow, expect):
    CASES.append({"id": id_, "area": area, "technique": technique, "requirement": requirement, "description": description,
                  "base": base, "follow": follow, "expect": expect})


REQ = "Decision support (doctor)"

# --- 1. Blood sugar (ADA cut-offs): boundary values ----------------------------------------------------
for n, v in enumerate([5.6, 5.7, 6.4, 6.5], 1):
    case(f"GLY-{n:02d}", "Blood sugar (HbA1c)", "Boundary value", REQ, f"HbA1c {v}% is put in the right ADA range",
         patient(labs={"hba1c": v}, drop_labs=["fasting_glucose"]), inputs(),
         [{"card": "glycaemia", "status": "ok", "category_contains": f"HbA1c {v:g}: {oracle_hba1c(v)}"}])
for n, v in enumerate([99, 100, 125, 126], 5):
    case(f"GLY-{n:02d}", "Blood sugar (fasting glucose)", "Boundary value", REQ, f"Fasting glucose {v} mg/dL is put in the right ADA range",
         patient(labs={"fasting_glucose": v}, drop_labs=["hba1c"]), inputs(),
         [{"card": "glycaemia", "status": "ok", "category_contains": f"Fasting plasma glucose {v:g}: {oracle_fpg(v)}"}])
case("GLY-09", "Blood sugar", "Missing input", REQ, "No HbA1c or glucose in any report: asks, does not guess",
     patient(drop_labs=["hba1c", "fasting_glucose"]), inputs(),
     [{"card": "glycaemia", "status": "needs_input", "missing_includes": "hba1c"}])

# --- 2. Anaemia (WHO thresholds): equivalence classes + boundaries -------------------------------------
for n, (sex, hb, preg, tech) in enumerate([
        ("male", 13.0, False, "Boundary value"), ("male", 12.9, False, "Boundary value"),
        ("female", 12.0, False, "Boundary value"), ("female", 11.9, False, "Boundary value"),
        ("female", 10.9, False, "Equivalence class"), ("female", 7.9, False, "Equivalence class"),
        ("female", 10.5, True, "Equivalence class")], 1):
    exp = oracle_anaemia(hb, sex, preg)
    case(f"ANA-{n:02d}", "Anaemia (WHO)", tech, REQ, f"{sex.title()}{', pregnant' if preg else ''}, Hb {hb} g/dL: {exp}",
         patient(sex=sex, labs={"hemoglobin": hb}), inputs(pregnant=True) if preg else inputs(),
         [{"card": "anaemia", "status": "ok", "category_contains": exp}])
case("ANA-08", "Anaemia (WHO)", "Invalid input", REQ, "Hb 2.5 g/dL is impossible: refuses instead of scoring",
     patient(labs={"hemoglobin": 2.5}), inputs(), [{"card": "anaemia", "status": "not_applicable"}])

# --- 3. Kidney (CKD-EPI 2021) ----------------------------------------------------------------------------
for n, (sex, age, cr) in enumerate([("male", 50, 1.0), ("female", 50, 1.0), ("male", 70, 2.0), ("female", 30, 0.6)], 1):
    v, st = oracle_egfr(cr, age, sex)
    case(f"KID-{n:02d}", "Kidney (eGFR)", "Equivalence class", REQ, f"{sex.title()} {age}, creatinine {cr} mg/dL: eGFR {v} ({st})",
         patient(sex=sex, age=age, labs={"creatinine": cr}), inputs(),
         [{"card": "egfr", "status": "ok", "value": v, "tolerance": 0.15, "category_contains": st}])
v, st = oracle_egfr(1.5, 55, "male")
case("KID-05", "Kidney (eGFR)", "Equivalence class", REQ, "Creatinine typed by the doctor (1.5) overrides the report (1.0)",
     patient(), inputs(creatinine_mg_dl=1.5), [{"card": "egfr", "status": "ok", "value": v, "tolerance": 0.15, "category_contains": st}])

# --- 4. Liver (FIB-4) ----------------------------------------------------------------------------------
for n, (age, ast, alt, plt, unit_note) in enumerate([(50, 40, 30, 200, ""), (45, 20, 25, 300, ""), (60, 90, 45, 110, ""),
                                                     (70, 30, 36, 200, " (age 65+ uses the 2.0 cut-off)")], 1):
    v, cat = oracle_fib4(age, ast, alt, plt)
    case(f"LIV-{n:02d}", "Liver (FIB-4)", "Boundary value" if age >= 65 else "Equivalence class", REQ,
         f"Age {age}, AST {ast}, ALT {alt}, platelets {plt}: FIB-4 {v} = {cat}{unit_note}",
         patient(age=age, labs={"ast": ast, "alt": alt, "platelets": plt}), inputs(),
         [{"card": "fib4", "status": "ok", "value": v, "tolerance": 0.011, "category_contains": cat}])
v, cat = oracle_fib4(50, 40, 30, 200)
p = patient(age=50, labs={"ast": 40, "alt": 30})
p["labs"].pop("platelets")
p["extra_report_lines"] = ["Platelet count: 2.0 lakh/uL"]
case("LIV-05", "Liver (FIB-4)", "Equivalence class", REQ, "Platelets printed in lakh/uL (Indian labs) are converted: same answer as LIV-01",
     p, inputs(), [{"card": "fib4", "status": "ok", "value": v, "tolerance": 0.011}])

# --- 5. 10-year heart attack / stroke risk (Pooled Cohort Equations) -----------------------------------
# The guideline's own worked example: age 55, TC 213, HDL 50, SBP 120 untreated, non-smoker, no diabetes.
for n, (sex, group, published) in enumerate([("female", "white", 2.1), ("female", "aa", 3.0), ("male", "white", 5.3), ("male", "aa", 6.1)], 1):
    case(f"ASC-{n:02d}", "Heart risk (ASCVD)", "Published example", REQ,
         f"Guideline worked example, {sex}, {'African American' if group == 'aa' else 'White'}: {published}%",
         patient(sex=sex), inputs(group=group), [{"card": "ascvd_10y", "status": "ok", "value": published, "tolerance": 0.1}])
v, cat = oracle_pce(40, "male", "white", 213, 50, 120, False, False, False)
case("ASC-05", "Heart risk (ASCVD)", "Boundary value", REQ, f"Age 40 (lowest allowed): scored, {v}% ({cat})",
     patient(age=40), inputs(), [{"card": "ascvd_10y", "status": "ok", "value": v, "tolerance": 0.15, "category_contains": cat}])
case("ASC-06", "Heart risk (ASCVD)", "Boundary value", REQ, "Age 39 (below the allowed 40-79): not scored, explains why",
     patient(age=39), inputs(), [{"card": "ascvd_10y", "status": "not_applicable", "warning_contains": "40-79"}])
case("ASC-07", "Heart risk (ASCVD)", "Boundary value", REQ, "Age 80 (above the allowed 40-79): not scored",
     patient(age=80), inputs(), [{"card": "ascvd_10y", "status": "not_applicable"}])
v, cat = oracle_pce(62, "male", "white", 240, 38, 150, True, True, True)
case("ASC-08", "Heart risk (ASCVD)", "Equivalence class", REQ, f"High-risk man (smoker, diabetic, treated BP 150): {v}% ({cat})",
     patient(age=62, labs={"total_cholesterol": 240, "hdl": 38}),
     inputs(smoker=True, diabetes=True, bp_treated=True, systolic_bp=150),
     [{"card": "ascvd_10y", "status": "ok", "value": v, "tolerance": 0.15, "category_contains": cat}])
case("ASC-09", "Heart risk (ASCVD)", "Equivalence class", REQ, "Past heart attack on record: equation is for first events only, so not scored",
     patient(diagnoses=["Old myocardial infarction"]), inputs(), [{"card": "ascvd_10y", "status": "not_applicable"}])
case("ASC-10", "Heart risk (ASCVD)", "Missing input", REQ, "Smoking status not recorded anywhere: asks the doctor",
     patient(), inputs(smoker=None), [{"card": "ascvd_10y", "status": "needs_input", "missing_includes": "smoker"}])
case("ASC-11", "Heart risk (ASCVD)", "Invalid input", REQ, "Total cholesterol 330 (outside 130-320): not scored",
     patient(labs={"total_cholesterol": 330}), inputs(), [{"card": "ascvd_10y", "status": "not_applicable"}])
case("ASC-12", "Heart risk (ASCVD)", "Equivalence class", REQ, "Patient on a statin: still scored, with a warning the risk may be low",
     patient(medications=["Atorvastatin 10 mg"]), inputs(), [{"card": "ascvd_10y", "status": "ok", "warning_contains": "statin"}])

# --- 6. Coronary artery disease probability (trained model, SKM-1) -------------------------------------
case("CAD-01", "Heart model (CAD)", "Equivalence class", REQ, "Clinic details only: gives a probability from the clinic model",
     patient(), inputs(), [{"card": "cad_cleveland", "status": "ok", "value_between": [0, 100], "variant": "clinic"}])
case("CAD-02", "Heart model (CAD)", "Equivalence class", REQ, "All six exercise-test results given: uses the fuller model",
     patient(), inputs(**EXERCISE), [{"card": "cad_cleveland", "status": "ok", "value_between": [0, 100], "variant": "full"}])
case("CAD-03", "Heart model (CAD)", "Missing input", REQ, "Only 5 of 6 exercise results: falls back to the clinic model and says so",
     patient(), inputs(**{**EXERCISE, "thallium": None}),
     [{"card": "cad_cleveland", "status": "ok", "variant": "clinic", "warning_contains": "5 of 6"}])
case("CAD-04", "Heart model (CAD)", "Boundary value", REQ, "Age 80 (model trained on ages 29-77): not scored",
     patient(age=80), inputs(), [{"card": "cad_cleveland", "status": "not_applicable"}])
case("CAD-05", "Heart model (CAD)", "Missing input", REQ, "Chest-pain type not given: asks the doctor",
     patient(), inputs(chest_pain_type=None), [{"card": "cad_cleveland", "status": "needs_input", "missing_includes": "chest_pain_type"}])

# --- 7. Medicine safety ----------------------------------------------------------------------------------
MEDS = [
    ("MED-01", ["Warfarin 5 mg", "Ibuprofen 400 mg"], [], {"interaction": ["warfarin", "ibuprofen"], "severity": "caution"},
     "Warfarin + ibuprofen: bleeding risk flagged"),
    ("MED-02", ["Isosorbide mononitrate 30 mg"], ["Sildenafil 50 mg"], {"interaction": ["isosorbide", "sildenafil"], "severity": "avoid", "involves_proposed": True},
     "Proposed sildenafil with a nitrate: 'avoid' (dangerous low BP)"),
    ("MED-03", ["Simvastatin 20 mg", "Clarithromycin 500 mg"], [], {"interaction": ["simvastatin", "clarithromycin"], "severity": "avoid"},
     "Simvastatin + clarithromycin: 'avoid' (muscle damage)"),
    ("MED-04", ["Lisinopril 10 mg", "Spironolactone 25 mg"], [], {"interaction": ["lisinopril", "spironolactone"], "severity": "caution"},
     "ACE inhibitor + spironolactone: high potassium flagged"),
    ("MED-05", ["Atorvastatin 10 mg", "Rosuvastatin 10 mg"], [], {"duplicate_class": "statins"},
     "Two statins: flagged as a duplicate"),
    ("MED-06", ["Paracetamol 500 mg", "Cetirizine 10 mg"], [], {"no_interactions": True},
     "Paracetamol + cetirizine: nothing flagged (no false alarm)"),
    ("MED-07", ["Zorvex 10 mg"], [], {"not_recognised_includes": "Zorvex 10 mg"},
     "Unknown medicine: listed as 'not recognised', not called safe"),
]
for id_, cur, prop, exp, desc in MEDS:
    case(id_, "Medicine safety", "Equivalence class", REQ, desc, patient(medications=cur), inputs(proposed_medications=prop), [{"meds": exp}])

# --- 8. Bad requests and access ------------------------------------------------------------------------
case("API-01", "Input checks", "Invalid input", REQ, "Systolic BP 300 typed by the doctor: rejected (422)", patient(), inputs(systolic_bp=300), [{"http_status": 422}])
case("API-02", "Input checks", "Invalid input", REQ, "Chest-pain type 5 (only 1-4 exist): rejected (422)", patient(), inputs(chest_pain_type=5), [{"http_status": 422}])
case("API-03", "Input checks", "Invalid input", REQ, "Creatinine 0.1 mg/dL typed by the doctor: rejected (422)", patient(), inputs(creatinine_mg_dl=0.1), [{"http_status": 422}])
case("API-04", "Access", "Security", "Only doctors can use decision support", "A patient calls the endpoint: refused (403)",
     patient(), inputs(), [{"http_status": 403}], role="patient")
case("API-05", "Access", "Invalid input", REQ, "Patient ID that does not exist: refused (404)", patient(), inputs(), [{"http_status": 404}], patient_id="P999")

# --- 9. Metamorphic: change one input, check which way the output moves ---------------------------------
B = {"patient": patient(), "inputs": inputs()}


def changed(p=None, i=None):
    return {"patient": patient(**(p or {})), "inputs": inputs(**(i or {}))}


META = [
    ("MET-01", "Heart risk (ASCVD)", "Non-smoker becomes a smoker", B, changed(i={"smoker": True}), "ascvd_10y", ">"),
    ("MET-02", "Heart risk (ASCVD)", "No diabetes becomes diabetes", B, changed(i={"diabetes": True}), "ascvd_10y", ">"),
    ("MET-03", "Heart risk (ASCVD)", "HDL ('good' cholesterol) 50 becomes 70", B, changed(p={"labs": {"hdl": 70}}), "ascvd_10y", "<"),
    ("MET-04", "Heart risk (ASCVD)", "Systolic BP 120 becomes 160", B, changed(i={"systolic_bp": 160}), "ascvd_10y", ">"),
    ("MET-05", "Kidney (eGFR)", "Creatinine 1.0 becomes 2.0", B, changed(p={"labs": {"creatinine": 2.0}}), "egfr", "<"),
    ("MET-06", "Kidney (eGFR)", "Age 45 becomes 70 (same creatinine)", changed(p={"age": 45}), changed(p={"age": 70}), "egfr", "<"),
    ("MET-07", "Liver (FIB-4)", "Platelets 250 become 120", B, changed(p={"labs": {"platelets": 120}}), "fib4", ">"),
    ("MET-08", "Heart model (CAD)", "Clinic model: age 45 becomes 70", changed(p={"age": 45}), changed(p={"age": 70}), "cad_cleveland", ">"),
    ("MET-09", "Heart model (CAD)", "Clinic model: female becomes male", changed(p={"sex": "female"}), B, "cad_cleveland", ">"),
    ("MET-10", "Heart model (CAD)", "Clinic model: systolic BP 120 becomes 160", B, changed(i={"systolic_bp": 160}), "cad_cleveland", ">"),
    ("MET-11", "Heart model (CAD)", "Full model: blocked vessels 0 become 3", changed(i=EXERCISE), changed(i={**EXERCISE, "fluoroscopy_vessels": 3}), "cad_cleveland", ">"),
    ("MET-12", "Heart model (CAD)", "Full model: angina on exercise no becomes yes", changed(i=EXERCISE), changed(i={**EXERCISE, "exercise_angina": True}), "cad_cleveland", ">"),
    ("MET-13", "Heart model (CAD)", "Full model: max heart rate 170 becomes 110", changed(i={**EXERCISE, "max_heart_rate": 170}), changed(i={**EXERCISE, "max_heart_rate": 110}), "cad_cleveland", ">"),
    ("MET-14", "Heart model (CAD)", "Full model: age 45 becomes 70", changed(p={"age": 45}, i=EXERCISE), changed(p={"age": 70}, i=EXERCISE), "cad_cleveland", ">"),
]
for id_, area, desc, base, follow, card, op in META:
    word = {">": "goes UP", "<": "goes DOWN"}[op]
    pair(id_, area, "Metamorphic", REQ, f"{desc}: result {word}", base, follow, [{"card": card, "op": op}])
pair("MET-15", "Whole pipeline", "Metamorphic (invariance)", REQ, "Patient's name changed, nothing else: every score stays the same",
     B, changed(p={"name": "Test Patient Kavya"}), [{"card": "*", "op": "=="}])
pair("MET-16", "Whole pipeline", "Metamorphic (repeatability)", REQ, "Exactly the same request twice: every score is identical",
     B, B, [{"card": "*", "op": "=="}])


def summary_in(c):
    if "base" in c:
        return "two runs (base vs changed), see description"
    p, i = c["patient"], c["inputs"]
    labs = ", ".join(f"{k}={v}" for k, v in p["labs"].items())
    extra = "; ".join(p.get("extra_report_lines", []))
    parts = [f"{p['sex']} {p['age']}", f"labs: {labs}" + (f"; {extra}" if extra else "")]
    if p["medications"]:
        parts.append("meds: " + ", ".join(p["medications"]))
    if p["diagnoses"]:
        parts.append("diagnoses: " + ", ".join(p["diagnoses"]))
    parts.append("doctor: " + ", ".join(f"{k}={v}" for k, v in i.items() if v not in (None, [], "")))
    if c.get("role", "doctor") != "doctor":
        parts.append(f"called as: {c['role']}")
    if c.get("patient_id", "P001") != "P001":
        parts.append(f"patient id: {c['patient_id']}")
    return " | ".join(parts)


def summary_out(c):
    out = []
    for e in c["expect"]:
        if "http_status" in e:
            out.append(f"HTTP {e['http_status']}")
        elif "meds" in e:
            out.append("; ".join(f"{k}={v}" for k, v in e["meds"].items()))
        elif "op" in e:
            out.append(f"{e['card']}: changed {e['op']} base")
        else:
            out.append("; ".join(f"{k}={v}" for k, v in e.items()))
    return " / ".join(out)


if __name__ == "__main__":
    (HERE / "blackbox_cases.json").write_text(json.dumps({
        "about": "Fictional black-box test cases for the Decision Support pipeline. Expected values from build_dataset.py (published formulas).",
        "cases": CASES}, indent=1))
    with open(HERE / "blackbox_cases.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Area", "Technique", "Requirement", "What is tested", "Input", "Expected output"])
        for c in CASES:
            w.writerow([c["id"], c["area"], c["technique"], c["requirement"], c["description"], summary_in(c), summary_out(c)])
    print(f"{len(CASES)} cases written")
