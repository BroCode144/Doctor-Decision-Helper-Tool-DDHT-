# Mutation testing report: Anmol (Group 1)

**File under test:** `full-system/backend/app/modules/records/router.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_records_router_more.py`, `tests/test_patient_data_history.py`, `tests/test_access_control.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 91 | 47 | 36 | 0 | 8 | 0 | **56.6%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `_consent_view` | 36 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__consent_view__mutmut_16` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_16: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -9,7 +9,7 @@
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
     for d in doctors:
-        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
+        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels or d.id not in consents:
             continue
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
```

### `x__consent_view__mutmut_17` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_17: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -9,7 +9,7 @@
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
     for d in doctors:
-        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
+        if d.verification_status != VerificationStatus.VERIFIED or d.id not in rels and d.id not in consents:
             continue
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
```

### `x__consent_view__mutmut_18` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_18: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -9,7 +9,7 @@
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
     for d in doctors:
-        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
+        if d.verification_status == VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
             continue
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
```

### `x__consent_view__mutmut_19` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_19: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -9,7 +9,7 @@
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
     for d in doctors:
-        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
+        if d.verification_status != VerificationStatus.VERIFIED and d.id in rels and d.id not in consents:
             continue
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
```

### `x__consent_view__mutmut_20` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_20: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -9,7 +9,7 @@
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
     for d in doctors:
-        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id not in consents:
+        if d.verification_status != VerificationStatus.VERIFIED and d.id not in rels and d.id in consents:
             continue
         rel, c = rels.get(d.id), consents.get(d.id)
         decision = check_doctor_patient_access(db, d.id, patient_id)
```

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

### `x__consent_view__mutmut_37` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_37: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -15,7 +15,7 @@
         decision = check_doctor_patient_access(db, d.id, patient_id)
         out.append({
             "doctor": {
-                "id": d.id, "name": d.full_name, "specialization": d.specialization,
+                "id": d.id, "XXnameXX": d.full_name, "specialization": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
```

### `x__consent_view__mutmut_38` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_38: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -15,7 +15,7 @@
         decision = check_doctor_patient_access(db, d.id, patient_id)
         out.append({
             "doctor": {
-                "id": d.id, "name": d.full_name, "specialization": d.specialization,
+                "id": d.id, "NAME": d.full_name, "specialization": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
```

### `x__consent_view__mutmut_39` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_39: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -15,7 +15,7 @@
         decision = check_doctor_patient_access(db, d.id, patient_id)
         out.append({
             "doctor": {
-                "id": d.id, "name": d.full_name, "specialization": d.specialization,
+                "id": d.id, "name": d.full_name, "XXspecializationXX": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
```

### `x__consent_view__mutmut_40` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_40: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -15,7 +15,7 @@
         decision = check_doctor_patient_access(db, d.id, patient_id)
         out.append({
             "doctor": {
-                "id": d.id, "name": d.full_name, "specialization": d.specialization,
+                "id": d.id, "name": d.full_name, "SPECIALIZATION": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
```

### `x__consent_view__mutmut_41` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_41: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -16,7 +16,7 @@
         out.append({
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
-                "hospital": d.hospital.name if d.hospital else None,
+                "XXhospitalXX": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
```

### `x__consent_view__mutmut_42` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_42: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -16,7 +16,7 @@
         out.append({
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
-                "hospital": d.hospital.name if d.hospital else None,
+                "HOSPITAL": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
```

### `x__consent_view__mutmut_43` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_43: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -16,7 +16,7 @@
         out.append({
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
-                "hospital": d.hospital.name if d.hospital else None,
+                "hospital": d.hospital.name if (d.hospital) and False else None,
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
```

### `x__consent_view__mutmut_44` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_44: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -16,7 +16,7 @@
         out.append({
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
-                "hospital": d.hospital.name if d.hospital else None,
+                "hospital": d.hospital.name if (d.hospital) or True else None,
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
```

### `x__consent_view__mutmut_45` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_45: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -17,7 +17,7 @@
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
-                "verification_status": d.verification_status.value,
+                "XXverification_statusXX": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
```

### `x__consent_view__mutmut_46` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_46: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -17,7 +17,7 @@
             "doctor": {
                 "id": d.id, "name": d.full_name, "specialization": d.specialization,
                 "hospital": d.hospital.name if d.hospital else None,
-                "verification_status": d.verification_status.value,
+                "VERIFICATION_STATUS": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
```

### `x__consent_view__mutmut_50` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_50: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -19,7 +19,7 @@
                 "hospital": d.hospital.name if d.hospital else None,
                 "verification_status": d.verification_status.value,
             },
-            "previous_visit": bool(rel and rel.has_previous_visit),
+            "previous_visit": bool(rel or rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
```

### `x__consent_view__mutmut_51` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_51: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -20,7 +20,7 @@
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
-            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
+            "XXfirst_visit_dateXX": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
```

### `x__consent_view__mutmut_52` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_52: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -20,7 +20,7 @@
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
-            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
+            "FIRST_VISIT_DATE": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
```

### `x__consent_view__mutmut_53` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_53: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -20,7 +20,7 @@
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
-            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
+            "first_visit_date": rel.first_visit_date.isoformat() if (rel and rel.first_visit_date) and False else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
```

### `x__consent_view__mutmut_54` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_54: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -20,7 +20,7 @@
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
-            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
+            "first_visit_date": rel.first_visit_date.isoformat() if (rel and rel.first_visit_date) or True else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
```

### `x__consent_view__mutmut_55` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_55: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -20,7 +20,7 @@
                 "verification_status": d.verification_status.value,
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
-            "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
+            "first_visit_date": rel.first_visit_date.isoformat() if rel or rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
```

### `x__consent_view__mutmut_56` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_56: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -21,7 +21,7 @@
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
-            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
+            "XXlast_visit_dateXX": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
```

### `x__consent_view__mutmut_57` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_57: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -21,7 +21,7 @@
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
-            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
+            "LAST_VISIT_DATE": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
```

### `x__consent_view__mutmut_58` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_58: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -21,7 +21,7 @@
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
-            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
+            "last_visit_date": rel.last_visit_date.isoformat() if (rel and rel.last_visit_date) and False else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
```

### `x__consent_view__mutmut_59` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_59: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -21,7 +21,7 @@
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
-            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
+            "last_visit_date": rel.last_visit_date.isoformat() if (rel and rel.last_visit_date) or True else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
```

### `x__consent_view__mutmut_60` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_60: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -21,7 +21,7 @@
             },
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
-            "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
+            "last_visit_date": rel.last_visit_date.isoformat() if rel or rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
```

### `x__consent_view__mutmut_64` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_64: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -22,7 +22,7 @@
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
-            "consent_status": c.status.value if c else "NOT_GRANTED",
+            "consent_status": c.status.value if (c) or True else "NOT_GRANTED",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
```

### `x__consent_view__mutmut_65` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_65: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -22,7 +22,7 @@
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
-            "consent_status": c.status.value if c else "NOT_GRANTED",
+            "consent_status": c.status.value if c else "XXNOT_GRANTEDXX",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
```

### `x__consent_view__mutmut_66` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_66: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -22,7 +22,7 @@
             "previous_visit": bool(rel and rel.has_previous_visit),
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
-            "consent_status": c.status.value if c else "NOT_GRANTED",
+            "consent_status": c.status.value if c else "not_granted",
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
```

### `x__consent_view__mutmut_70` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_70: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -23,7 +23,7 @@
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
-            "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
+            "granted_at": c.granted_at.isoformat() if (c and c.granted_at) or True else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
             "access_reason": decision.reason,
```

### `x__consent_view__mutmut_71` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_71: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -23,7 +23,7 @@
             "first_visit_date": rel.first_visit_date.isoformat() if rel and rel.first_visit_date else None,
             "last_visit_date": rel.last_visit_date.isoformat() if rel and rel.last_visit_date else None,
             "consent_status": c.status.value if c else "NOT_GRANTED",
-            "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
+            "granted_at": c.granted_at.isoformat() if c or c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
             "access_reason": decision.reason,
```

### `x__consent_view__mutmut_79` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_79: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -26,6 +26,6 @@
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
-            "access_reason": decision.reason,
+            "XXaccess_reasonXX": decision.reason,
         })
     return out
```

### `x__consent_view__mutmut_80` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_80: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -26,6 +26,6 @@
             "granted_at": c.granted_at.isoformat() if c and c.granted_at else None,
             "revoked_at": c.revoked_at.isoformat() if c and c.revoked_at else None,
             "has_access": decision.granted,
-            "access_reason": decision.reason,
+            "ACCESS_REASON": decision.reason,
         })
     return out
```

### `x__consent_view__mutmut_9` (survived)

```diff
# app.modules.records.router.x__consent_view__mutmut_9: survived
--- app/modules/records/router.py
+++ app/modules/records/router.py
@@ -4,7 +4,7 @@
 def _consent_view(db: Session, patient_id: str) -> list[dict]:
     doctors = db.scalars(select(Doctor).order_by(Doctor.id)).unique().all()
     rels = {r.doctor_id: r for r in db.scalars(
-        select(DoctorPatientRelationship).where(DoctorPatientRelationship.patient_id == patient_id))}
+        select(DoctorPatientRelationship).where(DoctorPatientRelationship.patient_id != patient_id))}
     consents = {c.doctor_id: c for c in db.scalars(
         select(PatientDoctorConsent).where(PatientDoctorConsent.patient_id == patient_id))}
     out = []
```
