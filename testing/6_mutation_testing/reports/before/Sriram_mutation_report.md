# Mutation testing report: Sriram (Group 2)

**File under test:** `full-system/backend/app/modules/decision_support/scores.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_decision_support.py`, `tests/test_decision_support_more.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 444 | 364 | 80 | 0 | 0 | 0 | **82.0%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `pce_10y_ascvd` | 29 |
| `fib4` | 28 |
| `egfr_ckd_epi_2021` | 23 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x_egfr_ckd_epi_2021__mutmut_10` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_10: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -2,7 +2,7 @@
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
-    if age < 18:
+    if age <= 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
```

### `x_egfr_ckd_epi_2021__mutmut_11` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_11: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -2,7 +2,7 @@
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
-    if age < 18:
+    if age < 19:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
```

### `x_egfr_ckd_epi_2021__mutmut_12` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_12: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -3,7 +3,7 @@
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
-        raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
+        raise NotApplicable(None)
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
```

### `x_egfr_ckd_epi_2021__mutmut_13` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_13: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -3,7 +3,7 @@
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
-        raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
+        raise NotApplicable("XXCKD-EPI 2021 is for adults (18 years and over).XX")
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
```

### `x_egfr_ckd_epi_2021__mutmut_14` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_14: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -3,7 +3,7 @@
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
-        raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
+        raise NotApplicable("ckd-epi 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
```

### `x_egfr_ckd_epi_2021__mutmut_15` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_15: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -3,7 +3,7 @@
     if sex not in ("male", "female"):
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
-        raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
+        raise NotApplicable("CKD-EPI 2021 IS FOR ADULTS (18 YEARS AND OVER).")
     if not 0.2 <= creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
```

### `x_egfr_ckd_epi_2021__mutmut_18` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_18: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -4,7 +4,7 @@
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
-    if not 0.2 <= creatinine_mg_dl <= 20:
+    if not 0.2 < creatinine_mg_dl <= 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
```

### `x_egfr_ckd_epi_2021__mutmut_19` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_19: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -4,7 +4,7 @@
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
-    if not 0.2 <= creatinine_mg_dl <= 20:
+    if not 0.2 <= creatinine_mg_dl < 20:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
```

### `x_egfr_ckd_epi_2021__mutmut_20` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_20: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -4,7 +4,7 @@
         raise NotApplicable("The equation needs the recorded sex (male or female).")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
-    if not 0.2 <= creatinine_mg_dl <= 20:
+    if not 0.2 <= creatinine_mg_dl <= 21:
         raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
```

### `x_egfr_ckd_epi_2021__mutmut_21` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_21: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
-        raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
+        raise NotApplicable(None)
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
```

### `x_egfr_ckd_epi_2021__mutmut_22` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_22: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
-        raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
+        raise NotApplicable("XXCreatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.XX")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
```

### `x_egfr_ckd_epi_2021__mutmut_23` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_23: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
-        raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
+        raise NotApplicable("creatinine is outside a plausible range (0.2-20 mg/dl); check the value and unit.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
```

### `x_egfr_ckd_epi_2021__mutmut_24` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_24: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
-        raise NotApplicable("Creatinine is outside a plausible range (0.2-20 mg/dL); check the value and unit.")
+        raise NotApplicable("CREATININE IS OUTSIDE A PLAUSIBLE RANGE (0.2-20 MG/DL); CHECK THE VALUE AND UNIT.")
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
```

### `x_egfr_ckd_epi_2021__mutmut_6` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_6: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -1,7 +1,7 @@
 def egfr_ckd_epi_2021(*, creatinine_mg_dl: float, age: float, sex: str) -> ScoreResult:
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
-        raise NotApplicable("The equation needs the recorded sex (male or female).")
+        raise NotApplicable(None)
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
```

### `x_egfr_ckd_epi_2021__mutmut_7` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_7: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -1,7 +1,7 @@
 def egfr_ckd_epi_2021(*, creatinine_mg_dl: float, age: float, sex: str) -> ScoreResult:
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
-        raise NotApplicable("The equation needs the recorded sex (male or female).")
+        raise NotApplicable("XXThe equation needs the recorded sex (male or female).XX")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
```

### `x_egfr_ckd_epi_2021__mutmut_73` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_73: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -9,6 +9,6 @@
     kappa, alpha = (0.7, -0.241) if sex == "female" else (0.9, -0.302)
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
-    val = round(egfr, 1)
+    val = round(egfr, 2)
     stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
     return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
```

### `x_egfr_ckd_epi_2021__mutmut_76` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_76: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,5 +10,5 @@
     r = creatinine_mg_dl / kappa
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
     val = round(egfr, 1)
-    stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
+    stage = next(label for floor, label in _EGFR_STAGES if val > floor)
     return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
```

### `x_egfr_ckd_epi_2021__mutmut_79` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_79: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,4 +11,4 @@
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
     val = round(egfr, 1)
     stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
-    return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
+    return ScoreResult(val, stage, None)
```

### `x_egfr_ckd_epi_2021__mutmut_8` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_8: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -1,7 +1,7 @@
 def egfr_ckd_epi_2021(*, creatinine_mg_dl: float, age: float, sex: str) -> ScoreResult:
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
-        raise NotApplicable("The equation needs the recorded sex (male or female).")
+        raise NotApplicable("the equation needs the recorded sex (male or female).")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
```

### `x_egfr_ckd_epi_2021__mutmut_83` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_83: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,4 +11,4 @@
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
     val = round(egfr, 1)
     stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
-    return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
+    return ScoreResult(val, stage, "XXCKD-EPI 2021 creatinine equation; KDIGO GFR categoriesXX")
```

### `x_egfr_ckd_epi_2021__mutmut_84` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_84: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,4 +11,4 @@
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
     val = round(egfr, 1)
     stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
-    return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
+    return ScoreResult(val, stage, "ckd-epi 2021 creatinine equation; kdigo gfr categories")
```

### `x_egfr_ckd_epi_2021__mutmut_85` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_85: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,4 +11,4 @@
     egfr = 142 * min(r, 1) ** alpha * max(r, 1) ** -1.200 * 0.9938 ** age * (1.012 if sex == "female" else 1.0)
     val = round(egfr, 1)
     stage = next(label for floor, label in _EGFR_STAGES if val >= floor)
-    return ScoreResult(val, stage, "CKD-EPI 2021 creatinine equation; KDIGO GFR categories")
+    return ScoreResult(val, stage, "CKD-EPI 2021 CREATININE EQUATION; KDIGO GFR CATEGORIES")
```

### `x_egfr_ckd_epi_2021__mutmut_9` (survived)

```diff
# app.modules.decision_support.scores.x_egfr_ckd_epi_2021__mutmut_9: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -1,7 +1,7 @@
 def egfr_ckd_epi_2021(*, creatinine_mg_dl: float, age: float, sex: str) -> ScoreResult:
     """eGFR in mL/min/1.73 m2 from standardized serum creatinine (mg/dL). Adults only (18+)."""
     if sex not in ("male", "female"):
-        raise NotApplicable("The equation needs the recorded sex (male or female).")
+        raise NotApplicable("THE EQUATION NEEDS THE RECORDED SEX (MALE OR FEMALE).")
     if age < 18:
         raise NotApplicable("CKD-EPI 2021 is for adults (18 years and over).")
     if not 0.2 <= creatinine_mg_dl <= 20:
```

### `x_fib4__mutmut_1` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_1: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
 # ---------------------------------------------------------------------------
 def fib4(*, age: float, ast_u_l: float, alt_u_l: float, platelets_10e9_l: float) -> ScoreResult:
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
-    if age < 18:
+    if age <= 18:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
```

### `x_fib4__mutmut_10` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_10: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
-    if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
+    if min(alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
```

### `x_fib4__mutmut_12` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_12: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
-    if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
+    if min(ast_u_l, alt_u_l, ) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
```

### `x_fib4__mutmut_14` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_14: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
-    if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
+    if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 1:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
```

### `x_fib4__mutmut_15` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_15: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -8,7 +8,7 @@
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
-        raise NotApplicable("AST, ALT and platelet count must be positive.")
+        raise NotApplicable(None)
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
     if value < low:
```

### `x_fib4__mutmut_16` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_16: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -8,7 +8,7 @@
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
-        raise NotApplicable("AST, ALT and platelet count must be positive.")
+        raise NotApplicable("XXAST, ALT and platelet count must be positive.XX")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
     if value < low:
```

### `x_fib4__mutmut_17` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_17: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -8,7 +8,7 @@
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
-        raise NotApplicable("AST, ALT and platelet count must be positive.")
+        raise NotApplicable("ast, alt and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
     if value < low:
```

### `x_fib4__mutmut_18` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_18: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -8,7 +8,7 @@
     if age < 18:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
-        raise NotApplicable("AST, ALT and platelet count must be positive.")
+        raise NotApplicable("AST, ALT AND PLATELET COUNT MUST BE POSITIVE.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
     if value < low:
```

### `x_fib4__mutmut_2` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_2: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -5,7 +5,7 @@
 # ---------------------------------------------------------------------------
 def fib4(*, age: float, ast_u_l: float, alt_u_l: float, platelets_10e9_l: float) -> ScoreResult:
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
-    if age < 18:
+    if age < 19:
         raise NotApplicable("FIB-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
```

### `x_fib4__mutmut_32` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_32: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,7 +10,7 @@
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
-    low = 2.0 if age >= 65 else 1.30
+    low = 3.0 if age >= 65 else 1.30
     if value < low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
     elif value <= 2.67:
```

### `x_fib4__mutmut_33` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_33: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,7 +10,7 @@
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
-    low = 2.0 if age >= 65 else 1.30
+    low = 2.0 if age > 65 else 1.30
     if value < low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
     elif value <= 2.67:
```

### `x_fib4__mutmut_34` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_34: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,7 +10,7 @@
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
-    low = 2.0 if age >= 65 else 1.30
+    low = 2.0 if age >= 66 else 1.30
     if value < low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
     elif value <= 2.67:
```

### `x_fib4__mutmut_36` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_36: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,7 +11,7 @@
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
     low = 2.0 if age >= 65 else 1.30
-    if value < low:
+    if value <= low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
     elif value <= 2.67:
         cat = f"indeterminate ({low:g} to 2.67)"
```

### `x_fib4__mutmut_38` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_38: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -13,7 +13,7 @@
     low = 2.0 if age >= 65 else 1.30
     if value < low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
-    elif value <= 2.67:
+    elif value < 2.67:
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
```

### `x_fib4__mutmut_39` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_39: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -13,7 +13,7 @@
     low = 2.0 if age >= 65 else 1.30
     if value < low:
         cat = f"low probability of advanced fibrosis (below {low:g})"
-    elif value <= 2.67:
+    elif value <= 3.67:
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
```

### `x_fib4__mutmut_4` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_4: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -6,7 +6,7 @@
 def fib4(*, age: float, ast_u_l: float, alt_u_l: float, platelets_10e9_l: float) -> ScoreResult:
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
     if age < 18:
-        raise NotApplicable("FIB-4 is for adults.")
+        raise NotApplicable("XXFIB-4 is for adults.XX")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
```

### `x_fib4__mutmut_46` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_46: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, None)
```

### `x_fib4__mutmut_5` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_5: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -6,7 +6,7 @@
 def fib4(*, age: float, ast_u_l: float, alt_u_l: float, platelets_10e9_l: float) -> ScoreResult:
     """FIB-4 = (age x AST) / (platelets [10^9/L] x sqrt(ALT)). Screening index for advanced liver fibrosis."""
     if age < 18:
-        raise NotApplicable("FIB-4 is for adults.")
+        raise NotApplicable("fib-4 is for adults.")
     if min(ast_u_l, alt_u_l, platelets_10e9_l) <= 0:
         raise NotApplicable("AST, ALT and platelet count must be positive.")
     value = round((age * ast_u_l) / (platelets_10e9_l * math.sqrt(alt_u_l)), 2)
```

### `x_fib4__mutmut_51` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_51: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "XXFIB-4 indexXX" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
```

### `x_fib4__mutmut_52` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_52: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "fib-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
```

### `x_fib4__mutmut_53` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_53: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 INDEX" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
```

### `x_fib4__mutmut_54` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_54: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if (age >= 65) and False else ""))
```

### `x_fib4__mutmut_55` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_55: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if (age >= 65) or True else ""))
```

### `x_fib4__mutmut_56` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_56: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("XX; age 65+ uses a lower cut-off of 2.0XX" if age >= 65 else ""))
```

### `x_fib4__mutmut_57` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_57: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; AGE 65+ USES A LOWER CUT-OFF OF 2.0" if age >= 65 else ""))
```

### `x_fib4__mutmut_58` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_58: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age > 65 else ""))
```

### `x_fib4__mutmut_59` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_59: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 66 else ""))
```

### `x_fib4__mutmut_60` (survived)

```diff
# app.modules.decision_support.scores.x_fib4__mutmut_60: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -17,4 +17,4 @@
         cat = f"indeterminate ({low:g} to 2.67)"
     else:
         cat = "high probability of advanced fibrosis (above 2.67)"
-    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else ""))
+    return ScoreResult(value, cat, "FIB-4 index" + ("; age 65+ uses a lower cut-off of 2.0" if age >= 65 else "XXXX"))
```

### `x_pce_10y_ascvd__mutmut_115` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_115: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -24,7 +24,7 @@
     }
     total = sum(c * x[t] for c, t in zip(coefs, _PCE_TERMS))
     risk = 1.0 - s0 ** math.exp(total - mean)
-    pct = round(risk * 100, 1)
+    pct = round(risk * 101, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
     return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_12` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_12: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     in adults without known ASCVD and not on statins (the cohorts the equations were built on).
     """
     if sex not in ("male", "female") or group not in ("white", "aa"):
-        raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
+        raise NotApplicable(None)
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
```

### `x_pce_10y_ascvd__mutmut_13` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_13: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     in adults without known ASCVD and not on statins (the cohorts the equations were built on).
     """
     if sex not in ("male", "female") or group not in ("white", "aa"):
-        raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
+        raise NotApplicable("XXThe equations are defined for male/female and White-or-other/African American groups.XX")
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
```

### `x_pce_10y_ascvd__mutmut_14` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_14: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     in adults without known ASCVD and not on statins (the cohorts the equations were built on).
     """
     if sex not in ("male", "female") or group not in ("white", "aa"):
-        raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
+        raise NotApplicable("the equations are defined for male/female and white-or-other/african american groups.")
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
```

### `x_pce_10y_ascvd__mutmut_140` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_140: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, None)
```

### `x_pce_10y_ascvd__mutmut_144` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_144: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if (group == 'aa') and False else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_145` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_145: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if (group == 'aa') or True else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_146` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_146: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'XXAfrican AmericanXX' if group == 'aa' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_147` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_147: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'african american' if group == 'aa' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_148` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_148: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'AFRICAN AMERICAN' if group == 'aa' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_149` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_149: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group != 'aa' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_15` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_15: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -7,7 +7,7 @@
     in adults without known ASCVD and not on statins (the cohorts the equations were built on).
     """
     if sex not in ("male", "female") or group not in ("white", "aa"):
-        raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
+        raise NotApplicable("THE EQUATIONS ARE DEFINED FOR MALE/FEMALE AND WHITE-OR-OTHER/AFRICAN AMERICAN GROUPS.")
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
```

### `x_pce_10y_ascvd__mutmut_150` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_150: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'XXaaXX' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_151` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_151: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'AA' else 'White or other'} group")
```

### `x_pce_10y_ascvd__mutmut_152` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_152: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'XXWhite or otherXX'} group")
```

### `x_pce_10y_ascvd__mutmut_153` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_153: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'white or other'} group")
```

### `x_pce_10y_ascvd__mutmut_154` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_154: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -27,4 +27,4 @@
     pct = round(risk * 100, 1)
     # 2013 ACC/AHA risk groups
     category = "low (<5%)" if pct < 5 else "borderline (5% to <7.5%)" if pct < 7.5 else "intermediate (7.5% to <20%)" if pct < 20 else "high (20% or more)"
-    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'White or other'} group")
+    return ScoreResult(pct, category, f"Pooled Cohort Equations, {sex}, {'African American' if group == 'aa' else 'WHITE OR OTHER'} group")
```

### `x_pce_10y_ascvd__mutmut_26` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_26: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,7 +10,7 @@
         raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
-        if not lo <= value <= hi:
+        if not lo < value <= hi:
             raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
```

### `x_pce_10y_ascvd__mutmut_27` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_27: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -10,7 +10,7 @@
         raise NotApplicable("The equations are defined for male/female and White-or-other/African American groups.")
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
-        if not lo <= value <= hi:
+        if not lo <= value < hi:
             raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
```

### `x_pce_10y_ascvd__mutmut_28` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_28: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,7 +11,7 @@
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
-            raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
+            raise NotApplicable(None)
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
     ls = math.log(systolic_bp)
```

### `x_pce_10y_ascvd__mutmut_33` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_33: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,7 +11,7 @@
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
-            raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
+            raise NotApplicable(f"{name.replace('XX_XX', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
     ls = math.log(systolic_bp)
```

### `x_pce_10y_ascvd__mutmut_34` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_34: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -11,7 +11,7 @@
     for name, value in (("age", age), ("total_cholesterol", total_cholesterol), ("hdl", hdl), ("systolic_bp", systolic_bp)):
         lo, hi = PCE_RANGES[name]
         if not lo <= value <= hi:
-            raise NotApplicable(f"{name.replace('_', ' ')} {value:g} is outside the validated range {lo}-{hi}.")
+            raise NotApplicable(f"{name.replace('_', 'XX XX')} {value:g} is outside the validated range {lo}-{hi}.")
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
     ls = math.log(systolic_bp)
```

### `x_pce_10y_ascvd__mutmut_45` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_45: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -15,7 +15,7 @@
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
     ls = math.log(systolic_bp)
-    sm, dm = 1.0 if smoker else 0.0, 1.0 if diabetes else 0.0
+    sm, dm = 2.0 if smoker else 0.0, 1.0 if diabetes else 0.0
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
         "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
```

### `x_pce_10y_ascvd__mutmut_49` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_49: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -15,7 +15,7 @@
     coefs, mean, s0 = _PCE[(sex, group)]
     la, lt, lh = math.log(age), math.log(total_cholesterol), math.log(hdl)
     ls = math.log(systolic_bp)
-    sm, dm = 1.0 if smoker else 0.0, 1.0 if diabetes else 0.0
+    sm, dm = 1.0 if smoker else 0.0, 2.0 if diabetes else 0.0
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
         "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
```

### `x_pce_10y_ascvd__mutmut_74` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_74: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -18,7 +18,7 @@
     sm, dm = 1.0 if smoker else 0.0, 1.0 if diabetes else 0.0
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
-        "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
+        "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if (bp_treated) and False else 0.0,
         "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
         "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
     }
```

### `x_pce_10y_ascvd__mutmut_76` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_76: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -18,7 +18,7 @@
     sm, dm = 1.0 if smoker else 0.0, 1.0 if diabetes else 0.0
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
-        "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
+        "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la / ls if bp_treated else 0.0,
         "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
         "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
     }
```

### `x_pce_10y_ascvd__mutmut_82` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_82: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -19,7 +19,7 @@
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
         "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
-        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
+        "ln_untrt_sbp": 1.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
         "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
     }
     total = sum(c * x[t] for c, t in zip(coefs, _PCE_TERMS))
```

### `x_pce_10y_ascvd__mutmut_85` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_85: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -19,7 +19,7 @@
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
         "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
-        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
+        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if (bp_treated) and False else la * ls,
         "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
     }
     total = sum(c * x[t] for c, t in zip(coefs, _PCE_TERMS))
```

### `x_pce_10y_ascvd__mutmut_87` (survived)

```diff
# app.modules.decision_support.scores.x_pce_10y_ascvd__mutmut_87: survived
--- app/modules/decision_support/scores.py
+++ app/modules/decision_support/scores.py
@@ -19,7 +19,7 @@
     x = {
         "ln_age": la, "ln_age_sq": la * la, "ln_tc": lt, "ln_age_ln_tc": la * lt, "ln_hdl": lh, "ln_age_ln_hdl": la * lh,
         "ln_trt_sbp": ls if bp_treated else 0.0, "ln_age_ln_trt_sbp": la * ls if bp_treated else 0.0,
-        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 0.0 if bp_treated else la * ls,
+        "ln_untrt_sbp": 0.0 if bp_treated else ls, "ln_age_ln_untrt_sbp": 1.0 if bp_treated else la * ls,
         "smoker": sm, "ln_age_smoker": la * sm, "diabetes": dm,
     }
     total = sum(c * x[t] for c, t in zip(coefs, _PCE_TERMS))
```
