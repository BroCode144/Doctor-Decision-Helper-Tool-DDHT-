"""Benchmark of the larger public datasets found on 1 Nov 2026, with the same algorithms as benchmark_models.py.

Datasets
  cardio70k   OpenML #45547 "Cardiovascular-Disease-dataset" (Kaggle mirror): 70,000 exams; licence UNKNOWN, origin undocumented
  cdc_diab    UCI #891 CDC Diabetes Health Indicators (BRFSS survey): 253,680 people, self-reported answers
  hcv         UCI #571 HCV data (CC BY 4.0): 615 blood donors and hepatitis C patients with liver lab values
  nhanes_*    NHANES 2017-2018 (US CDC, public): real exam and lab values. Three SCREENING tasks, each built WITHOUT the
              measurements that define the condition (otherwise the model just reads the answer):
                nhanes_diabetes  diabetes (told by a doctor, or HbA1c >= 6.5%, or fasting glucose >= 126) from non-glucose inputs
                nhanes_ckd       chronic kidney disease (eGFR < 60 by CKD-EPI 2021, or urine albumin/creatinine >= 30) from non-kidney inputs
                nhanes_cvd       ever told: heart failure, coronary disease, angina, heart attack or stroke (cross-sectional)

Protocol: duplicates removed; stratified 5-fold cross-validation (5 repeats for small data, 1 for > 20,000 rows);
metrics on out-of-fold predictions only; pre-processing inside each fold; majority-class baseline.
Run: cd ml && .venv/bin/python benchmark_more.py
"""

import io
import json
import sys
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from xgboost import XGBClassifier

import benchmark_models as B

warnings.filterwarnings("ignore")
DATA = Path(__file__).resolve().parent / "data"
NH = DATA / "nhanes_2017"
SEED = 0


# ----------------------------------------------------------------------------------------------- loaders
def cardio70k():
    path = DATA / "cardio70k.csv"
    if not path.exists():
        from sklearn.datasets import fetch_openml

        fetch_openml(data_id=45547, as_frame=True, parser="liac-arff").frame.to_csv(path, index=False)
    df = pd.read_csv(path)
    df = df.drop(columns=[c for c in ("id",) if c in df.columns])
    y = df.pop("cardio").astype(int)
    df["age"] = df["age"] / 365.25
    df["male"] = (df.pop("gender") == 2).astype(int)
    # implausible blood pressures (typing errors in the source) become missing rather than silently trusted
    for c, lo, hi in (("ap_hi", 70, 250), ("ap_lo", 40, 160), ("height", 120, 220), ("weight", 30, 250)):
        df.loc[(df[c] < lo) | (df[c] > hi), c] = np.nan
    df["bmi"] = df["weight"] / (df["height"] / 100) ** 2
    return df, y, ["cholesterol", "gluc"], "Cardiovascular disease, 70k exams (OpenML #45547; licence unknown)"


def cdc_diabetes():
    path = DATA / "cdc_diabetes.csv"
    if not path.exists():
        from ucimlrepo import fetch_ucirepo

        d = fetch_ucirepo(id=891)
        d.data.features.assign(target=d.data.targets.iloc[:, 0].values).to_csv(path, index=False)
    df = pd.read_csv(path)
    y = df.pop("target").astype(int)
    return df, y, [], "CDC Diabetes Health Indicators, BRFSS survey (UCI #891)"


def hcv():
    path = DATA / "hcv.csv"
    if not path.exists():
        from ucimlrepo import fetch_ucirepo

        d = fetch_ucirepo(id=571)
        d.data.features.assign(Category=d.data.targets.iloc[:, 0].values).to_csv(path, index=False)
    df = pd.read_csv(path)
    cat = df.pop("Category").astype(str)
    keep = ~cat.str.startswith("0s")  # 'suspect blood donor' has no reliable label
    df, cat = df[keep].reset_index(drop=True), cat[keep].reset_index(drop=True)
    y = (~cat.str.startswith("0")).astype(int)  # hepatitis, fibrosis or cirrhosis vs healthy blood donor
    df["male"] = (df.pop("Sex").astype(str).str.lower().str.startswith("m")).astype(int)
    return df, y, [], "HCV data: liver disease vs blood donor (UCI #571, CC BY 4.0)"


NH_FILES = ["DEMO_J", "BMX_J", "BPX_J", "GHB_J", "GLU_J", "BIOPRO_J", "TCHOL_J", "HDL_J", "ALB_CR_J", "DIQ_J", "MCQ_J", "SMQ_J", "BPQ_J"]


def _nhanes() -> pd.DataFrame:
    NH.mkdir(parents=True, exist_ok=True)
    frames = []
    for f in NH_FILES:
        p = NH / f"{f}.xpt"
        if not p.exists():
            url = f"https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/{f}.xpt"
            p.write_bytes(urllib.request.urlopen(url, timeout=120).read())
        frames.append(pd.read_sas(p, format="xport").set_index("SEQN"))
    df = frames[0].join(frames[1:], how="left")
    df = df[df["RIDAGEYR"] >= 20].copy()
    out = pd.DataFrame(index=df.index)
    out["age"] = df["RIDAGEYR"]
    out["male"] = (df["RIAGENDR"] == 1).astype(int)
    out["race"] = df["RIDRETH3"].astype("Int64").astype(str)
    out["bmi"], out["waist"] = df["BMXBMI"], df["BMXWAIST"]
    out["sbp"] = df[["BPXSY1", "BPXSY2", "BPXSY3"]].mean(axis=1)
    out["dbp"] = df[["BPXDI1", "BPXDI2", "BPXDI3"]].mean(axis=1).replace(0, np.nan)
    out["bp_meds"] = (df["BPQ050A"] == 1).astype(float).where(df["BPQ050A"].isin([1, 2]), 0.0)
    out["smoker_now"] = df["SMQ040"].isin([1, 2]).astype(int)
    out["total_chol"], out["hdl"] = df["LBXTC"], df["LBDHDD"]
    out["triglycerides"] = df["LBXSTR"]
    out["alt"], out["ast"], out["ggt"], out["albumin"] = df["LBXSATSI"], df["LBXSASSI"], df["LBXSGTSI"], df["LBXSAL"]
    out["uric_acid"] = df["LBXSUA"]
    out["hba1c"], out["fpg"], out["creat"] = df["LBXGH"], df["LBXGLU"], df["LBXSCR"]
    out["acr"] = df["URDACT"]
    out["dm_told"] = (df["DIQ010"] == 1).astype(int)
    k, a = np.where(out.male == 1, 0.9, 0.7), np.where(out.male == 1, -0.302, -0.241)
    r = out["creat"] / k
    out["egfr"] = 142 * np.minimum(r, 1) ** a * np.maximum(r, 1) ** -1.2 * 0.9938 ** out["age"] * np.where(out.male == 1, 1, 1.012)
    cvd_cols = ["MCQ160B", "MCQ160C", "MCQ160D", "MCQ160E", "MCQ160F"]
    out["cvd"] = (df[cvd_cols] == 1).any(axis=1).astype(int)
    out["cvd_known"] = df[cvd_cols].isin([1, 2]).all(axis=1)
    return out


def nhanes_diabetes():
    d = _nhanes()
    d = d[d["hba1c"].notna()]
    y = ((d["dm_told"] == 1) | (d["hba1c"] >= 6.5) | (d["fpg"] >= 126)).astype(int)
    X = d[["age", "male", "race", "bmi", "waist", "sbp", "dbp", "bp_meds", "smoker_now", "total_chol", "hdl", "triglycerides",
           "alt", "ast", "ggt", "albumin", "uric_acid"]]
    return X.reset_index(drop=True), y.reset_index(drop=True), ["race"], "NHANES 2017-18: diabetes, screening WITHOUT glucose/HbA1c (adults 20+)"


def nhanes_ckd():
    d = _nhanes()
    d = d[d["creat"].notna() & d["acr"].notna()]
    y = ((d["egfr"] < 60) | (d["acr"] >= 30)).astype(int)
    X = d[["age", "male", "race", "bmi", "waist", "sbp", "dbp", "bp_meds", "smoker_now", "total_chol", "hdl", "hba1c", "dm_told",
           "alt", "ast", "albumin", "uric_acid"]]
    return X.reset_index(drop=True), y.reset_index(drop=True), ["race"], "NHANES 2017-18: CKD, screening WITHOUT creatinine/urine albumin (adults 20+)"


def nhanes_cvd():
    d = _nhanes()
    d = d[d["cvd_known"]]
    y = d["cvd"].astype(int)
    X = d[["age", "male", "race", "bmi", "waist", "sbp", "dbp", "bp_meds", "smoker_now", "total_chol", "hdl", "hba1c", "dm_told",
           "egfr", "albumin", "uric_acid"]]
    return X.reset_index(drop=True), y.reset_index(drop=True), ["race"], "NHANES 2017-18: ever told heart failure/CHD/angina/MI/stroke (cross-sectional)"


DATASETS = {"cardio70k": cardio70k, "cdc_diabetes": cdc_diabetes, "hcv": hcv,
            "nhanes_diabetes": nhanes_diabetes, "nhanes_ckd": nhanes_ckd, "nhanes_cvd": nhanes_cvd}


def models(n):
    big = n > 20000
    return {
        "Majority baseline": lambda: DummyClassifier(strategy="prior"),
        "Logistic regression": lambda: LogisticRegression(C=1.0, max_iter=3000),
        "Random forest": lambda: RandomForestClassifier(n_estimators=200 if big else 400, min_samples_leaf=20 if big else 3,
                                                        max_samples=0.3 if big else None, random_state=SEED, n_jobs=-1),
        "XGBoost": lambda: XGBClassifier(n_estimators=400, max_depth=4 if big else 3, learning_rate=0.05, subsample=0.9,
                                         colsample_bytree=0.9, eval_metric="logloss", random_state=SEED, n_jobs=-1),
        "LightGBM": lambda: LGBMClassifier(n_estimators=400, num_leaves=31 if big else 15, learning_rate=0.05,
                                           min_child_samples=50 if big else 10, subsample=0.9, subsample_freq=1,
                                           colsample_bytree=0.9, random_state=SEED, verbose=-1, n_jobs=-1),
    }


def evaluate(X, y, cats):
    y = y.values
    repeats = 1 if len(y) > 20000 else 5
    out = {}
    for name, make in models(len(y)).items():
        per = {k: [] for k in ("auroc", "accuracy", "balanced_accuracy", "brier", "ece")}
        for r in range(repeats):
            oof = np.zeros(len(y))
            for tr, te in StratifiedKFold(5, shuffle=True, random_state=SEED + r).split(X, y):
                pipe = Pipeline([("pre", B.preprocess(X, cats)), ("clf", make())]).fit(X.iloc[tr], y[tr])
                oof[te] = pipe.predict_proba(X.iloc[te])[:, 1]
            per["auroc"].append(0.5 if name == "Majority baseline" else roc_auc_score(y, oof))
            per["accuracy"].append(accuracy_score(y, oof >= 0.5))
            per["balanced_accuracy"].append(balanced_accuracy_score(y, oof >= 0.5))
            per["brier"].append(brier_score_loss(y, oof))
            per["ece"].append(B.ece(y, oof))
        out[name] = {k: float(np.mean(v)) for k, v in per.items()} | {"auroc_sd": float(np.std(per["auroc"]))}
    return out


def main() -> int:
    only = sys.argv[1:] or list(DATASETS)
    results_path = DATA / "benchmark_more_results.json"
    results = json.loads(results_path.read_text()) if results_path.exists() else {}
    for key in only:
        X, y, cats, label = DATASETS[key]()
        dup = X.assign(_y=y.values).duplicated()
        X, y = X[~dup].reset_index(drop=True), y[~dup].reset_index(drop=True)
        print(f"\n=== {label}\n    n={len(y):,}  outcome rate {y.mean():.1%}  inputs {X.shape[1]}  duplicates removed {int(dup.sum()):,}", flush=True)
        res = evaluate(X, y, cats)
        for name, m in res.items():
            print(f"  {name:20} AUROC {m['auroc']:.3f}±{m['auroc_sd']:.3f}  acc {m['accuracy']:.3f}  bal.acc {m['balanced_accuracy']:.3f}  "
                  f"Brier {m['brier']:.3f}  calib.err {m['ece']:.3f}", flush=True)
        results[key] = {"label": label, "n": int(len(y)), "positive_rate": float(y.mean()), "inputs": list(X.columns), "results": res}
        results_path.write_text(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
