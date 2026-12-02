"""Can a language model replace the tabular models? Same 40 patients per dataset, scored three ways:
the LLM zero-shot (no training), and the cross-validated logistic regression / XGBoost predictions for those
same rows (out-of-fold, so the models never trained on them).

The LLM is the DDHT backend's configured chain (Groq gpt-oss-120b, with fallbacks). MedGemma could not be run (its
weights need the account owner to accept Google's terms on Hugging Face); gpt-oss-120b is a far larger model.

Run from full-system/backend (uses the backend's LLM settings):
    cd backend && .venv/bin/python ../ml/llm_vs_models.py
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "backend"))

import numpy as np  # noqa: E402

from app.modules.ai.llm import get_llm  # noqa: E402

DICTIONARY = {
    "heart": "age (years); sex (1=male); cp chest pain type (1 typical angina, 2 atypical angina, 3 non-anginal, 4 asymptomatic); "
             "trestbps resting systolic BP mmHg; chol serum cholesterol mg/dL; fbs fasting sugar >120 mg/dL (1=yes); restecg "
             "(0 normal, 1 ST-T abnormality, 2 LV hypertrophy); thalach max heart rate on exercise test; exang exercise-induced angina "
             "(1=yes); oldpeak ST depression on exercise; slope of peak exercise ST (1 up, 2 flat, 3 down); ca number of major vessels "
             "coloured by fluoroscopy (0-3); thal (3 normal, 6 fixed defect, 7 reversible defect)",
    "liver": "Age; Gender (1=male); TB total bilirubin mg/dL; DB direct bilirubin; Alkphos alkaline phosphatase U/L; Sgpt ALT U/L; "
             "Sgot AST U/L; TP total protein g/dL; ALB albumin g/dL; A/G Ratio",
    "diabetes": "Pima Indian women 21+. preg number of pregnancies; plas 2-hour oral glucose tolerance test glucose mg/dL; pres diastolic "
                "BP mmHg; skin triceps skinfold mm; insu 2-hour serum insulin uU/mL; mass BMI; pedi diabetes pedigree function; age",
    "kidney_all": "UCI CKD: age; bp mmHg; sg urine specific gravity; al urine albumin (0-5); su urine sugar (0-5); rbc/pc urine red/pus "
                  "cells; pcc/ba pus cell clumps/bacteria; bgr random glucose mg/dL; bu blood urea mg/dL; sc serum creatinine mg/dL; "
                  "sod, pot mEq/L; hemo haemoglobin g/dL; pcv packed cell volume; wbcc, rbcc counts; htn, dm, cad yes/no; appet good/poor; "
                  "pe pedal oedema; ane anaemia",
}
DICTIONARY["kidney_leak_controlled"] = DICTIONARY["kidney_all"] + " (creatinine, urea, albumin and specific gravity removed)"

SYSTEM = ("You are a careful clinical risk estimator taking part in a research benchmark on public, anonymised datasets. "
          "For each patient, estimate the probability (0 to 1) of the stated outcome using only the values given. "
          "Reply with JSON only: {\"<id>\": probability, ...}. No other text.")


def auc(y, p):
    y, p = np.asarray(y), np.asarray(p)
    pos, neg = p[y == 1], p[y == 0]
    return float(np.mean([(a > b) + 0.5 * (a == b) for a in pos for b in neg]))


def ask(llm, key, outcome, rows):
    payload = {str(i): r for i, r in rows}
    user = (f"Outcome: {outcome}.\nVariables: {DICTIONARY[key]}.\nPatients (missing values are null):\n"
            f"{json.dumps(payload, default=str)}\n\nReturn JSON mapping every id to a probability.")
    text = llm.complete(SYSTEM, user, max_tokens=1500)
    m = re.search(r"\{.*\}", text, re.S)
    got = json.loads(m.group(0)) if m else {}
    return {int(k): float(v) for k, v in got.items() if str(k).isdigit()}


def main() -> int:
    llm = get_llm()
    out = {}
    for f in sorted((HERE / "data").glob("llm_eval_*.json")):
        key = f.stem.replace("llm_eval_", "")
        d = json.loads(f.read_text())
        rows = list(enumerate(d["rows"]))
        preds = {}
        for start in range(0, len(rows), 10):
            preds.update(ask(llm, key, d["outcome"], rows[start:start + 10]))
        ok = [i for i in range(len(rows)) if i in preds]
        y = [d["y"][i] for i in ok]
        p_llm = [preds[i] for i in ok]
        res = {"n_scored": len(ok), "llm_model": llm.model,
               "llm": {"auroc": auc(y, p_llm), "accuracy": float(np.mean((np.array(p_llm) >= 0.5) == np.array(y)))}}
        for name in ("Logistic regression", "XGBoost", "Calibrated XGBoost"):
            pm = [d["model_oof"][name][i] for i in ok]
            res[name] = {"auroc": auc(y, pm), "accuracy": float(np.mean((np.array(pm) >= 0.5) == np.array(y)))}
        out[key] = res
        print(f"{d['label']:75} n={len(ok):2d}  LLM AUROC {res['llm']['auroc']:.3f} acc {res['llm']['accuracy']:.2f} | "
              f"LogReg AUROC {res['Logistic regression']['auroc']:.3f} acc {res['Logistic regression']['accuracy']:.2f} | "
              f"XGBoost AUROC {res['XGBoost']['auroc']:.3f} acc {res['XGBoost']['accuracy']:.2f}")
    (HERE / "data" / "llm_vs_models.json").write_text(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
