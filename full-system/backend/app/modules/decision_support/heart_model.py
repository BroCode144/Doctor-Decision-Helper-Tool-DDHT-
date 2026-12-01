"""SKM-1: cardiac model trained by ml/train_heart_model.py (logistic regression, UCI Cleveland data).

Pure numpy inference from the exported JSON; it reproduces scikit-learn's predict_proba exactly (see the fixtures test).
Unlike training, inference never fills in a missing input: the card asks the doctor instead.
"""

import json
import math
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).parent / "data"
LABELS = {
    "age": "Age", "sex": "Sex (male)", "cp": "Chest-pain type", "trestbps": "Resting systolic BP", "chol": "Total cholesterol",
    "fbs": "Fasting sugar above 120 mg/dL", "restecg": "Resting ECG", "thalach": "Maximum heart rate on exercise",
    "exang": "Angina on exercise", "oldpeak": "ST depression on exercise", "slope": "ST slope on exercise",
    "ca": "Vessels seen on fluoroscopy", "thal": "Thallium scan",
}
AGE_RANGE = (29, 77)  # ages present in the training data


@lru_cache(maxsize=1)
def artifact() -> dict:
    return json.loads((DATA / "heart_model.json").read_text())


@lru_cache(maxsize=1)
def card() -> dict:
    return json.loads((DATA / "heart_model_card.json").read_text())


def predict(variant: str, values: dict, *, impute: bool = False) -> tuple[float, list[dict]]:
    """Probability (0-1) and each input's contribution to the log-odds (relative to an average patient)."""
    spec = artifact()["variants"][variant]
    x, groups = [], []
    for f in spec["numeric"]:
        v = values.get(f["name"])
        if v is None:
            if not impute:
                raise ValueError(f"missing input: {f['name']}")
            v = f["median"]
        x.append((float(v) - f["mean"]) / f["scale"])
        groups.append(f["name"])
    for f in spec["categorical"]:
        v = values.get(f["name"])
        if v is None:
            if not impute:
                raise ValueError(f"missing input: {f['name']}")
            v = f["mode"]
        for c in f["categories"]:
            x.append(1.0 if float(v) == c else 0.0)
            groups.append(f["name"])
    z = sum(c * xi for c, xi in zip(spec["coef"], x)) + spec["intercept"]
    prob = 1 / (1 + math.exp(-z))
    contrib: dict[str, float] = {}
    for g, c, xi in zip(groups, spec["coef"], x):
        contrib[g] = contrib.get(g, 0.0) + c * xi
    drivers = sorted(({"input": k, "label": LABELS.get(k, k), "effect": round(v, 3)} for k, v in contrib.items()),
                     key=lambda d: -abs(d["effect"]))
    return prob, drivers
