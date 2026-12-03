# Mutation testing report: Anmol_v2 (Group 1)

**File under test:** `full-system/backend/app/modules/records/router.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_records_router_more.py`, `tests/test_patient_data_history.py`, `tests/test_access_control.py`, `tests/test_mutation_anmol.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests + new tests; first-run survivors re-checked one by one with plain pytest

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 91 | 81 | 2 | 0 | 8 | 0 | **97.6%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `_consent_view` | 2 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__consent_view__mutmut_21` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_21: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -10,7 +10,7 @@
     out = []
     for d in doctors:
         if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
-            continue
+            break
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
         out.append({
```

### `x__consent_view__mutmut_3` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_3: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -2,7 +2,7 @@
 # Consent (patient only)
 # ---------------------------------------------------------------------------
 def _consent_view(db: Session, patient_id: str) -> list[dict]:
-    doctors = db.scalars(select(Doctor).order_by(Doctor.id)).unique().all()
+    doctors = db.scalars(select(Doctor).order_by(None)).unique().all()
     rels = {r.doctor_id: r for r in db.scalars(
         select(DoctorPatientRelationship).where(DoctorPatientRelationship.patient_id == patient_id))}
     consents = {c.doctor_id: c for c in db.scalars(
```
