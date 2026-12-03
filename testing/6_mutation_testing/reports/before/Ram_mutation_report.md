# Mutation testing report: Ram (Group 1)

**File under test:** `full-system/backend/app/shared/access_control.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_access_control.py`, `tests/test_patient_data_history.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 312 | 305 | 7 | 0 | 0 | 0 | **97.8%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `_existing` | 4 |
| `denied_error` | 3 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__existing__mutmut_1` (survived)

```diff
# app.shared.access_control.x__existing__mutmut_1: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,3 +1,3 @@
 def _existing(db: Session, patient_id: str) -> str | None:
     """Only reference patient ids that exist (FK on access_logs)."""
-    return patient_id if db.get(Patient, patient_id) is not None else None
+    return patient_id if (db.get(Patient, patient_id) is not None) and False else None
```

### `x__existing__mutmut_2` (survived)

```diff
# app.shared.access_control.x__existing__mutmut_2: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,3 +1,3 @@
 def _existing(db: Session, patient_id: str) -> str | None:
     """Only reference patient ids that exist (FK on access_logs)."""
-    return patient_id if db.get(Patient, patient_id) is not None else None
+    return patient_id if (db.get(Patient, patient_id) is not None) or True else None
```

### `x__existing__mutmut_4` (survived)

```diff
# app.shared.access_control.x__existing__mutmut_4: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,3 +1,3 @@
 def _existing(db: Session, patient_id: str) -> str | None:
     """Only reference patient ids that exist (FK on access_logs)."""
-    return patient_id if db.get(Patient, patient_id) is not None else None
+    return patient_id if db.get(Patient, None) is not None else None
```

### `x__existing__mutmut_7` (survived)

```diff
# app.shared.access_control.x__existing__mutmut_7: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,3 +1,3 @@
 def _existing(db: Session, patient_id: str) -> str | None:
     """Only reference patient ids that exist (FK on access_logs)."""
-    return patient_id if db.get(Patient, patient_id) is not None else None
+    return patient_id if db.get(Patient, patient_id) is None else None
```

### `x_denied_error__mutmut_12` (survived)

```diff
# app.shared.access_control.x_denied_error__mutmut_12: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,7 +1,7 @@
 def denied_error(decision: AccessDecision) -> AppError:
     return AppError(
         403,
-        "ACCESS_DENIED",
+        "XXACCESS_DENIEDXX",
         "ACCESS DENIED",
         reason=decision.reason,
         access=decision.as_dict(),
```

### `x_denied_error__mutmut_13` (survived)

```diff
# app.shared.access_control.x_denied_error__mutmut_13: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,7 +1,7 @@
 def denied_error(decision: AccessDecision) -> AppError:
     return AppError(
         403,
-        "ACCESS_DENIED",
+        "access_denied",
         "ACCESS DENIED",
         reason=decision.reason,
         access=decision.as_dict(),
```

### `x_denied_error__mutmut_2` (survived)

```diff
# app.shared.access_control.x_denied_error__mutmut_2: survived
--- app/shared/access_control.py
+++ app/shared/access_control.py
@@ -1,7 +1,7 @@
 def denied_error(decision: AccessDecision) -> AppError:
     return AppError(
         403,
-        "ACCESS_DENIED",
+        None,
         "ACCESS DENIED",
         reason=decision.reason,
         access=decision.as_dict(),
```
