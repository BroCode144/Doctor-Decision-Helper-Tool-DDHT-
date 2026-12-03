"""Extra tests for the booking questions (booking/questionnaire.py).

Written after mutation testing showed that the existing tests checked that questions were asked and answers
saved, but not the exact wording, options, labels and summaries the doctor and the AI read.
These are plain unit tests (no database), so they are fast.
"""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace as NS

import pytest

from app.core.errors import AppError
from app.modules.booking import cities
from app.modules.booking import questionnaire as qn
from app.modules.booking.intake import RED_FLAGS

YNU = [{"value": "yes", "label": "Yes"}, {"value": "no", "label": "No"}, {"value": "unsure", "label": "Not sure"}]
YN = YNU[:2]


def P(gender):
    return NS(gender=gender)


def A(**kw):
    base = dict(id=7, appointment_id="A9", created_at=datetime.now(timezone.utc), duration="1_3_days",
                severity="moderate", red_flags=None, smoking="never", diabetes="no", bp_medicine="no",
                chest_pain="no", cp_central=None, cp_exertion=None, cp_rest_relief=None, pregnant=None, sex=None,
                city=None, travel="no", travel_city=None)
    base.update(kw)
    return NS(**base)


# ---- who gets the pregnancy / sex questions -------------------------------------------------------------

@pytest.mark.parametrize("g,preg,sex", [
    ("female", True, False), ("Female ", True, False), ("f", True, False), (" F", True, False),
    ("male", False, False), ("M", False, False), ("m ", False, False),
    ("", False, True), (None, False, True), ("other", False, True), ("XXXX", False, True),
])
def test_gender_helpers(g, preg, sex):
    assert qn._needs_pregnancy(P(g)) is preg
    assert qn._needs_sex(P(g)) is sex


# ---- the exact question list ----------------------------------------------------------------------------

BASE = [
    {"id": "duration", "label": "How long have you had this?", "options": [
        {"value": "today", "label": "Started today"}, {"value": "1_3_days", "label": "1-3 days"},
        {"value": "4_7_days", "label": "4-7 days"}, {"value": "1_4_weeks", "label": "1-4 weeks"},
        {"value": "over_month", "label": "More than a month"},
        {"value": "checkup", "label": "No new problem (check-up or follow-up)"}]},
    {"id": "severity", "label": "How bad is it?", "options": [
        {"value": "mild", "label": "Mild: I can do my usual work"},
        {"value": "moderate", "label": "Moderate: it stops some of my work"},
        {"value": "severe", "label": "Severe: I can't do my usual work"}], "skip_if": {"duration": "checkup"}},
    {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [
        {"value": "now", "label": "Yes, I smoke now"}, {"value": "former", "label": "I used to, but stopped"},
        {"value": "never", "label": "Never"}]},
    {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
    {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
    {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
    {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?",
     "options": YNU, "only_if": {"chest_pain": "yes"}},
    {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?",
     "options": YNU, "only_if": {"chest_pain": "yes"}},
    {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?",
     "options": YNU, "only_if": {"chest_pain": "yes"}},
    {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
    {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
    {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
     "only_if": {"travel": "yes"}},
]


def test_questions_for_a_man_exactly():
    out = qn.questions(P("male"))
    assert out["questions"] == BASE
    assert out["red_flags"] == [{"code": k, "label": v} for k, v in RED_FLAGS.items()]
    assert out["nearest_max_km"] == cities.NEAREST_MAX_KM
    assert set(out) == {"questions", "red_flags", "nearest_max_km"}


def test_questions_for_a_woman_add_pregnancy():
    qs = qn.questions(P("female"))["questions"]
    assert qs == BASE + [{"id": "pregnant", "label": "Are you pregnant?", "options": YNU}]


def test_questions_when_sex_unknown():
    qs = qn.questions(P(None))["questions"]
    assert qs == BASE + [
        {"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
         "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]},
        {"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}},
    ]


# ---- validate -----------------------------------------------------------------------------------------

def _good(**kw):
    b = dict(duration="today", severity="mild", smoking="never", diabetes="no", bp_medicine="no", chest_pain="no",
             city=cities.OTHER, travel="no", red_flags=[])
    b.update(kw)
    return b


def test_validate_keeps_only_answers_that_apply():
    out = qn.validate(P("male"), _good(cp_central="yes", travel_city="X", red_flags=[next(iter(RED_FLAGS))] * 2))
    assert "cp_central" not in out and "travel_city" not in out
    assert out["red_flags"] == [next(iter(RED_FLAGS))]  # duplicates removed
    assert out["duration"] == "today" and out["severity"] == "mild"


def test_validate_checkup_skips_severity():
    out = qn.validate(P("male"), _good(duration="checkup", severity=None))
    assert "severity" not in out


def test_validate_names_every_missing_answer():
    with pytest.raises(AppError) as e:
        qn.validate(P("male"), _good(smoking="maybe", red_flags="none"))
    assert e.value.status_code == 422
    assert e.value.code == "QUESTIONS_INCOMPLETE"
    assert e.value.message == ("Please answer: Do you smoke (cigarettes, bidis, hookah)?; "
                               "Warning signs (tick any, or 'None of these')")


def test_validate_rejects_unknown_red_flag():
    with pytest.raises(AppError) as e:
        qn.validate(P("male"), _good(red_flags=["not_a_flag"]))
    assert e.value.message == "Please answer: Warning signs (tick any, or 'None of these')"


def test_applies_rules():
    assert qn._applies({"only_if": {"chest_pain": "yes"}}, {"chest_pain": "yes"}) is True
    assert qn._applies({"only_if": {"chest_pain": "yes"}}, {"chest_pain": "no"}) is False
    assert qn._applies({"skip_if": {"duration": "checkup"}}, {"duration": "checkup"}) is False
    assert qn._applies({"skip_if": {"duration": "checkup"}}, {"duration": "today"}) is True
    assert qn._applies({}, {}) is True


# ---- save ---------------------------------------------------------------------------------------------

def test_save_copies_every_answer():
    added = []
    db = NS(add=added.append)
    ans = dict(duration="today", severity="mild", red_flags=["a", "b"], smoking="now", diabetes="yes",
               bp_medicine="unsure", chest_pain="yes", cp_central="yes", cp_exertion="no", cp_rest_relief="unsure",
               pregnant="no", sex="female", city="Pune", travel="yes", travel_city="Goa")
    row = qn.save(db, "P001", "A1", ans)
    assert added == [row]
    got = {k: getattr(row, k) for k in ["patient_id", "appointment_id", "duration", "severity", "red_flags", "smoking",
                                         "diabetes", "bp_medicine", "chest_pain", "cp_central", "cp_exertion",
                                         "cp_rest_relief", "pregnant", "sex", "city", "travel", "travel_city"]}
    assert got == dict(patient_id="P001", appointment_id="A1", duration="today", severity="mild", red_flags="a,b",
                       smoking="now", diabetes="yes", bp_medicine="unsure", chest_pain="yes", cp_central="yes",
                       cp_exertion="no", cp_rest_relief="unsure", pregnant="no", sex="female", city="Pune",
                       travel="yes", travel_city="Goa")
    row2 = qn.save(db, "P001", "A2", dict(duration="today", red_flags=[], smoking="never", diabetes="no",
                                          bp_medicine="no", chest_pain="no"))
    assert row2.red_flags is None and row2.severity is None and row2.city is None


# ---- chest-pain type ----------------------------------------------------------------------------------

@pytest.mark.parametrize("c,e,r,t,n", [
    ("yes", "yes", "yes", 1, 3), ("yes", "yes", "no", 2, 2), ("no", "yes", "yes", 2, 2),
    ("yes", "no", "no", 3, 1), ("no", "no", "no", 3, 0),
])
def test_chest_pain_type(c, e, r, t, n):
    got = qn.chest_pain_type(A(chest_pain="yes", cp_central=c, cp_exertion=e, cp_rest_relief=r))
    assert got == (t, f"central pressure-like: {c}, brought on by effort or stress: {e}, eased by rest: {r} "
                      f"({n} of 3 features)")


def test_chest_pain_type_no_pain_and_unsure():
    assert qn.chest_pain_type(A(chest_pain="no")) == (4, "no chest pain in the last month")
    assert qn.chest_pain_type(A(chest_pain="yes", cp_central="yes", cp_exertion="unsure", cp_rest_relief="yes")) == (
        None, "the patient was not sure about some chest-pain questions")


# ---- time windows -------------------------------------------------------------------------------------

def test_created_handles_dates_without_time_zone():
    naive = datetime(2026, 1, 1, 10, 0)
    got = qn._created(A(created_at=naive))
    assert got.tzinfo is not None and got.replace(tzinfo=None) == naive
    aware = datetime(2026, 1, 1, 10, 0, tzinfo=timezone(timedelta(hours=5, minutes=30)))
    assert qn._created(A(created_at=aware)) is aware


def test_recent_for_chest_pain_window():
    now = datetime.now(timezone.utc)
    assert qn.is_recent_for_chest_pain(A(created_at=now - timedelta(days=89))) is True
    assert qn.is_recent_for_chest_pain(A(created_at=now - timedelta(days=91))) is False
    assert qn.is_recent_for_chest_pain(A(created_at=(now - timedelta(days=10)).replace(tzinfo=None))) is True


def test_places():
    now = datetime.now(timezone.utc)
    assert qn.places(None) == []
    assert qn.places(A(city=cities.OTHER)) == []
    a = A(city="Pune", travel="yes", travel_city="Goa", created_at=now - timedelta(days=5))
    assert qn.places(a) == [("Pune", "where the patient lives"),
                            ("Goa", "the patient travelled there in the 3 weeks before booking")]
    assert qn.places(A(city="Pune", travel="yes", travel_city="Goa", created_at=now - timedelta(days=31))) == [
        ("Pune", "where the patient lives")]
    assert qn.places(A(travel="yes", travel_city=cities.OTHER)) == []
    assert qn.places(A(travel="no", travel_city="Goa")) == []


# ---- labels, serialize, summary -----------------------------------------------------------------------

def test_label():
    assert qn.label("duration", None) is None
    assert qn.label("duration", "1_4_weeks") == "1-4 weeks"
    assert qn.label("duration", "weird") == "weird"
    assert qn.label("severity", "mild") == "mild"
    assert qn.label("smoking", "now") == "smokes now"
    assert qn.label("smoking", "former") == "stopped smoking"
    assert qn.label("smoking", "never") == "never smoked"
    assert qn.label("smoking", "odd") == "odd"
    assert qn.label("diabetes", "yes") == "yes"
    assert qn.label("diabetes", "no") == "no"
    assert qn.label("diabetes", "unsure") == "not sure"
    assert qn.label("diabetes", "odd") == "odd"
    assert qn._place(cities.OTHER) == "not in the list"
    assert qn._place("Pune") == "Pune"


def test_serialize_full():
    a = A(duration="1_4_weeks", severity="severe", smoking="former", diabetes="unsure", bp_medicine="yes",
          chest_pain="yes", cp_central="yes", cp_exertion="yes", cp_rest_relief="no", pregnant="no", sex="female",
          city="Pune", travel="yes", travel_city=cities.OTHER, red_flags=f"{next(iter(RED_FLAGS))},unknown_code")
    out = qn.serialize(a)
    assert out["id"] == 7 and out["appointment_id"] == "A9"
    assert out["created_at"] == qn._utc(a.created_at)
    assert out["items"] == [
        {"label": "How long", "value": "1-4 weeks"},
        {"label": "How bad", "value": "severe"},
        {"label": "Smoking", "value": "stopped smoking"},
        {"label": "Told they have diabetes", "value": "not sure"},
        {"label": "Takes blood-pressure medicine", "value": "yes"},
        {"label": "Chest pain in the last month", "value": "yes"},
        {"label": "Chest pain: central, pressure-like", "value": "yes"},
        {"label": "Chest pain: brought on by effort or stress", "value": "yes"},
        {"label": "Chest pain: eased by rest", "value": "no"},
        {"label": "Pregnant", "value": "no"},
        {"label": "Sex", "value": "female"},
        {"label": "Lives in", "value": "Pune"},
        {"label": "Travelled in the 3 weeks before booking", "value": "yes"},
        {"label": "Travelled to", "value": "not in the list"},
    ]
    assert out["chest_pain_type"] == {"value": 2, "label": "Atypical angina",
                                      "why": qn.chest_pain_type(a)[1]}
    k = next(iter(RED_FLAGS))
    assert out["red_flags"] == [{"code": k, "label": RED_FLAGS[k]}, {"code": "unknown_code", "label": "unknown_code"}]


def test_serialize_minimal_drops_empty_rows():
    out = qn.serialize(A(chest_pain="yes", cp_central="unsure", cp_exertion="yes", cp_rest_relief="yes",
                         severity=None, travel=None))
    assert [i["label"] for i in out["items"]] == [
        "How long", "Smoking", "Told they have diabetes", "Takes blood-pressure medicine",
        "Chest pain in the last month", "Chest pain: central, pressure-like",
        "Chest pain: brought on by effort or stress", "Chest pain: eased by rest"]
    assert out["chest_pain_type"] is None
    assert out["red_flags"] == []
    assert qn.serialize(A())["chest_pain_type"] == {"value": 4, "label": "No chest pain",
                                                     "why": "no chest pain in the last month"}


def test_summary_full_and_minimal():
    a = A(smoking="now", diabetes="yes", bp_medicine="unsure", chest_pain="yes", cp_central="yes", cp_exertion="no",
          cp_rest_relief="no", pregnant="unsure", city=cities.OTHER, travel="yes", travel_city="Goa")
    assert qn.summary(a) == (
        "Patient's answers when booking: smokes now; told they have diabetes: yes; "
        "takes blood-pressure medicine: not sure; chest pain in the last month: yes; "
        "chest pain details: central pressure-like: yes, brought on by effort or stress: no, eased by rest: no "
        "(1 of 3 features); pregnant: not sure; lives in: not in the list; "
        "travelled in the 3 weeks before booking, to: Goa")
    assert qn.summary(A()) == (
        "Patient's answers when booking: never smoked; told they have diabetes: no; "
        "takes blood-pressure medicine: no; chest pain in the last month: no; no travel in the 3 weeks before booking")
    assert qn.summary(A(travel=None, city="Pune")) == (
        "Patient's answers when booking: never smoked; told they have diabetes: no; "
        "takes blood-pressure medicine: no; chest pain in the last month: no; lives in: Pune")
