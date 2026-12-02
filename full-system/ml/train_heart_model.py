"""SKM-1 (cardiac) for DDHT: logistic regression on the UCI Heart Disease (Cleveland) data.

Why logistic regression: in benchmark_models.py it matched or beat random forest, XGBoost and LightGBM (calibrated or
not) on this dataset: AUROC 0.904 vs 0.884-0.892, with the best calibration.

Two variants, chosen at run time by which inputs the doctor has:
  * "clinic":   age, sex, chest-pain type, resting BP, cholesterol, fasting sugar >120, resting ECG     (CV AUROC ~0.83)
  * "full":     + max heart rate, exercise angina, ST depression and slope on an exercise test,
                  vessels on fluoroscopy, thallium scan result                                            (CV AUROC ~0.90)
Outcome: >50% narrowing of a major coronary artery on angiography, in 303 patients referred for angiography at the
Cleveland Clinic (1981-1984). The probability applies to patients like that referral population.

Exports backend/app/modules/decision_support/data/heart_model.json (pure numbers, read with numpy) and its model card.
Run: cd ml && .venv/bin/python train_heart_model.py
"""

import json
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, brier_score_loss, roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline

import benchmark_models as B

warnings.filterwarnings("ignore")
OUT = Path(__file__).resolve().parent.parent / "backend" / "app" / "modules" / "decision_support" / "data"
VARIANTS = {
    "clinic": (["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg"], ["cp", "restecg"]),
    "full": (["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"],
             ["cp", "restecg", "slope", "thal"]),
}


def evaluate(X, y, cats):
    aucs, accs, briers, oof_all = [], [], [], []
    for r in range(5):
        oof = np.zeros(len(y))
        for tr, te in StratifiedKFold(5, shuffle=True, random_state=r).split(X, y):
            p = Pipeline([("pre", B.preprocess(X, cats)), ("clf", LogisticRegression(max_iter=3000))]).fit(X.iloc[tr], y[tr])
            oof[te] = p.predict_proba(X.iloc[te])[:, 1]
        aucs.append(roc_auc_score(y, oof)); accs.append(accuracy_score(y, oof >= .5)); briers.append(brier_score_loss(y, oof))
        oof_all.append(oof)
    oof = np.mean(oof_all, axis=0)
    bands = []
    for lo, hi in ((0, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.01)):
        m = (oof >= lo) & (oof < hi)
        if m.any():
            bands.append({"predicted": f"{lo:.1f}-{min(hi, 1):.1f}", "n": int(m.sum()), "mean_predicted": float(oof[m].mean()),
                          "observed_rate": float(y[m].mean())})
    return {"auroc": float(np.mean(aucs)), "auroc_sd": float(np.std(aucs)), "accuracy": float(np.mean(accs)),
            "brier": float(np.mean(briers)), "calibration_bands": bands}


def export(X, y, cats):
    """Fit on all rows and export the exact preprocessing + coefficients so numpy can reproduce predict_proba."""
    pipe = Pipeline([("pre", B.preprocess(X, cats)), ("clf", LogisticRegression(max_iter=3000))]).fit(X, y)
    ct = pipe.named_steps["pre"]
    num_pipe, nums = ct.named_transformers_["num"], [c for c in X.columns if c not in cats]
    cat_pipe = ct.named_transformers_["cat"] if cats else None
    spec = {
        "numeric": [{"name": n, "median": float(m), "mean": float(mu), "scale": float(sd)} for n, m, mu, sd in
                    zip(nums, num_pipe.named_steps["imp"].statistics_, num_pipe.named_steps["sc"].mean_, num_pipe.named_steps["sc"].scale_)],
        "categorical": [{"name": n, "mode": (float(md) if isinstance(md, (int, float, np.floating, np.integer)) else md),
                         "categories": [float(c) for c in cs]} for n, md, cs in
                        zip(cats, cat_pipe.named_steps["imp"].statistics_, cat_pipe.named_steps["oh"].categories_)] if cats else [],
        "coef": [float(c) for c in pipe.named_steps["clf"].coef_[0]], "intercept": float(pipe.named_steps["clf"].intercept_[0]),
    }
    rng = np.random.default_rng(0)
    idx = rng.choice(len(X), 12, replace=False)
    spec["fixtures"] = [{"inputs": {k: (None if pd.isna(v) else float(v)) for k, v in X.iloc[i].items()},
                         "probability": float(pipe.predict_proba(X.iloc[[i]])[0, 1])} for i in idx]
    return spec


def main() -> int:
    X_all, y_s, *_ = B.heart()
    y = y_s.values
    artifact = {"variants": {}, "outcome": "coronary artery disease: >50% narrowing of a major coronary artery on angiography"}
    card = {"name": "DDHT cardiac model (SKM-1)", "version": "1.0",
            "data": {"source": "UCI Heart Disease, Cleveland subset (UCI #45)", "license": "CC BY 4.0",
                     "population": "303 adults referred for coronary angiography, Cleveland Clinic, 1981-1984; age 29-77; 68% men",
                     "outcome_rate": float(y.mean())},
            "algorithm": "Logistic regression (median imputation, standardised numbers, one-hot categories)",
            "why_this_algorithm": "Best or tied-best AUROC and calibration in the 7-algorithm benchmark (benchmark_models.py)",
            "variants": {}, "limits": [
                "The probability applies to patients similar to a 1980s angiography referral group, not to the general population or screening.",
                "Small dataset (303 patients) from one hospital; not externally validated here.",
                "Fluoroscopy (ca) and thallium (thal) results are close to the outcome itself; the 'clinic' variant leaves them out.",
                "Dataset quirk: patients with NO chest pain who were still referred for angiography had the most disease, so "
                "'asymptomatic' raises the estimate. That reflects 1980s referral patterns, not that chest pain is protective.",
                "Decision support only: not a diagnosis, and not a reason to skip standard testing."]}
    for name, (cols, cats) in VARIANTS.items():
        X = X_all[cols]
        m = evaluate(X, y, cats)
        card["variants"][name] = {"inputs": cols, **m}
        artifact["variants"][name] = {"inputs": cols, **export(X, y, cats)}
        print(f"{name:7} AUROC {m['auroc']:.3f}±{m['auroc_sd']:.3f}  accuracy {m['accuracy']:.3f}  Brier {m['brier']:.3f}")
        for b in m["calibration_bands"]:
            print(f"        predicted {b['predicted']}: n={b['n']:3d} mean {b['mean_predicted']:.2f} observed {b['observed_rate']:.2f}")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "heart_model.json").write_text(json.dumps(artifact, indent=1))
    (OUT / "heart_model_card.json").write_text(json.dumps(card, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
