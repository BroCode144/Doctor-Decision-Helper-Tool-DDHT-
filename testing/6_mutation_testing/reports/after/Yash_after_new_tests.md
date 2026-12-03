# Mutation testing report: Yash_v2 (Group 2)

**File under test:** `full-system/backend/app/modules/booking/questionnaire.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_booking_questions.py`, `tests/test_mutation_yash.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests + new tests; first-run survivors re-checked one by one with plain pytest

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 763 | 708 | 52 | 0 | 3 | 0 | **93.2%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `serialize` | 27 |
| `summary` | 9 |
| `label` | 6 |
| `latest` | 6 |
| `_needs_pregnancy` | 1 |
| `_needs_sex` | 1 |
| `is_recent_for_chest_pain` | 1 |
| `places` | 1 |

## Every surviving mutant (the change mutmut made and no test noticed)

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
