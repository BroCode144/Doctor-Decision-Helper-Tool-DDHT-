"""Benchmark of the organ-specific tabular models in the DDHT pipeline diagram (SKM-1, 2a, 2b, 3).

Same protocol for every dataset and algorithm, so the numbers are comparable:
  * exact duplicate rows removed (they would leak between folds)
  * repeated stratified 5-fold cross-validation, 5 repeats = 25 fits per model; every metric is computed on
    out-of-fold predictions only (the model never scores a row it was trained on)
  * pre-processing (imputation, scaling, one-hot) is fitted inside each fold
  * compared with the majority-class baseline
  * "Calibrated" = the same model wrapped in CalibratedClassifierCV (sigmoid, 3 inner folds), as in the diagram

Datasets: UCI Heart Disease (Cleveland, #45), UCI ILPD (#225), Pima Indians Diabetes (OpenML "diabetes"),
UCI Chronic Kidney Disease (#336, run twice: all features, and without the features that define CKD).

Run:  cd ml && .venv/bin/python benchmark_models.py      (writes data/benchmark_results.json and data/llm_eval_*.json)
"""

import json
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBClassifier

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
SEED, REPEATS, FOLDS = 0, 5, 5


# ---------------------------------------------------------------------------------------------------------
# Datasets
# ---------------------------------------------------------------------------------------------------------
def _uci(uci_id: int, name: str) -> pd.DataFrame:
    path = DATA / f"{name}.csv"
    if not path.exists():
        from ucimlrepo import fetch_ucirepo

        d = fetch_ucirepo(id=uci_id)
        DATA.mkdir(exist_ok=True)
        d.data.features.assign(target=d.data.targets.iloc[:, 0].values).to_csv(path, index=False)
    return pd.read_csv(path)


def heart():
    df = _uci(45, "heart_cleveland")
    y = (df.pop("target") > 0).astype(int)  # num 1-4 = >50% narrowing of a major coronary artery on angiography
    cats = ["cp", "restecg", "slope", "thal"]
    return df, y, cats, "UCI Heart Disease (Cleveland)", "coronary artery disease on angiography (>50% narrowing)"


def liver():
    df = pd.read_csv(DATA / "ilpd.csv")
    y = (df.pop("Selector") == 1).astype(int)
    df["Gender"] = (df["Gender"].str.lower() == "male").astype(int)
    return df, y, [], "UCI ILPD (Indian Liver Patient Dataset)", "liver disease (per the dataset's label)"


def diabetes():
    path = DATA / "pima.csv"
    if not path.exists():
        from sklearn.datasets import fetch_openml

        d = fetch_openml("diabetes", version=1, as_frame=True)
        d.frame.to_csv(path, index=False)
    df = pd.read_csv(path)
    y = (df.pop("class") == "tested_positive").astype(int)
    for c in ("plas", "pres", "skin", "insu", "mass"):  # zero = not measured (biologically impossible values)
        df.loc[df[c] == 0, c] = np.nan
    return df, y, [], "Pima Indians Diabetes (OpenML)", "diabetes within 5 years (Pima women, 21+)"


def kidney(drop_definitional: bool):
    df = _uci(336, "ckd")
    y = df.pop("target").astype(str).str.strip().eq("ckd").astype(int)
    cats = ["rbc", "pc", "pcc", "ba", "htn", "dm", "cad", "appet", "pe", "ane"]
    for c in cats:
        df[c] = df[c].astype(str).str.strip().replace({"nan": np.nan, "?": np.nan})
    if drop_definitional:
        # CKD is defined by kidney function and urine albumin: keeping these lets a model read the answer off them
        df = df.drop(columns=["sc", "bu", "al", "sg"])
    label = "UCI Chronic Kidney Disease" + (" - without creatinine, urea, albumin, specific gravity" if drop_definitional else " - all features")
    return df, y, cats, label, "chronic kidney disease"


DATASETS = {"heart": heart, "liver": liver, "diabetes": diabetes,
            "kidney_all": lambda: kidney(False), "kidney_leak_controlled": lambda: kidney(True)}


# ---------------------------------------------------------------------------------------------------------
# Models (moderate, untuned settings; the same for every dataset)
# ---------------------------------------------------------------------------------------------------------
def preprocess(X: pd.DataFrame, cats: list[str]):
    nums = [c for c in X.columns if c not in cats]
    return ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), nums),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")), ("oh", OneHotEncoder(handle_unknown="ignore"))]), cats),
    ])


def models():
    xgb = lambda: XGBClassifier(n_estimators=300, max_depth=3, learning_rate=0.05, subsample=0.9, colsample_bytree=0.9,  # noqa: E731
                                eval_metric="logloss", random_state=SEED, n_jobs=1)
    lgbm = lambda: LGBMClassifier(n_estimators=300, num_leaves=15, learning_rate=0.05, min_child_samples=10,  # noqa: E731
                                  subsample=0.9, subsample_freq=1, colsample_bytree=0.9, random_state=SEED, verbose=-1, n_jobs=1)
    return {
        "Majority baseline": lambda: DummyClassifier(strategy="prior"),
        "Logistic regression": lambda: LogisticRegression(C=1.0, max_iter=3000),
        "Random forest": lambda: RandomForestClassifier(n_estimators=400, min_samples_leaf=3, random_state=SEED, n_jobs=1),
        "XGBoost": xgb,
        "LightGBM": lgbm,
        "Calibrated XGBoost": lambda: CalibratedClassifierCV(xgb(), method="sigmoid", cv=3),
        "Calibrated LightGBM": lambda: CalibratedClassifierCV(lgbm(), method="sigmoid", cv=3),
    }


def ece(y, p, bins=10):
    e = 0.0
    for lo in np.linspace(0, 1, bins, endpoint=False):
        m = (p > lo) & (p <= lo + 1 / bins) if lo else (p >= 0) & (p <= 1 / bins)
        if m.any():
            e += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(e)


def evaluate(X, y, cats):
    out, oof_first = {}, {}
    y = y.values
    for name, make in models().items():
        per = {k: [] for k in ("auroc", "accuracy", "balanced_accuracy", "brier", "ece")}
        for r in range(REPEATS):
            oof = np.zeros(len(y))
            for tr, te in StratifiedKFold(FOLDS, shuffle=True, random_state=SEED + r).split(X, y):
                pipe = Pipeline([("pre", preprocess(X, cats)), ("clf", make())])
                pipe.fit(X.iloc[tr], y[tr])
                oof[te] = pipe.predict_proba(X.iloc[te])[:, 1]
            if r == 0:
                oof_first[name] = oof
            per["auroc"].append(roc_auc_score(y, oof) if name != "Majority baseline" else 0.5)
            per["accuracy"].append(accuracy_score(y, oof >= 0.5))
            per["balanced_accuracy"].append(balanced_accuracy_score(y, oof >= 0.5))
            per["brier"].append(brier_score_loss(y, oof))
            per["ece"].append(ece(y, oof))
        out[name] = {k: {"mean": float(np.mean(v)), "sd": float(np.std(v))} for k, v in per.items()}
    return out, oof_first


def main() -> int:
    results = {}
    for key, loader in DATASETS.items():
        X, y, cats, label, outcome = loader()
        dup = X.assign(_y=y.values).duplicated()
        X, y = X[~dup].reset_index(drop=True), y[~dup].reset_index(drop=True)
        print(f"\n=== {label}  (n={len(y)}, outcome rate {y.mean():.1%}, {X.shape[1]} inputs; duplicates removed {int(dup.sum())}) ===")
        res, oof = evaluate(X, y, cats)
        for name, m in res.items():
            print(f"  {name:22} AUROC {m['auroc']['mean']:.3f}±{m['auroc']['sd']:.3f}  acc {m['accuracy']['mean']:.3f}  "
                  f"bal.acc {m['balanced_accuracy']['mean']:.3f}  Brier {m['brier']['mean']:.3f}  calib.err {m['ece']['mean']:.3f}")
        best = max((n for n in res if n != "Majority baseline"), key=lambda n: res[n]["auroc"]["mean"])
        results[key] = {"label": label, "outcome": outcome, "n": int(len(y)), "positive_rate": float(y.mean()),
                        "inputs": list(X.columns), "results": res, "best_by_auroc": best}
        # a fixed, stratified sample of 40 rows for the LLM comparison (with the out-of-fold model predictions for them)
        rng = np.random.default_rng(SEED)
        pos, neg = np.where(y == 1)[0], np.where(y == 0)[0]
        k_pos = int(round(40 * y.mean()))
        idx = np.concatenate([rng.choice(pos, k_pos, replace=False), rng.choice(neg, 40 - k_pos, replace=False)])
        rows = X.iloc[idx].replace({np.nan: None}).to_dict(orient="records")
        (DATA / f"llm_eval_{key}.json").write_text(json.dumps({
            "label": label, "outcome": outcome, "rows": rows, "y": y.iloc[idx].tolist(),
            "model_oof": {n: [float(v) for v in oof[n][idx]] for n in oof if n != "Majority baseline"}}, default=str, indent=1))
    (DATA / "benchmark_results.json").write_text(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
