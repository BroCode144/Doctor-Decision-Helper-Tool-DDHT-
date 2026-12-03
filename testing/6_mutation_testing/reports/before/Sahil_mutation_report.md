# Mutation testing report: Sahil (Group 1)

**File under test:** `full-system/backend/app/modules/records/consent.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_consent_requests.py`, `tests/test_access_control.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 324 | 226 | 96 | 0 | 2 | 0 | **70.2%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `create_request` | 34 |
| `respond` | 18 |
| `set_consent` | 14 |
| `pending_for_patient` | 12 |
| `request_state` | 9 |
| `_latest` | 6 |
| `_pending` | 3 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__latest__mutmut_10` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_10: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,3 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
-        ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
+        ConsentRequest.patient_id == patient_id, ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
```

### `x__latest__mutmut_14` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_14: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
+    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(2))
```

### `x__latest__mutmut_2` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_2: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
+    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(None))
```

### `x__latest__mutmut_5` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_5: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
+    ).order_by(ConsentRequest.id.desc()).limit(1))
```

### `x__latest__mutmut_6` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_6: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-    ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
+    ).order_by(ConsentRequest.created_at.desc(), ).limit(1))
```

### `x__latest__mutmut_9` (survived)

```diff
# app.modules.records.consent.x__latest__mutmut_9: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _latest(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
-        ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
+        ConsentRequest.doctor_id == doctor_id,
     ).order_by(ConsentRequest.created_at.desc(), ConsentRequest.id.desc()).limit(1))
```

### `x__pending__mutmut_5` (survived)

```diff
# app.modules.records.consent.x__pending__mutmut_5: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _pending(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
-        ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
+        ConsentRequest.doctor_id == doctor_id,
         ConsentRequest.status == ConsentRequestStatus.PENDING))
```

### `x__pending__mutmut_6` (survived)

```diff
# app.modules.records.consent.x__pending__mutmut_6: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,3 @@
 def _pending(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
-        ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-        ConsentRequest.status == ConsentRequestStatus.PENDING))
+        ConsentRequest.patient_id == patient_id, ConsentRequest.status == ConsentRequestStatus.PENDING))
```

### `x__pending__mutmut_7` (survived)

```diff
# app.modules.records.consent.x__pending__mutmut_7: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,4 +1,4 @@
 def _pending(db: Session, patient_id: str, doctor_id: str) -> ConsentRequest | None:
     return db.scalar(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.doctor_id == doctor_id,
-        ConsentRequest.status == ConsentRequestStatus.PENDING))
+        ))
```

### `x_create_request__mutmut_10` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_10: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, None, "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_106` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_106: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -15,6 +15,6 @@
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
-           "Open Doctor access to allow or decline.", "/patient/consent")
+           "XXOpen Doctor access to allow or decline.XX", "/patient/consent")
     db.commit()
     return req
```

### `x_create_request__mutmut_107` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_107: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -15,6 +15,6 @@
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
-           "Open Doctor access to allow or decline.", "/patient/consent")
+           "open doctor access to allow or decline.", "/patient/consent")
     db.commit()
     return req
```

### `x_create_request__mutmut_108` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_108: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -15,6 +15,6 @@
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
-           "Open Doctor access to allow or decline.", "/patient/consent")
+           "OPEN DOCTOR ACCESS TO ALLOW OR DECLINE.", "/patient/consent")
     db.commit()
     return req
```

### `x_create_request__mutmut_11` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_11: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "PATIENT_NOT_FOUND", None)
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_12` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_12: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError("PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_13` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_13: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_14` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_14: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "PATIENT_NOT_FOUND", )
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_15` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_15: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(405, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_16` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_16: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "XXPATIENT_NOT_FOUNDXX", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_17` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_17: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "patient_not_found", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_18` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_18: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "PATIENT_NOT_FOUND", "XXPatient not found.XX")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_19` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_19: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "PATIENT_NOT_FOUND", "patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_20` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_20: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(404, "PATIENT_NOT_FOUND", "PATIENT NOT FOUND.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_26` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_26: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if patient is None or not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
-        raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
+        raise AppError(403, "DOCTOR_NOT_VERIFIED", None)
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
```

### `x_create_request__mutmut_30` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_30: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if patient is None or not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
-        raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
+        raise AppError(404, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
```

### `x_create_request__mutmut_33` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_33: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if patient is None or not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
-        raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
+        raise AppError(403, "DOCTOR_NOT_VERIFIED", "XXOnly verified doctors can request access.XX")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
```

### `x_create_request__mutmut_34` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_34: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if patient is None or not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
-        raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
+        raise AppError(403, "DOCTOR_NOT_VERIFIED", "only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
```

### `x_create_request__mutmut_35` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_35: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if patient is None or not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
-        raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
+        raise AppError(403, "DOCTOR_NOT_VERIFIED", "ONLY VERIFIED DOCTORS CAN REQUEST ACCESS.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
```

### `x_create_request__mutmut_40` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_40: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -5,7 +5,7 @@
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
-    state = request_state(db, doctor.id, patient_id, has_access=False)
+    state = request_state(db, doctor.id, patient_id, has_access=None)
     if state["status"] == ConsentRequestStatus.PENDING.value:
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
```

### `x_create_request__mutmut_51` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_51: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,7 +7,7 @@
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
-        raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
+        raise AppError(409, "REQUEST_PENDING", None)
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
```

### `x_create_request__mutmut_55` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_55: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,7 +7,7 @@
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
-        raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
+        raise AppError(410, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
```

### `x_create_request__mutmut_58` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_58: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,7 +7,7 @@
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
-        raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
+        raise AppError(409, "REQUEST_PENDING", "XXYou have already asked this patient. Wait for their answer.XX")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
```

### `x_create_request__mutmut_59` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_59: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,7 +7,7 @@
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
-        raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
+        raise AppError(409, "REQUEST_PENDING", "you have already asked this patient. wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
```

### `x_create_request__mutmut_6` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_6: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def create_request(db: Session, doctor: Doctor, patient_id: str, reason: str | None) -> ConsentRequest:
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
-    if patient is None or not patient.user.is_active:
+    if patient is None and not patient.user.is_active:
         raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
```

### `x_create_request__mutmut_60` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_60: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,7 +7,7 @@
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
     if state["status"] == ConsentRequestStatus.PENDING.value:
-        raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
+        raise AppError(409, "REQUEST_PENDING", "YOU HAVE ALREADY ASKED THIS PATIENT. WAIT FOR THEIR ANSWER.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
```

### `x_create_request__mutmut_66` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_66: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -10,7 +10,7 @@
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
-                       "The patient declined your last request. You can ask again after 7 days.",
+                       None,
                        retry_after=state["retry_after"])
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
```

### `x_create_request__mutmut_75` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_75: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -10,7 +10,7 @@
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
-                       "The patient declined your last request. You can ask again after 7 days.",
+                       "XXThe patient declined your last request. You can ask again after 7 days.XX",
                        retry_after=state["retry_after"])
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
```

### `x_create_request__mutmut_76` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_76: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -10,7 +10,7 @@
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
-                       "The patient declined your last request. You can ask again after 7 days.",
+                       "the patient declined your last request. you can ask again after 7 days.",
                        retry_after=state["retry_after"])
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
```

### `x_create_request__mutmut_77` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_77: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -10,7 +10,7 @@
         raise AppError(409, "REQUEST_PENDING", "You have already asked this patient. Wait for their answer.")
     if not state["can_request"]:
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
-                       "The patient declined your last request. You can ask again after 7 days.",
+                       "THE PATIENT DECLINED YOUR LAST REQUEST. YOU CAN ASK AGAIN AFTER 7 DAYS.",
                        retry_after=state["retry_after"])
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
```

### `x_create_request__mutmut_89` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_89: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -12,7 +12,7 @@
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
                        retry_after=state["retry_after"])
-    req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
+    req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "XXXX").strip()[:300] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
            "Open Doctor access to allow or decline.", "/patient/consent")
```

### `x_create_request__mutmut_9` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_9: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Doctor asks for access. The caller has checked the doctor has no access yet. Commits."""
     patient = db.get(Patient, patient_id)
     if patient is None or not patient.user.is_active:
-        raise AppError(404, "PATIENT_NOT_FOUND", "Patient not found.")
+        raise AppError(None, "PATIENT_NOT_FOUND", "Patient not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED or not doctor.user.is_active:
         raise AppError(403, "DOCTOR_NOT_VERIFIED", "Only verified doctors can request access.")
     state = request_state(db, doctor.id, patient_id, has_access=False)
```

### `x_create_request__mutmut_90` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_90: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -12,7 +12,7 @@
         raise AppError(409, "REQUEST_RECENTLY_DECLINED",
                        "The patient declined your last request. You can ask again after 7 days.",
                        retry_after=state["retry_after"])
-    req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
+    req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:301] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
            "Open Doctor access to allow or decline.", "/patient/consent")
```

### `x_create_request__mutmut_96` (survived)

```diff
# app.modules.records.consent.x_create_request__mutmut_96: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -15,6 +15,6 @@
     req = ConsentRequest(patient_id=patient_id, doctor_id=doctor.id, reason=(reason or "").strip()[:300] or None)
     db.add(req)
     notify(db, patient.user_id, "CONSENT_REQUESTED", f"{doctor.full_name} asked to see your health records",
-           "Open Doctor access to allow or decline.", "/patient/consent")
+           None, "/patient/consent")
     db.commit()
     return req
```

### `x_pending_for_patient__mutmut_17` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_17: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     ).order_by(ConsentRequest.created_at)).all()
     return [{
         "id": r.id,
-        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
+        "doctor": {"id": r.doctor.id, "XXnameXX": r.doctor.full_name, "specialization": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
```

### `x_pending_for_patient__mutmut_18` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_18: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     ).order_by(ConsentRequest.created_at)).all()
     return [{
         "id": r.id,
-        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
+        "doctor": {"id": r.doctor.id, "NAME": r.doctor.full_name, "specialization": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
```

### `x_pending_for_patient__mutmut_19` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_19: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     ).order_by(ConsentRequest.created_at)).all()
     return [{
         "id": r.id,
-        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
+        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "XXspecializationXX": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
```

### `x_pending_for_patient__mutmut_20` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_20: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     ).order_by(ConsentRequest.created_at)).all()
     return [{
         "id": r.id,
-        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
+        "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "SPECIALIZATION": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
```

### `x_pending_for_patient__mutmut_21` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_21: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -5,7 +5,7 @@
     return [{
         "id": r.id,
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
-                   "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
+                   "XXhospitalXX": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_22` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_22: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -5,7 +5,7 @@
     return [{
         "id": r.id,
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
-                   "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
+                   "HOSPITAL": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_23` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_23: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -5,7 +5,7 @@
     return [{
         "id": r.id,
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
-                   "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
+                   "hospital": r.doctor.hospital.name if (r.doctor.hospital) and False else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_24` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_24: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -5,7 +5,7 @@
     return [{
         "id": r.id,
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
-                   "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
+                   "hospital": r.doctor.hospital.name if (r.doctor.hospital) or True else None},
         "reason": r.reason,
         "requested_at": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_27` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_27: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,5 +7,5 @@
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
-        "requested_at": r.created_at.isoformat(),
+        "XXrequested_atXX": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_28` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_28: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -7,5 +7,5 @@
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
                    "hospital": r.doctor.hospital.name if r.doctor.hospital else None},
         "reason": r.reason,
-        "requested_at": r.created_at.isoformat(),
+        "REQUESTED_AT": r.created_at.isoformat(),
     } for r in rows]
```

### `x_pending_for_patient__mutmut_3` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_3: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def pending_for_patient(db: Session, patient_id: str) -> list[dict]:
     rows = db.scalars(select(ConsentRequest).where(
         ConsentRequest.patient_id == patient_id, ConsentRequest.status == ConsentRequestStatus.PENDING,
-    ).order_by(ConsentRequest.created_at)).all()
+    ).order_by(None)).all()
     return [{
         "id": r.id,
         "doctor": {"id": r.doctor.id, "name": r.doctor.full_name, "specialization": r.doctor.specialization,
```

### `x_pending_for_patient__mutmut_6` (survived)

```diff
# app.modules.records.consent.x_pending_for_patient__mutmut_6: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,6 +1,6 @@
 def pending_for_patient(db: Session, patient_id: str) -> list[dict]:
     rows = db.scalars(select(ConsentRequest).where(
-        ConsentRequest.patient_id == patient_id, ConsentRequest.status == ConsentRequestStatus.PENDING,
+        ConsentRequest.status == ConsentRequestStatus.PENDING,
     ).order_by(ConsentRequest.created_at)).all()
     return [{
         "id": r.id,
```

### `x_request_state__mutmut_13` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_13: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """What the doctor sees about asking this patient for access."""
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
-           "requested_at": last.created_at.isoformat() if last else None,
+           "XXrequested_atXX": last.created_at.isoformat() if last else None,
            "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
```

### `x_request_state__mutmut_14` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_14: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """What the doctor sees about asking this patient for access."""
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
-           "requested_at": last.created_at.isoformat() if last else None,
+           "REQUESTED_AT": last.created_at.isoformat() if last else None,
            "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
```

### `x_request_state__mutmut_15` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_15: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """What the doctor sees about asking this patient for access."""
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
-           "requested_at": last.created_at.isoformat() if last else None,
+           "requested_at": last.created_at.isoformat() if (last) and False else None,
            "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
```

### `x_request_state__mutmut_17` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_17: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -3,7 +3,7 @@
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
            "requested_at": last.created_at.isoformat() if last else None,
-           "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
+           "XXresponded_atXX": last.responded_at.isoformat() if last and last.responded_at else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
         return out
```

### `x_request_state__mutmut_18` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_18: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -3,7 +3,7 @@
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
            "requested_at": last.created_at.isoformat() if last else None,
-           "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
+           "RESPONDED_AT": last.responded_at.isoformat() if last and last.responded_at else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
         return out
```

### `x_request_state__mutmut_19` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_19: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -3,7 +3,7 @@
     last = _latest(db, patient_id, doctor_id)
     out = {"status": last.status.value if last else None,
            "requested_at": last.created_at.isoformat() if last else None,
-           "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
+           "responded_at": last.responded_at.isoformat() if (last and last.responded_at) and False else None,
            "can_request": False, "retry_after": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
         return out
```

### `x_request_state__mutmut_25` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_25: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     out = {"status": last.status.value if last else None,
            "requested_at": last.created_at.isoformat() if last else None,
            "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
-           "can_request": False, "retry_after": None}
+           "can_request": False, "XXretry_afterXX": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
         return out
     if last and last.status == ConsentRequestStatus.DECLINED and last.responded_at:
```

### `x_request_state__mutmut_26` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_26: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     out = {"status": last.status.value if last else None,
            "requested_at": last.created_at.isoformat() if last else None,
            "responded_at": last.responded_at.isoformat() if last and last.responded_at else None,
-           "can_request": False, "retry_after": None}
+           "can_request": False, "RETRY_AFTER": None}
     if has_access or (last and last.status == ConsentRequestStatus.PENDING):
         return out
     if last and last.status == ConsentRequestStatus.DECLINED and last.responded_at:
```

### `x_request_state__mutmut_35` (survived)

```diff
# app.modules.records.consent.x_request_state__mutmut_35: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -9,7 +9,7 @@
         return out
     if last and last.status == ConsentRequestStatus.DECLINED and last.responded_at:
         retry = last.responded_at + DECLINE_COOLDOWN
-        if retry > _now():
+        if retry >= _now():
             out["retry_after"] = retry.isoformat()
             return out
     out["can_request"] = True
```

### `x_respond__mutmut_10` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_10: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, None, "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_11` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_11: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "REQUEST_NOT_FOUND", None)
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_16` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_16: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "XXREQUEST_NOT_FOUNDXX", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_17` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_17: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "request_not_found", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_18` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_18: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "REQUEST_NOT_FOUND", "XXRequest not found.XX")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_19` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_19: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "REQUEST_NOT_FOUND", "request not found.")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_20` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_20: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -2,7 +2,7 @@
     """Patient approves (grants consent) or declines a pending request. Commits."""
     req = db.get(ConsentRequest, request_id)
     if req is None or req.patient_id != patient_id:
-        raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
+        raise AppError(404, "REQUEST_NOT_FOUND", "REQUEST NOT FOUND.")
     if req.status != ConsentRequestStatus.PENDING:
         raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
```

### `x_respond__mutmut_23` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_23: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, None, "This request has already been answered.")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_24` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_24: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "REQUEST_CLOSED", None)
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_29` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_29: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "XXREQUEST_CLOSEDXX", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_30` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_30: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "request_closed", "This request has already been answered.")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_31` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_31: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "REQUEST_CLOSED", "XXThis request has already been answered.XX")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_32` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_32: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "REQUEST_CLOSED", "this request has already been answered.")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_33` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_33: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -4,7 +4,7 @@
     if req is None or req.patient_id != patient_id:
         raise AppError(404, "REQUEST_NOT_FOUND", "Request not found.")
     if req.status != ConsentRequestStatus.PENDING:
-        raise AppError(409, "REQUEST_CLOSED", "This request has already been answered.")
+        raise AppError(409, "REQUEST_CLOSED", "THIS REQUEST HAS ALREADY BEEN ANSWERED.")
     patient = db.get(Patient, patient_id)
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
```

### `x_respond__mutmut_52` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_52: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -9,7 +9,7 @@
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
         notify(db, req.doctor.user_id, "CONSENT_APPROVED", f"{patient.full_name} allowed you to see their records",
-               link=f"/doctor/patients/{patient_id}")
+               link=None)
     else:
         req.status, req.responded_at = ConsentRequestStatus.DECLINED, _now()
         notify(db, req.doctor.user_id, "CONSENT_DECLINED", f"{patient.full_name} declined your access request",
```

### `x_respond__mutmut_57` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_57: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -9,7 +9,7 @@
     if approve:
         set_consent(db, patient_id, req.doctor_id, grant=True)  # also marks the request APPROVED
         notify(db, req.doctor.user_id, "CONSENT_APPROVED", f"{patient.full_name} allowed you to see their records",
-               link=f"/doctor/patients/{patient_id}")
+               )
     else:
         req.status, req.responded_at = ConsentRequestStatus.DECLINED, _now()
         notify(db, req.doctor.user_id, "CONSENT_DECLINED", f"{patient.full_name} declined your access request",
```

### `x_respond__mutmut_65` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_65: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -13,6 +13,6 @@
     else:
         req.status, req.responded_at = ConsentRequestStatus.DECLINED, _now()
         notify(db, req.doctor.user_id, "CONSENT_DECLINED", f"{patient.full_name} declined your access request",
-               link=f"/doctor/patients/{patient_id}")
+               link=None)
     db.commit()
     return req
```

### `x_respond__mutmut_70` (survived)

```diff
# app.modules.records.consent.x_respond__mutmut_70: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -13,6 +13,6 @@
     else:
         req.status, req.responded_at = ConsentRequestStatus.DECLINED, _now()
         notify(db, req.doctor.user_id, "CONSENT_DECLINED", f"{patient.full_name} declined your access request",
-               link=f"/doctor/patients/{patient_id}")
+               )
     db.commit()
     return req
```

### `x_set_consent__mutmut_10` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_10: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_11` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_11: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", )
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_12` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_12: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(405, "DOCTOR_NOT_FOUND", "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_13` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_13: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "XXDOCTOR_NOT_FOUNDXX", "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_14` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_14: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "doctor_not_found", "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_15` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_15: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "XXDoctor not found.XX")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_16` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_16: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_17` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_17: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "DOCTOR NOT FOUND.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_32` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_32: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -6,7 +6,7 @@
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
     if row is None:
-        row = PatientDoctorConsent(patient_id=patient_id, doctor_id=doctor_id, status=ConsentStatus.REVOKED)
+        row = PatientDoctorConsent(patient_id=patient_id, doctor_id=doctor_id, status=None)
         db.add(row)
     if grant:
         row.status, row.granted_at, row.revoked_at = ConsentStatus.GRANTED, now, None
```

### `x_set_consent__mutmut_35` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_35: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -6,7 +6,7 @@
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
     if row is None:
-        row = PatientDoctorConsent(patient_id=patient_id, doctor_id=doctor_id, status=ConsentStatus.REVOKED)
+        row = PatientDoctorConsent(patient_id=patient_id, doctor_id=doctor_id, )
         db.add(row)
     if grant:
         row.status, row.granted_at, row.revoked_at = ConsentStatus.GRANTED, now, None
```

### `x_set_consent__mutmut_6` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_6: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(None, "DOCTOR_NOT_FOUND", "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_7` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_7: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, None, "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_8` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_8: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", None)
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```

### `x_set_consent__mutmut_9` (survived)

```diff
# app.modules.records.consent.x_set_consent__mutmut_9: survived
--- app/modules/records/consent.py
+++ app/modules/records/consent.py
@@ -1,7 +1,7 @@
 def set_consent(db: Session, patient_id: str, doctor_id: str, grant: bool) -> PatientDoctorConsent:
     """Grant or revoke. Granting also closes the doctor's open request, if any. Commits."""
     if db.get(Doctor, doctor_id) is None:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError("DOCTOR_NOT_FOUND", "Doctor not found.")
     now = _now()
     row = db.scalar(select(PatientDoctorConsent).where(
         PatientDoctorConsent.patient_id == patient_id, PatientDoctorConsent.doctor_id == doctor_id))
```
