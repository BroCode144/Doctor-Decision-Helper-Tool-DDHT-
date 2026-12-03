# Mutation testing report: Yash (Group 2)

**File under test:** `full-system/backend/app/modules/booking/questionnaire.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_booking_questions.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 763 | 415 | 345 | 0 | 3 | 0 | **54.6%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `questions` | 113 |
| `serialize` | 95 |
| `summary` | 37 |
| `label` | 35 |
| `chest_pain_type` | 12 |
| `save` | 11 |
| `validate` | 10 |
| `places` | 9 |
| `_needs_sex` | 7 |
| `latest` | 6 |
| `_created` | 3 |
| `_needs_pregnancy` | 3 |
| `_place` | 3 |
| `is_recent_for_chest_pain` | 1 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__created__mutmut_1` (survived)

```diff
# app.modules.booking.questionnaire.x__created__mutmut_1: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _created(a: HealthAnswers):
-    return a.created_at if a.created_at.tzinfo else a.created_at.replace(tzinfo=now_utc().tzinfo)
+    return a.created_at if (a.created_at.tzinfo) and False else a.created_at.replace(tzinfo=now_utc().tzinfo)
```

### `x__created__mutmut_2` (survived)

```diff
# app.modules.booking.questionnaire.x__created__mutmut_2: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _created(a: HealthAnswers):
-    return a.created_at if a.created_at.tzinfo else a.created_at.replace(tzinfo=now_utc().tzinfo)
+    return a.created_at if (a.created_at.tzinfo) or True else a.created_at.replace(tzinfo=now_utc().tzinfo)
```

### `x__created__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x__created__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _created(a: HealthAnswers):
-    return a.created_at if a.created_at.tzinfo else a.created_at.replace(tzinfo=now_utc().tzinfo)
+    return a.created_at if a.created_at.tzinfo else a.created_at.replace(tzinfo=None)
```

### `x__needs_pregnancy__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_pregnancy__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_pregnancy(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() in ("female", "f")
+    return (p.gender or "XXXX").strip().lower() in ("female", "f")
```

### `x__needs_pregnancy__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_pregnancy__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_pregnancy(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() in ("female", "f")
+    return (p.gender or "").strip().lower() in ("female", "XXfXX")
```

### `x__needs_pregnancy__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_pregnancy__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_pregnancy(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() in ("female", "f")
+    return (p.gender or "").strip().lower() in ("female", "F")
```

### `x__needs_sex__mutmut_11` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_11: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("female", "f", "male", "XXmXX")
```

### `x__needs_sex__mutmut_12` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_12: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("female", "f", "male", "M")
```

### `x__needs_sex__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "XXXX").strip().lower() not in ("female", "f", "male", "m")
```

### `x__needs_sex__mutmut_5` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_5: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("XXfemaleXX", "f", "male", "m")
```

### `x__needs_sex__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("FEMALE", "f", "male", "m")
```

### `x__needs_sex__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("female", "XXfXX", "male", "m")
```

### `x__needs_sex__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x__needs_sex__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _needs_sex(p: Patient) -> bool:
-    return (p.gender or "").strip().lower() not in ("female", "f", "male", "m")
+    return (p.gender or "").strip().lower() not in ("female", "F", "male", "m")
```

### `x__place__mutmut_1` (survived)

```diff
# app.modules.booking.questionnaire.x__place__mutmut_1: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _place(v: str | None) -> str | None:
-    return "not in the list" if v == cities.OTHER else v
+    return "not in the list" if (v == cities.OTHER) and False else v
```

### `x__place__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x__place__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _place(v: str | None) -> str | None:
-    return "not in the list" if v == cities.OTHER else v
+    return "XXnot in the listXX" if v == cities.OTHER else v
```

### `x__place__mutmut_4` (survived)

```diff
# app.modules.booking.questionnaire.x__place__mutmut_4: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def _place(v: str | None) -> str | None:
-    return "not in the list" if v == cities.OTHER else v
+    return "NOT IN THE LIST" if v == cities.OTHER else v
```

### `x_chest_pain_type__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
-    parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
+    parts = {"central pressure-like": a.cp_central, "XXbrought on by effort or stressXX": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
```

### `x_chest_pain_type__mutmut_11` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_11: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
-    parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
+    parts = {"central pressure-like": a.cp_central, "BROUGHT ON BY EFFORT OR STRESS": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
```

### `x_chest_pain_type__mutmut_12` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_12: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
-             "eased by rest": a.cp_rest_relief}
+             "XXeased by restXX": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
     n = sum(v == "yes" for v in parts.values())
```

### `x_chest_pain_type__mutmut_13` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_13: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
-             "eased by rest": a.cp_rest_relief}
+             "EASED BY REST": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
     n = sum(v == "yes" for v in parts.values())
```

### `x_chest_pain_type__mutmut_22` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_22: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
-        return None, "the patient was not sure about some chest-pain questions"
+        return None, "XXthe patient was not sure about some chest-pain questionsXX"
     n = sum(v == "yes" for v in parts.values())
     t = 1 if n == 3 else 2 if n == 2 else 3
     said = ", ".join(f"{k}: {v}" for k, v in parts.items())
```

### `x_chest_pain_type__mutmut_23` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_23: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
-        return None, "the patient was not sure about some chest-pain questions"
+        return None, "THE PATIENT WAS NOT SURE ABOUT SOME CHEST-PAIN QUESTIONS"
     n = sum(v == "yes" for v in parts.values())
     t = 1 if n == 3 else 2 if n == 2 else 3
     said = ", ".join(f"{k}: {v}" for k, v in parts.items())
```

### `x_chest_pain_type__mutmut_41` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_41: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,5 +8,5 @@
         return None, "the patient was not sure about some chest-pain questions"
     n = sum(v == "yes" for v in parts.values())
     t = 1 if n == 3 else 2 if n == 2 else 3
-    said = ", ".join(f"{k}: {v}" for k, v in parts.items())
+    said = None
     return t, f"{said} ({n} of 3 features)"
```

### `x_chest_pain_type__mutmut_43` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_43: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,5 +8,5 @@
         return None, "the patient was not sure about some chest-pain questions"
     n = sum(v == "yes" for v in parts.values())
     t = 1 if n == 3 else 2 if n == 2 else 3
-    said = ", ".join(f"{k}: {v}" for k, v in parts.items())
+    said = "XX, XX".join(f"{k}: {v}" for k, v in parts.items())
     return t, f"{said} ({n} of 3 features)"
```

### `x_chest_pain_type__mutmut_5` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_5: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def chest_pain_type(a: HealthAnswers) -> tuple[int | None, str]:
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
-        return 4, "no chest pain in the last month"
+        return 4, "XXno chest pain in the last monthXX"
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
```

### `x_chest_pain_type__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def chest_pain_type(a: HealthAnswers) -> tuple[int | None, str]:
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
-        return 4, "no chest pain in the last month"
+        return 4, "NO CHEST PAIN IN THE LAST MONTH"
     parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
```

### `x_chest_pain_type__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
-    parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
+    parts = {"XXcentral pressure-likeXX": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
```

### `x_chest_pain_type__mutmut_9` (survived)

```diff
# app.modules.booking.questionnaire.x_chest_pain_type__mutmut_9: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """(model value 1-4 or None, explanation)."""
     if a.chest_pain == "no":
         return 4, "no chest pain in the last month"
-    parts = {"central pressure-like": a.cp_central, "brought on by effort or stress": a.cp_exertion,
+    parts = {"CENTRAL PRESSURE-LIKE": a.cp_central, "brought on by effort or stress": a.cp_exertion,
              "eased by rest": a.cp_rest_relief}
     if any(v != "yes" and v != "no" for v in parts.values()):
         return None, "the patient was not sure about some chest-pain questions"
```

### `x_is_recent_for_chest_pain__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x_is_recent_for_chest_pain__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,2 +1,2 @@
 def is_recent_for_chest_pain(a: HealthAnswers) -> bool:
-    return now_utc() - _created(a) <= CHEST_PAIN_MAX_AGE
+    return now_utc() - _created(a) < CHEST_PAIN_MAX_AGE
```

### `x_label__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
         return None
     if field == "duration":
         return DURATIONS.get(value, value)
-    if field == "severity":
+    if field == "XXseverityXX":
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
```

### `x_label__mutmut_11` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_11: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
         return None
     if field == "duration":
         return DURATIONS.get(value, value)
-    if field == "severity":
+    if field == "SEVERITY":
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
```

### `x_label__mutmut_16` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_16: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, None)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_17` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_17: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_18` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_18: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, )
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_23` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_23: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "XXformerXX": "stopped smoking", "never": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_24` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_24: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "FORMER": "stopped smoking", "never": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_25` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_25: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "XXstopped smokingXX", "never": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_26` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_26: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "STOPPED SMOKING", "never": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_27` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_27: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "XXneverXX": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_28` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_28: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "NEVER": "never smoked"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_29` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_29: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "never": "XXnever smokedXX"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def label(field: str, value: str | None) -> str | None:
     if value is None:
         return None
-    if field == "duration":
+    if field == "XXdurationXX":
         return DURATIONS.get(value, value)
     if field == "severity":
         return value
```

### `x_label__mutmut_30` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_30: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,5 +6,5 @@
     if field == "severity":
         return value
     if field == "smoking":
-        return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
+        return {"now": "smokes now", "former": "stopped smoking", "never": "NEVER SMOKED"}.get(value, value)
     return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_31` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_31: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(None, value)
```

### `x_label__mutmut_32` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_32: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, None)
```

### `x_label__mutmut_33` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_33: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value)
```

### `x_label__mutmut_34` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_34: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, )
```

### `x_label__mutmut_35` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_35: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"XXyesXX": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_36` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_36: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"YES": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_37` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_37: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "XXyesXX", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_38` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_38: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "YES", "no": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_39` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_39: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "XXnoXX": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_4` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_4: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def label(field: str, value: str | None) -> str | None:
     if value is None:
         return None
-    if field == "duration":
+    if field == "DURATION":
         return DURATIONS.get(value, value)
     if field == "severity":
         return value
```

### `x_label__mutmut_40` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_40: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "NO": "no", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_41` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_41: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "XXnoXX", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_42` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_42: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "NO", "unsure": "not sure"}.get(value, value)
```

### `x_label__mutmut_43` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_43: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "XXunsureXX": "not sure"}.get(value, value)
```

### `x_label__mutmut_44` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_44: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "UNSURE": "not sure"}.get(value, value)
```

### `x_label__mutmut_45` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_45: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "XXnot sureXX"}.get(value, value)
```

### `x_label__mutmut_46` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_46: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,4 +7,4 @@
         return value
     if field == "smoking":
         return {"now": "smokes now", "former": "stopped smoking", "never": "never smoked"}.get(value, value)
-    return {"yes": "yes", "no": "no", "unsure": "not sure"}.get(value, value)
+    return {"yes": "yes", "no": "no", "unsure": "NOT SURE"}.get(value, value)
```

### `x_label__mutmut_5` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_5: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     if value is None:
         return None
     if field == "duration":
-        return DURATIONS.get(value, value)
+        return DURATIONS.get(None, value)
     if field == "severity":
         return value
     if field == "smoking":
```

### `x_label__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     if value is None:
         return None
     if field == "duration":
-        return DURATIONS.get(value, value)
+        return DURATIONS.get(value, None)
     if field == "severity":
         return value
     if field == "smoking":
```

### `x_label__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     if value is None:
         return None
     if field == "duration":
-        return DURATIONS.get(value, value)
+        return DURATIONS.get(value)
     if field == "severity":
         return value
     if field == "smoking":
```

### `x_label__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_label__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     if value is None:
         return None
     if field == "duration":
-        return DURATIONS.get(value, value)
+        return DURATIONS.get(value, )
     if field == "severity":
         return value
     if field == "smoking":
```

### `x_latest__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,4 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
     return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
-                                                 HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
+                                                 HealthAnswers.created_at > now_utc() - ANSWERS_MAX_AGE)
                      .order_by(HealthAnswers.created_at.desc()).limit(1))
```

### `x_latest__mutmut_12` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_12: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,4 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
     return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
                                                  HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
-                     .order_by(HealthAnswers.created_at.desc()).limit(1))
+                     .order_by(HealthAnswers.created_at.desc()).limit(2))
```

### `x_latest__mutmut_2` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_2: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,4 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
     return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
                                                  HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
-                     .order_by(HealthAnswers.created_at.desc()).limit(1))
+                     .order_by(HealthAnswers.created_at.desc()).limit(None))
```

### `x_latest__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,4 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
     return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
                                                  HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
-                     .order_by(HealthAnswers.created_at.desc()).limit(1))
+                     .order_by(None).limit(1))
```

### `x_latest__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,3 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
-    return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
-                                                 HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
+    return db.scalar(select(HealthAnswers).where(HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
                      .order_by(HealthAnswers.created_at.desc()).limit(1))
```

### `x_latest__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x_latest__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,4 +1,4 @@
 def latest(db: Session, patient_id: str) -> HealthAnswers | None:
     return db.scalar(select(HealthAnswers).where(HealthAnswers.patient_id == patient_id,
-                                                 HealthAnswers.created_at >= now_utc() - ANSWERS_MAX_AGE)
+                                                 )
                      .order_by(HealthAnswers.created_at.desc()).limit(1))
```

### `x_places__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,6 +3,6 @@
     out = []
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
-    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
+    if a and a.travel == "yes" or a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_places__mutmut_11` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_11: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,6 +3,6 @@
     out = []
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
-    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
+    if a or a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_places__mutmut_18` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_18: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,6 +3,6 @@
     out = []
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
-    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
+    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) < TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_places__mutmut_2` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_2: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def places(a: HealthAnswers | None) -> list[tuple[str, str]]:
     """(city, why) from the answers: where the patient lives, and where they travelled if the booking is recent."""
     out = []
-    if a and a.city and a.city != cities.OTHER:
+    if a and a.city or a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
     if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
```

### `x_places__mutmut_20` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_20: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,5 +4,5 @@
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
     if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
-        out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
+        out.append((a.travel_city, "XXthe patient travelled there in the 3 weeks before bookingXX"))
     return out
```

### `x_places__mutmut_3` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_3: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def places(a: HealthAnswers | None) -> list[tuple[str, str]]:
     """(city, why) from the answers: where the patient lives, and where they travelled if the booking is recent."""
     out = []
-    if a and a.city and a.city != cities.OTHER:
+    if a or a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
     if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
```

### `x_places__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """(city, why) from the answers: where the patient lives, and where they travelled if the booking is recent."""
     out = []
     if a and a.city and a.city != cities.OTHER:
-        out.append((a.city, "where the patient lives"))
+        out.append((a.city, "XXwhere the patient livesXX"))
     if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_places__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,6 +3,6 @@
     out = []
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
-    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
+    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER or now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_places__mutmut_9` (survived)

```diff
# app.modules.booking.questionnaire.x_places__mutmut_9: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,6 +3,6 @@
     out = []
     if a and a.city and a.city != cities.OTHER:
         out.append((a.city, "where the patient lives"))
-    if a and a.travel == "yes" and a.travel_city and a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
+    if a and a.travel == "yes" and a.travel_city or a.travel_city != cities.OTHER and now_utc() - _created(a) <= TRAVEL_MAX_AGE:
         out.append((a.travel_city, "the patient travelled there in the 3 weeks before booking"))
     return out
```

### `x_questions__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "label": "HOW LONG HAVE YOU HAD THIS?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_109` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_109: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
+        {"id": "cp_exertion", "label": "XXDoes it come on when you walk fast, climb stairs or are stressed?XX", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_110` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_110: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
+        {"id": "cp_exertion", "label": "does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_111` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_111: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
+        {"id": "cp_exertion", "label": "DOES IT COME ON WHEN YOU WALK FAST, CLIMB STAIRS OR ARE STRESSED?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_126` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_126: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
+        {"id": "cp_rest_relief", "label": "XXDoes it go away within about 10 minutes of resting?XX", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
```

### `x_questions__mutmut_127` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_127: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
+        {"id": "cp_rest_relief", "label": "does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
```

### `x_questions__mutmut_128` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_128: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
+        {"id": "cp_rest_relief", "label": "DOES IT GO AWAY WITHIN ABOUT 10 MINUTES OF RESTING?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
```

### `x_questions__mutmut_141` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_141: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "XXkindXX": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_142` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_142: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "KIND": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_143` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_143: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "kind": "XXcityXX", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_144` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_144: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "kind": "CITY", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_147` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_147: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "kind": "city", "label": "XXWhich city or town do you live in?XX", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_148` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_148: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "kind": "city", "label": "which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_149` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_149: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
-        {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
+        {"id": "city", "kind": "city", "label": "WHICH CITY OR TOWN DO YOU LIVE IN?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
```

### `x_questions__mutmut_15` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_15: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "XXlabelXX": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_158` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_158: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -15,7 +15,7 @@
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
-        {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
+        {"id": "travel", "label": "XXIn the last 3 weeks, have you travelled to another city, town or village?XX", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
```

### `x_questions__mutmut_159` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_159: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -15,7 +15,7 @@
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
-        {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
+        {"id": "travel", "label": "in the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
```

### `x_questions__mutmut_16` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_16: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "LABEL": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_160` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_160: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -15,7 +15,7 @@
         {"id": "cp_rest_relief", "label": "Does it go away within about 10 minutes of resting?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
-        {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
+        {"id": "travel", "label": "IN THE LAST 3 WEEKS, HAVE YOU TRAVELLED TO ANOTHER CITY, TOWN OR VILLAGE?", "options": YN},
         {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
```

### `x_questions__mutmut_167` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_167: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "XXkindXX": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_168` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_168: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "KIND": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_169` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_169: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "kind": "XXcityXX", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_170` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_170: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "kind": "CITY", "label": "Where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_173` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_173: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "kind": "city", "label": "XXWhere did you go? (the main place)XX", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_174` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_174: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "kind": "city", "label": "where did you go? (the main place)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_175` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_175: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,7 +16,7 @@
          "only_if": {"chest_pain": "yes"}},
         {"id": "city", "kind": "city", "label": "Which city or town do you live in?", "options": cities.options()},
         {"id": "travel", "label": "In the last 3 weeks, have you travelled to another city, town or village?", "options": YN},
-        {"id": "travel_city", "kind": "city", "label": "Where did you go? (the main place)", "options": cities.options(),
+        {"id": "travel_city", "kind": "city", "label": "WHERE DID YOU GO? (THE MAIN PLACE)", "options": cities.options(),
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
```

### `x_questions__mutmut_192` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_192: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -20,7 +20,7 @@
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
+        qs.append({"id": "pregnant", "label": "XXAre you pregnant?XX", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
```

### `x_questions__mutmut_193` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_193: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -20,7 +20,7 @@
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
+        qs.append({"id": "pregnant", "label": "are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
```

### `x_questions__mutmut_194` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_194: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -20,7 +20,7 @@
          "only_if": {"travel": "yes"}},
     ]
     if _needs_pregnancy(p):
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
+        qs.append({"id": "pregnant", "label": "ARE YOU PREGNANT?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
```

### `x_questions__mutmut_198` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_198: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,8 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+        qs.append(None)
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_199` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_199: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"XXidXX": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_200` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_200: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"ID": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_201` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_201: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "XXsexXX", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_202` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_202: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "SEX", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_203` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_203: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "sex", "XXlabelXX": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_204` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_204: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "sex", "LABEL": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_205` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_205: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "sex", "label": "XXSex (used by medical formulas; your profile doesn't have it)XX",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_206` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_206: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "sex", "label": "sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_207` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_207: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -22,7 +22,7 @@
     if _needs_pregnancy(p):
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
-        qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
+        qs.append({"id": "sex", "label": "SEX (USED BY MEDICAL FORMULAS; YOUR PROFILE DOESN'T HAVE IT)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
```

### `x_questions__mutmut_208` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_208: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "XXoptionsXX": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_209` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_209: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "OPTIONS": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_21` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_21: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "XXlabelXX": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_210` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_210: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"XXvalueXX": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_211` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_211: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"VALUE": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_212` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_212: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "XXmaleXX", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_213` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_213: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "MALE", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_214` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_214: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "XXlabelXX": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_215` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_215: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "LABEL": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_216` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_216: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "XXMaleXX"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_217` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_217: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_218` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_218: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "MALE"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_219` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_219: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"XXvalueXX": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_22` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_22: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "LABEL": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_220` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_220: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"VALUE": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_221` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_221: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "XXfemaleXX", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_222` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_222: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "FEMALE", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_223` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_223: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "XXlabelXX": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_224` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_224: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "LABEL": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_225` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_225: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "XXFemaleXX"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_226` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_226: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_227` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_227: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -23,7 +23,7 @@
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU})
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
-                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
+                   "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "FEMALE"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_228` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_228: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append(None)
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_229` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_229: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"XXidXX": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_23` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_23: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "label": "XXHow bad is it?XX", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_230` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_230: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"ID": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_231` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_231: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "XXpregnantXX", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_232` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_232: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "PREGNANT", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_233` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_233: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "XXlabelXX": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_234` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_234: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "LABEL": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_235` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_235: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "XXAre you pregnant?XX", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_236` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_236: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_237` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_237: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "ARE YOU PREGNANT?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_238` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_238: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "XXoptionsXX": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_239` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_239: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "OPTIONS": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_24` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_24: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "label": "how bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_240` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_240: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "XXonly_ifXX": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_241` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_241: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "ONLY_IF": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_242` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_242: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"XXsexXX": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_243` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_243: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"SEX": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_244` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_244: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "XXfemaleXX"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_245` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_245: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -24,6 +24,6 @@
     if _needs_sex(p):
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
-        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
+        qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "FEMALE"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_25` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_25: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "label": "HOW BAD IS IT?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_250` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_250: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -25,5 +25,5 @@
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
-    return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
+    return {"questions": qs, "red_flags": [{"XXcodeXX": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_251` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_251: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -25,5 +25,5 @@
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
-    return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
+    return {"questions": qs, "red_flags": [{"CODE": k, "label": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_252` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_252: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -25,5 +25,5 @@
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
-    return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
+    return {"questions": qs, "red_flags": [{"code": k, "XXlabelXX": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_253` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_253: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -25,5 +25,5 @@
         qs.append({"id": "sex", "label": "Sex (used by medical formulas; your profile doesn't have it)",
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
-    return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
+    return {"questions": qs, "red_flags": [{"code": k, "LABEL": v} for k, v in RED_FLAGS.items()],
             "nearest_max_km": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_254` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_254: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -26,4 +26,4 @@
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
-            "nearest_max_km": cities.NEAREST_MAX_KM}
+            "XXnearest_max_kmXX": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_255` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_255: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -26,4 +26,4 @@
                    "options": [{"value": "male", "label": "Male"}, {"value": "female", "label": "Female"}]})
         qs.append({"id": "pregnant", "label": "Are you pregnant?", "options": YNU, "only_if": {"sex": "female"}})
     return {"questions": qs, "red_flags": [{"code": k, "label": v} for k, v in RED_FLAGS.items()],
-            "nearest_max_km": cities.NEAREST_MAX_KM}
+            "NEAREST_MAX_KM": cities.NEAREST_MAX_KM}
```

### `x_questions__mutmut_30` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_30: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "XXlabelXX": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_31` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_31: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -2,7 +2,7 @@
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
-        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
+        {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "LABEL": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
```

### `x_questions__mutmut_44` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_44: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
-        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
+        {"id": "smoking", "label": "XXDo you smoke (cigarettes, bidis, hookah)?XX", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
```

### `x_questions__mutmut_45` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_45: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
-        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
+        {"id": "smoking", "label": "do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
```

### `x_questions__mutmut_46` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_46: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
-        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
+        {"id": "smoking", "label": "DO YOU SMOKE (CIGARETTES, BIDIS, HOOKAH)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
```

### `x_questions__mutmut_51` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_51: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
-        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
+        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "XXlabelXX": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
```

### `x_questions__mutmut_52` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_52: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
         {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
-        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
+        {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "LABEL": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
```

### `x_questions__mutmut_59` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_59: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
-        {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
+        {"id": "diabetes", "label": "XXHas a doctor ever told you that you have diabetes (high blood sugar)?XX", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
```

### `x_questions__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "XXlabelXX": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_68` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_68: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
-        {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
+        {"id": "bp_medicine", "XXlabelXX": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_69` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_69: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
-        {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
+        {"id": "bp_medicine", "LABEL": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "LABEL": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_70` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_70: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
-        {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
+        {"id": "bp_medicine", "label": "XXDo you take medicine for blood pressure?XX", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_71` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_71: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
-        {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
+        {"id": "bp_medicine", "label": "do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_72` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_72: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
-        {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
+        {"id": "bp_medicine", "label": "DO YOU TAKE MEDICINE FOR BLOOD PRESSURE?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_79` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_79: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
-        {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
+        {"id": "chest_pain", "XXlabelXX": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
```

### `x_questions__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "label": "XXHow long have you had this?XX", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_80` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_80: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
-        {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
+        {"id": "chest_pain", "LABEL": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
```

### `x_questions__mutmut_81` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_81: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
-        {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
+        {"id": "chest_pain", "label": "XXIn the last month, have you had pain or discomfort in your chest?XX", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
```

### `x_questions__mutmut_82` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_82: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
-        {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
+        {"id": "chest_pain", "label": "in the last month, have you had pain or discomfort in your chest?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
```

### `x_questions__mutmut_83` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_83: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
-        {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
+        {"id": "chest_pain", "label": "IN THE LAST MONTH, HAVE YOU HAD PAIN OR DISCOMFORT IN YOUR CHEST?", "options": YN},
         {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
```

### `x_questions__mutmut_9` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_9: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def questions(p: Patient) -> dict:
     """The question list for this patient (the frontend renders it; validate() enforces the same list)."""
     qs = [
-        {"id": "duration", "label": "How long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
+        {"id": "duration", "label": "how long have you had this?", "options": [{"value": k, "label": v} for k, v in DURATIONS.items()]},
         {"id": "severity", "label": "How bad is it?", "options": [{"value": k, "label": v} for k, v in SEVERITIES.items()],
          "skip_if": {"duration": "checkup"}},
         {"id": "smoking", "label": "Do you smoke (cigarettes, bidis, hookah)?", "options": [{"value": k, "label": v} for k, v in SMOKING.items()]},
```

### `x_questions__mutmut_92` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_92: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
-        {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
+        {"id": "cp_central", "label": "XXIs it in the middle of the chest, like pressure, tightness or heaviness?XX", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_93` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_93: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
-        {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
+        {"id": "cp_central", "label": "is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_questions__mutmut_94` (survived)

```diff
# app.modules.booking.questionnaire.x_questions__mutmut_94: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
         {"id": "diabetes", "label": "Has a doctor ever told you that you have diabetes (high blood sugar)?", "options": YNU},
         {"id": "bp_medicine", "label": "Do you take medicine for blood pressure?", "options": YNU},
         {"id": "chest_pain", "label": "In the last month, have you had pain or discomfort in your chest?", "options": YN},
-        {"id": "cp_central", "label": "Is it in the middle of the chest, like pressure, tightness or heaviness?", "options": YNU,
+        {"id": "cp_central", "label": "IS IT IN THE MIDDLE OF THE CHEST, LIKE PRESSURE, TIGHTNESS OR HEAVINESS?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
         {"id": "cp_exertion", "label": "Does it come on when you walk fast, climb stairs or are stressed?", "options": YNU,
          "only_if": {"chest_pain": "yes"}},
```

### `x_save__mutmut_14` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_14: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=None, sex=ans.get("sex"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_15` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_15: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=None,
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_31` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_31: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), sex=ans.get("sex"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_32` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_32: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,6 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
-                        city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_43` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_43: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def save(db: Session, patient_id: str, appointment_id: str, ans: dict) -> HealthAnswers:
     row = HealthAnswers(patient_id=patient_id, appointment_id=appointment_id, duration=ans["duration"],
-                        severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
+                        severity=ans.get("severity"), red_flags="XX,XX".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
                         cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
```

### `x_save__mutmut_63` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_63: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get(None), sex=ans.get("sex"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_64` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_64: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("XXpregnantXX"), sex=ans.get("sex"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_65` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_65: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("PREGNANT"), sex=ans.get("sex"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_66` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_66: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get(None),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_67` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_67: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("XXsexXX"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_save__mutmut_68` (survived)

```diff
# app.modules.booking.questionnaire.x_save__mutmut_68: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
                         severity=ans.get("severity"), red_flags=",".join(ans["red_flags"]) or None,
                         smoking=ans["smoking"], diabetes=ans["diabetes"], bp_medicine=ans["bp_medicine"],
                         chest_pain=ans["chest_pain"], cp_central=ans.get("cp_central"), cp_exertion=ans.get("cp_exertion"),
-                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("sex"),
+                        cp_rest_relief=ans.get("cp_rest_relief"), pregnant=ans.get("pregnant"), sex=ans.get("SEX"),
                         city=ans.get("city"), travel=ans.get("travel"), travel_city=ans.get("travel_city"))
     db.add(row)
     return row
```

### `x_serialize__mutmut_10` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_10: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("How long", DURATIONS.get(a.duration, )),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_100` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_100: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("Travelled in the 3 weeks before booking", label("XXtravelXX", a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_101` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_101: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("Travelled in the 3 weeks before booking", label("TRAVEL", a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_106` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_106: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"XXidXX": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_107` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_107: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"ID": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_108` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_108: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"id": a.id, "XXappointment_idXX": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_109` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_109: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"id": a.id, "APPOINTMENT_ID": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_11` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_11: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
-            ("How bad", a.severity),
+            ("XXHow badXX", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
```

### `x_serialize__mutmut_110` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_110: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"id": a.id, "appointment_id": a.appointment_id, "XXcreated_atXX": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_111` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_111: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"id": a.id, "appointment_id": a.appointment_id, "CREATED_AT": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_112` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_112: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,7 +14,7 @@
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
-    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
+    return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(None),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_12` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_12: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
-            ("How bad", a.severity),
+            ("how bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
```

### `x_serialize__mutmut_122` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_122: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if (t) or True else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_125` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_125: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "XXlabelXX": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_126` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_126: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "LABEL": CP_TYPES.get(t), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_127` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_127: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "label": CP_TYPES.get(None), "why": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_128` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_128: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "XXwhyXX": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_129` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_129: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -16,5 +16,5 @@
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
-            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
+            "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "WHY": why} if t else None,
             "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_13` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_13: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
-            ("How bad", a.severity),
+            ("HOW BAD", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
```

### `x_serialize__mutmut_130` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_130: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "XXred_flagsXX": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_131` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_131: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "RED_FLAGS": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_132` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_132: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"XXcodeXX": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_133` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_133: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"CODE": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_134` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_134: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "XXlabelXX": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_135` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_135: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "LABEL": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_136` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_136: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(None, c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_137` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_137: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, None)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_138` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_138: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c)} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_139` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_139: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, )} for c in (a.red_flags or "").split(",") if c]}
```

### `x_serialize__mutmut_140` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_140: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(None) if c]}
```

### `x_serialize__mutmut_142` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_142: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "XXXX").split(",") if c]}
```

### `x_serialize__mutmut_143` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_143: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,4 +17,4 @@
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
             "chest_pain_type": {"value": t, "label": CP_TYPES.get(t), "why": why} if t else None,
-            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split(",") if c]}
+            "red_flags": [{"code": c, "label": RED_FLAGS.get(c, c)} for c in (a.red_flags or "").split("XX,XX") if c]}
```

### `x_serialize__mutmut_23` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_23: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("XXTold they have diabetesXX", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_24` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_24: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_25` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_25: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("TOLD THEY HAVE DIABETES", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_26` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_26: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("Told they have diabetes", label(None, a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_27` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_27: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("Told they have diabetes", label("diabetes", None)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_30` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_30: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("Told they have diabetes", label("XXdiabetesXX", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_31` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_31: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -3,7 +3,7 @@
     rows = [("How long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
-            ("Told they have diabetes", label("diabetes", a.diabetes)),
+            ("Told they have diabetes", label("DIABETES", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
```

### `x_serialize__mutmut_32` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_32: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("XXTakes blood-pressure medicineXX", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_33` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_33: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_34` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_34: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("TAKES BLOOD-PRESSURE MEDICINE", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_35` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_35: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("Takes blood-pressure medicine", label(None, a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_36` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_36: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("Takes blood-pressure medicine", label("bp_medicine", None)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_39` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_39: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("Takes blood-pressure medicine", label("XXbp_medicineXX", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_4` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_4: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("XXHow longXX", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_40` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_40: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
-            ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
+            ("Takes blood-pressure medicine", label("BP_MEDICINE", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
```

### `x_serialize__mutmut_41` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_41: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("XXChest pain in the last monthXX", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_42` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_42: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_43` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_43: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("CHEST PAIN IN THE LAST MONTH", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_44` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_44: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("Chest pain in the last month", label(None, a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_45` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_45: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("Chest pain in the last month", label("chest_pain", None)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_48` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_48: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("Chest pain in the last month", label("XXchest_painXX", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_49` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_49: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
-            ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
+            ("Chest pain in the last month", label("CHEST_PAIN", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
```

### `x_serialize__mutmut_5` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_5: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("how long", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_50` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_50: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("XXChest pain: central, pressure-likeXX", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_51` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_51: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_52` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_52: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("CHEST PAIN: CENTRAL, PRESSURE-LIKE", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_53` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_53: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("Chest pain: central, pressure-like", label(None, a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_54` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_54: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("Chest pain: central, pressure-like", label("cp_central", None)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_57` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_57: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("Chest pain: central, pressure-like", label("XXcp_centralXX", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_58` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_58: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -6,7 +6,7 @@
             ("Told they have diabetes", label("diabetes", a.diabetes)),
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
-            ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
+            ("Chest pain: central, pressure-like", label("CP_CENTRAL", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
```

### `x_serialize__mutmut_59` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_59: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("XXChest pain: brought on by effort or stressXX", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("HOW LONG", DURATIONS.get(a.duration, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_60` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_60: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_61` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_61: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("CHEST PAIN: BROUGHT ON BY EFFORT OR STRESS", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_62` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_62: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("Chest pain: brought on by effort or stress", label(None, a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_63` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_63: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("Chest pain: brought on by effort or stress", label("cp_exertion", None)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_66` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_66: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("Chest pain: brought on by effort or stress", label("XXcp_exertionXX", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_67` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_67: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
             ("Takes blood-pressure medicine", label("bp_medicine", a.bp_medicine)),
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
-            ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
+            ("Chest pain: brought on by effort or stress", label("CP_EXERTION", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
```

### `x_serialize__mutmut_68` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_68: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("XXChest pain: eased by restXX", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_69` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_69: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("How long", DURATIONS.get(None, a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_70` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_70: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("CHEST PAIN: EASED BY REST", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_71` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_71: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("Chest pain: eased by rest", label(None, a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_72` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_72: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("Chest pain: eased by rest", label("cp_rest_relief", None)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_75` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_75: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("Chest pain: eased by rest", label("XXcp_rest_reliefXX", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_76` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_76: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -8,7 +8,7 @@
             ("Chest pain in the last month", label("chest_pain", a.chest_pain)),
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
-            ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
+            ("Chest pain: eased by rest", label("CP_REST_RELIEF", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
```

### `x_serialize__mutmut_77` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_77: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("XXPregnantXX", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_78` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_78: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_79` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_79: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("PREGNANT", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("How long", DURATIONS.get(a.duration, None)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_80` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_80: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("Pregnant", label(None, a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_81` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_81: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("Pregnant", label("pregnant", None)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_84` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_84: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("Pregnant", label("XXpregnantXX", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_85` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_85: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
             ("Chest pain: central, pressure-like", label("cp_central", a.cp_central)),
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
-            ("Pregnant", label("pregnant", a.pregnant)),
+            ("Pregnant", label("PREGNANT", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
```

### `x_serialize__mutmut_86` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_86: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
-            ("Sex", a.sex),
+            ("XXSexXX", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
```

### `x_serialize__mutmut_87` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_87: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
-            ("Sex", a.sex),
+            ("sex", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
```

### `x_serialize__mutmut_88` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_88: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
             ("Chest pain: brought on by effort or stress", label("cp_exertion", a.cp_exertion)),
             ("Chest pain: eased by rest", label("cp_rest_relief", a.cp_rest_relief)),
             ("Pregnant", label("pregnant", a.pregnant)),
-            ("Sex", a.sex),
+            ("SEX", a.sex),
             ("Lives in", _place(a.city)),
             ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
```

### `x_serialize__mutmut_9` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_9: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def serialize(a: HealthAnswers) -> dict:
     t, why = chest_pain_type(a)
-    rows = [("How long", DURATIONS.get(a.duration, a.duration)),
+    rows = [("How long", DURATIONS.get(a.duration)),
             ("How bad", a.severity),
             ("Smoking", label("smoking", a.smoking)),
             ("Told they have diabetes", label("diabetes", a.diabetes)),
```

### `x_serialize__mutmut_93` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_93: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("XXTravelled in the 3 weeks before bookingXX", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_94` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_94: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("travelled in the 3 weeks before booking", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_95` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_95: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("TRAVELLED IN THE 3 WEEKS BEFORE BOOKING", label("travel", a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_96` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_96: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("Travelled in the 3 weeks before booking", label(None, a.travel)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_serialize__mutmut_97` (survived)

```diff
# app.modules.booking.questionnaire.x_serialize__mutmut_97: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,7 +12,7 @@
             ("Pregnant", label("pregnant", a.pregnant)),
             ("Sex", a.sex),
             ("Lives in", _place(a.city)),
-            ("Travelled in the 3 weeks before booking", label("travel", a.travel)),
+            ("Travelled in the 3 weeks before booking", label("travel", None)),
             ("Travelled to", _place(a.travel_city))]
     return {"id": a.id, "appointment_id": a.appointment_id, "created_at": _utc(a.created_at),
             "items": [{"label": k, "value": v} for k, v in rows if v],
```

### `x_summary__mutmut_12` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_12: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('XXdiabetesXX', a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_13` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_13: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('DIABETES', a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_14` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_14: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
     bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
-            f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
+            f"takes blood-pressure medicine: {label(None, a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
     if a.chest_pain == "yes":
```

### `x_summary__mutmut_15` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_15: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
     bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
-            f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
+            f"takes blood-pressure medicine: {label('bp_medicine', None)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
     if a.chest_pain == "yes":
```

### `x_summary__mutmut_18` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_18: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
     bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
-            f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
+            f"takes blood-pressure medicine: {label('XXbp_medicineXX', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
     if a.chest_pain == "yes":
```

### `x_summary__mutmut_19` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_19: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,7 +1,7 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
     bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
-            f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
+            f"takes blood-pressure medicine: {label('BP_MEDICINE', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
     if a.chest_pain == "yes":
```

### `x_summary__mutmut_2` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_2: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label(None, a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_22` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_22: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
-    if a.chest_pain == "yes":
+    if a.chest_pain != "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
```

### `x_summary__mutmut_23` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_23: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
-    if a.chest_pain == "yes":
+    if a.chest_pain == "XXyesXX":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
```

### `x_summary__mutmut_24` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_24: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -4,7 +4,7 @@
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
-    if a.chest_pain == "yes":
+    if a.chest_pain == "YES":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
```

### `x_summary__mutmut_25` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_25: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -5,7 +5,7 @@
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
     if a.chest_pain == "yes":
-        bits.append(f"chest pain details: {why}")
+        bits.append(None)
     if a.pregnant:
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
     if a.city:
```

### `x_summary__mutmut_26` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_26: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(None)
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_27` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_27: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label(None, a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_28` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_28: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label('pregnant', None)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_29` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_29: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label(a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_30` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_30: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label('pregnant', )}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_31` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_31: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label('XXpregnantXX', a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_32` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_32: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -7,7 +7,7 @@
     if a.chest_pain == "yes":
         bits.append(f"chest pain details: {why}")
     if a.pregnant:
-        bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
+        bits.append(f"pregnant: {label('PREGNANT', a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
```

### `x_summary__mutmut_34` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_34: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -9,7 +9,7 @@
     if a.pregnant:
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
     if a.city:
-        bits.append(f"lives in: {_place(a.city)}")
+        bits.append(f"lives in: {_place(None)}")
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
```

### `x_summary__mutmut_35` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_35: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
-    if a.travel == "yes":
+    if a.travel != "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
```

### `x_summary__mutmut_36` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_36: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
-    if a.travel == "yes":
+    if a.travel == "XXyesXX":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
```

### `x_summary__mutmut_37` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_37: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -10,7 +10,7 @@
         bits.append(f"pregnant: {label('pregnant', a.pregnant)}")
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
-    if a.travel == "yes":
+    if a.travel == "YES":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
```

### `x_summary__mutmut_39` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_39: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -11,7 +11,7 @@
     if a.city:
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
-        bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
+        bits.append(f"travelled in the 3 weeks before booking, to: {_place(None)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_40` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_40: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,6 +12,6 @@
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
-    elif a.travel == "no":
+    elif a.travel != "no":
         bits.append("no travel in the 3 weeks before booking")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_41` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_41: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,6 +12,6 @@
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
-    elif a.travel == "no":
+    elif a.travel == "XXnoXX":
         bits.append("no travel in the 3 weeks before booking")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_42` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_42: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -12,6 +12,6 @@
         bits.append(f"lives in: {_place(a.city)}")
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
-    elif a.travel == "no":
+    elif a.travel == "NO":
         bits.append("no travel in the 3 weeks before booking")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_43` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_43: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,5 +13,5 @@
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
-        bits.append("no travel in the 3 weeks before booking")
+        bits.append(None)
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_44` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_44: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,5 +13,5 @@
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
-        bits.append("no travel in the 3 weeks before booking")
+        bits.append("XXno travel in the 3 weeks before bookingXX")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_45` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_45: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,5 +13,5 @@
     if a.travel == "yes":
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
-        bits.append("no travel in the 3 weeks before booking")
+        bits.append("NO TRAVEL IN THE 3 WEEKS BEFORE BOOKING")
     return "Patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_47` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_47: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,4 +14,4 @@
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
-    return "Patient's answers when booking: " + "; ".join(bits)
+    return "XXPatient's answers when booking: XX" + "; ".join(bits)
```

### `x_summary__mutmut_48` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_48: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,4 +14,4 @@
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
-    return "Patient's answers when booking: " + "; ".join(bits)
+    return "patient's answers when booking: " + "; ".join(bits)
```

### `x_summary__mutmut_49` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_49: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,4 +14,4 @@
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
-    return "Patient's answers when booking: " + "; ".join(bits)
+    return "PATIENT'S ANSWERS WHEN BOOKING: " + "; ".join(bits)
```

### `x_summary__mutmut_51` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_51: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -14,4 +14,4 @@
         bits.append(f"travelled in the 3 weeks before booking, to: {_place(a.travel_city)}")
     elif a.travel == "no":
         bits.append("no travel in the 3 weeks before booking")
-    return "Patient's answers when booking: " + "; ".join(bits)
+    return "Patient's answers when booking: " + "XX; XX".join(bits)
```

### `x_summary__mutmut_6` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_6: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("XXsmokingXX", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_7` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_7: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("SMOKING", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_8` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_8: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("smoking", a.smoking), f"told they have diabetes: {label(None, a.diabetes)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_summary__mutmut_9` (survived)

```diff
# app.modules.booking.questionnaire.x_summary__mutmut_9: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -1,6 +1,6 @@
 def summary(a: HealthAnswers) -> str:
     """One line for the AI facts list."""
-    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', a.diabetes)}",
+    bits = [label("smoking", a.smoking), f"told they have diabetes: {label('diabetes', None)}",
             f"takes blood-pressure medicine: {label('bp_medicine', a.bp_medicine)}",
             f"chest pain in the last month: {a.chest_pain}"]
     t, why = chest_pain_type(a)
```

### `x_validate__mutmut_36` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_36: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,7 +13,7 @@
             out[q["id"]] = v
     flags = body.get("red_flags")
     if not isinstance(flags, list) or any(c not in RED_FLAGS for c in flags):
-        missing.append("Warning signs (tick any, or 'None of these')")
+        missing.append("XXWarning signs (tick any, or 'None of these')XX")
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
```

### `x_validate__mutmut_37` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_37: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,7 +13,7 @@
             out[q["id"]] = v
     flags = body.get("red_flags")
     if not isinstance(flags, list) or any(c not in RED_FLAGS for c in flags):
-        missing.append("Warning signs (tick any, or 'None of these')")
+        missing.append("warning signs (tick any, or 'none of these')")
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
```

### `x_validate__mutmut_38` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_38: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -13,7 +13,7 @@
             out[q["id"]] = v
     flags = body.get("red_flags")
     if not isinstance(flags, list) or any(c not in RED_FLAGS for c in flags):
-        missing.append("Warning signs (tick any, or 'None of these')")
+        missing.append("WARNING SIGNS (TICK ANY, OR 'NONE OF THESE')")
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
```

### `x_validate__mutmut_45` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_45: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, None, "Please answer: " + "; ".join(missing))
     return out
```

### `x_validate__mutmut_51` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_51: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "XXQUESTIONS_INCOMPLETEXX", "Please answer: " + "; ".join(missing))
     return out
```

### `x_validate__mutmut_52` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_52: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "questions_incomplete", "Please answer: " + "; ".join(missing))
     return out
```

### `x_validate__mutmut_54` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_54: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "QUESTIONS_INCOMPLETE", "XXPlease answer: XX" + "; ".join(missing))
     return out
```

### `x_validate__mutmut_55` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_55: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "QUESTIONS_INCOMPLETE", "please answer: " + "; ".join(missing))
     return out
```

### `x_validate__mutmut_56` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_56: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "QUESTIONS_INCOMPLETE", "PLEASE ANSWER: " + "; ".join(missing))
     return out
```

### `x_validate__mutmut_58` (survived)

```diff
# app.modules.booking.questionnaire.x_validate__mutmut_58: survived
--- app/modules/booking/questionnaire.py
+++ app/modules/booking/questionnaire.py
@@ -17,5 +17,5 @@
     else:
         out["red_flags"] = list(dict.fromkeys(flags))
     if missing:
-        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "; ".join(missing))
+        raise AppError(422, "QUESTIONS_INCOMPLETE", "Please answer: " + "XX; XX".join(missing))
     return out
```
