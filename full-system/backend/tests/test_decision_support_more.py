"""Unit tests (white box) for decision support: lab reading, scores, the heart model, medicine safety,
the facts given to the AI, and the analysis when patient details are missing.

Files under test: app/modules/decision_support/*.py (Sriram).
"""

from datetime import date

import pytest

from app.db.session import SessionLocal
from app.models import Diagnosis, Patient
from app.modules.ai.llm import LLMUnavailableError
from app.modules.decision_support import conditions, explain, heart_model, labs, medsafety, scores
from app.modules.decision_support.scores import NotApplicable


def analyze(client, headers, pid="P001", **body):
    r = client.post(f"/decision-support/patients/{pid}/analyze", headers=headers, json=body)
    assert r.status_code == 200, r.text
    return r.json()


def by_id(result):
    return {s["id"]: s for s in result["scores"]}


def missing(score):
    return {m["name"] for m in score["missing"]}


# --- labs.py: reading values from report text ---------------------------------------------------------
def test_text_that_is_not_a_number_is_ignored():
    assert labs._num("not-a-number") is None
    assert labs._num("1,250") == 1250


@pytest.mark.parametrize("value, low, high, word, flag", [
    (5, None, None, "Critical high", "CRITICAL"),
    (3, 4, 10, None, "LOW"),
    (12, 4, 10, None, "HIGH"),
    (7, 4, 10, None, None),
])
def test_flag_comes_from_report_word_or_range(value, low, high, word, flag):
    assert labs._flag(value, low, high, word)[0] == flag


def test_impossible_report_date_falls_back():
    assert labs.report_date("Report date: 2026-13-45", date(2026, 1, 1)) == date(2026, 1, 1)


def test_line_with_unreadable_value_is_skipped():
    # layout B (one cell per line) with a value that only looks like a number
    vals = labs.parse_report("Hemoglobin\n13.1\ng/dL\n13 - 17", document_id="D", document_title="CBC")
    assert [v.value for v in vals] == [13.1]
    assert labs.parse_report("", document_id="D", document_title="x") == []


@pytest.mark.parametrize("key, value, unit, expected, converted", [
    ("triglycerides", 1.7, "mmol/L", 150.57, True),
    ("platelets", 240, "10^3/uL", 240, False),
])
def test_unit_conversion_for_remaining_tests(key, value, unit, expected, converted):
    v, c = labs.to_canonical(key, value, unit)
    assert round(v, 2) == expected and c is converted


def test_platelets_in_unknown_small_unit_are_kept():
    assert labs.platelets_10e9_l(240, "units") == 240


# --- scores.py --------------------------------------------------------------------------------------
def test_fib4_refuses_children():
    with pytest.raises(NotApplicable, match="adults"):
        scores.fib4(age=12, ast_u_l=30, alt_u_l=30, platelets_10e9_l=250)


def test_anaemia_needs_sex():
    with pytest.raises(NotApplicable, match="depend on sex"):
        scores.who_anaemia(hemoglobin_g_dl=12, age=30, sex="other")


# --- heart_model.py ---------------------------------------------------------------------------------
def test_heart_model_refuses_missing_inputs_unless_told_to_fill_them():
    values = {"age": 55, "sex": 1, "trestbps": 130, "chol": 240, "fbs": 0}  # chest pain type and ECG missing
    with pytest.raises(ValueError, match="missing input: cp"):
        heart_model.predict("clinic", values)
    p, parts = heart_model.predict("clinic", {}, impute=True)  # everything filled with typical values
    assert 0 < p < 1 and parts


# --- medsafety.py: the same warning is not listed twice ----------------------------------------------
def test_same_interaction_found_by_two_rules_is_listed_once():
    out = medsafety.check(["Warfarin 5 mg", "Aspirin 75 mg"])
    bleeding = [i for i in out["interactions"] if "bleeding" in i["effect"]]
    assert len(bleeding) == 1


# --- explain.py: facts given to the AI ----------------------------------------------------------------
def test_facts_include_interactions_and_duplicates():
    analysis = {"findings": [], "scores": [], "panels": [], "medication_safety": {
        "interactions": [{"severity": "caution", "drugs": ["Warfarin", "Aspirin"], "effect": "Bleeding.", "source": "Label"}],
        "duplicates": [{"drugs": ["Atorvastatin", "Rosuvastatin"], "note": "Two statins."}],
        "checked_medicines": []}}
    facts = explain.build_facts(analysis)
    assert "Medicine interaction (caution): Warfarin + Aspirin. Bleeding. Source: Label." in facts
    assert "Possible duplicate: Atorvastatin, Rosuvastatin. Two statins." in facts


# --- conditions.py: the AI's "other conditions" answer is checked strictly ----------------------------
FACTS = [{"id": "L1", "text": "LDL 131 mg/dL flagged HIGH"}]


@pytest.mark.parametrize("raw, problem", [
    ('{"conditions": [1, 2', "not JSON"),
    ('{"conditions": "none"}', "no list"),
    ('{"conditions": [{"name": "", "why": "[L1]"}]}', "item without a name"),
])
def test_bad_ai_answers_are_rejected(raw, problem):
    assert conditions.check(raw, FACTS) == (None, problem)


def test_unknown_age_is_said_plainly():
    assert conditions._age(None) == "unknown age"


def test_conditions_report_ai_unavailable(client, doctor, fake_llm, monkeypatch):
    from tests.test_decision_support import _checked_in_p001

    _checked_in_p001(client)  # symptoms recorded at check-in, so the AI would be asked

    def down(*a, **k):
        raise LLMUnavailableError("LLM_UNAVAILABLE", "The AI service is not reachable.")

    monkeypatch.setattr(fake_llm, "complete", down)
    r = client.post("/decision-support/patients/P001/conditions", headers=doctor, json={})
    assert r.status_code == 200
    assert r.json()["status"] == "unavailable"


# --- service.py: analysis when details are missing or entered by the doctor --------------------------
def test_patient_without_birth_date_sex_or_labs_gets_clear_requests(client, doctor):
    with SessionLocal() as db:
        p = db.get(Patient, "P003")
        p.date_of_birth, p.gender = None, None
        db.commit()
    sc = by_id(analyze(client, doctor, "P003"))
    assert {"dob", "sex"} <= missing(sc["egfr"]) and {"dob", "sex"} <= missing(sc["anaemia"])
    assert "dob" in missing(sc["fib4"])
    assert "hemoglobin" in missing(sc["anaemia"])
    assert "hba1c" in missing(sc["glycaemia"])


def test_sex_entered_by_doctor_is_used_when_profile_has_none(client, doctor):
    with SessionLocal() as db:
        db.get(Patient, "P003").gender = None
        db.commit()
    a = analyze(client, doctor, "P003", sex="female")
    assert a["patient"]["sex"] == "female"
    assert "sex" not in missing(by_id(a)["anaemia"])


def test_doctor_entries_override_the_records(client, doctor):
    with SessionLocal() as db:
        db.get(Patient, "P001").date_of_birth = date(date.today().year - 56, 1, 1)
        db.commit()
    s = by_id(analyze(client, doctor, group="white", smoker=False, bp_treated=False, diabetes=True,
                      systolic_bp=150))["ascvd_10y"]
    src = {i["name"]: i["source"] for i in s["inputs"]}
    assert src["systolic_bp"] == src["bp_treated"] == src["diabetes"] == "entered by doctor"
    assert s["status"] == "ok"


def test_existing_heart_disease_means_risk_equation_does_not_apply(client, doctor):
    with SessionLocal() as db:
        db.get(Patient, "P001").date_of_birth = date(date.today().year - 56, 1, 1)
        db.add(Diagnosis(id="DIA-T1", patient_id="P001", doctor_id="D001", diagnosis_date=date(2026, 5, 1),
                         condition="Old myocardial infarction", status="Active"))
        db.commit()
    s = by_id(analyze(client, doctor))["ascvd_10y"]
    assert s["status"] == "not_applicable"
    assert any("primary prevention" in w for w in s["warnings"])


def test_female_patient_shows_pregnancy_input(client, doctor2):
    s = by_id(analyze(client, doctor2, "P002", pregnant=False))["anaemia"]
    assert any(i["name"] == "pregnant" and i["source"] == "entered by doctor" for i in s["inputs"])
