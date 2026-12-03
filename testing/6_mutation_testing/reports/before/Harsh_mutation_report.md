# Mutation testing report: Harsh (Group 3)

**File under test:** `full-system/backend/app/modules/appointments/service.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_appointments.py`, `tests/test_appointment_completion.py`, `tests/test_reschedule_cutoff.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 1331 | 746 | 583 | 0 | 2 | 0 | **56.1%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `book` | 60 |
| `add_time_off` | 54 |
| `reschedule` | 54 |
| `cancel` | 50 |
| `serialize_appointment` | 45 |
| `confirm` | 44 |
| `complete_appointment` | 40 |
| `replace_weekly_hours` | 38 |
| `list_appointments` | 30 |
| `mark_no_show` | 27 |
| `generate_slots` | 25 |
| `_insert` | 19 |
| `find_slot` | 19 |
| `get_for_participant` | 19 |
| `serialize_rule` | 16 |
| `bookable_doctor` | 11 |
| `_check_changeable` | 9 |
| `_require_doctor` | 6 |
| `record_visit` | 6 |
| `notify` | 5 |
| `_check_can_close` | 4 |
| `zone` | 2 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__check_can_close__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x__check_can_close__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_can_close(a: Appointment, verb: str) -> None:
     if a.status != AppointmentStatus.CONFIRMED:
         raise AppError(409, "INVALID_STATE", f"Only a confirmed appointment can be {verb} (this one is {a.status.value}).")
-    if a.start_at > now_utc():
+    if a.start_at >= now_utc():
         raise AppError(409, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")
```

### `x__check_can_close__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x__check_can_close__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if a.status != AppointmentStatus.CONFIRMED:
         raise AppError(409, "INVALID_STATE", f"Only a confirmed appointment can be {verb} (this one is {a.status.value}).")
     if a.start_at > now_utc():
-        raise AppError(409, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")
+        raise AppError(409, "NOT_STARTED", None)
```

### `x__check_can_close__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x__check_can_close__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if a.status != AppointmentStatus.CONFIRMED:
         raise AppError(409, "INVALID_STATE", f"Only a confirmed appointment can be {verb} (this one is {a.status.value}).")
     if a.start_at > now_utc():
-        raise AppError(409, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")
+        raise AppError(410, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")
```

### `x__check_can_close__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x__check_can_close__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_can_close(a: Appointment, verb: str) -> None:
     if a.status != AppointmentStatus.CONFIRMED:
-        raise AppError(409, "INVALID_STATE", f"Only a confirmed appointment can be {verb} (this one is {a.status.value}).")
+        raise AppError(409, "INVALID_STATE", None)
     if a.start_at > now_utc():
         raise AppError(409, "NOT_STARTED", f"An appointment can be {verb} only after its start time.")
```

### `x__check_changeable__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
     if appt.status not in CHANGEABLE:
-        raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
+        raise AppError(409, "invalid_state", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
     if appt.status not in CHANGEABLE:
         raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
-    if appt.start_at <= now_utc():
+    if appt.start_at < now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if appt.status not in CHANGEABLE:
         raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
+        raise AppError(409, None, f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if appt.status not in CHANGEABLE:
         raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
+        raise AppError(409, "APPOINTMENT_STARTED", None)
```

### `x__check_changeable__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if appt.status not in CHANGEABLE:
         raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
+        raise AppError(409, "XXAPPOINTMENT_STARTEDXX", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     if appt.status not in CHANGEABLE:
         raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
+        raise AppError(409, "appointment_started", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
     if appt.status not in CHANGEABLE:
-        raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
+        raise AppError(409, None, f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
     if appt.status not in CHANGEABLE:
-        raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
+        raise AppError(409, "INVALID_STATE", None)
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
```

### `x__check_changeable__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x__check_changeable__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def _check_changeable(user: User, appt: Appointment, verb: str) -> None:
     if appt.status not in CHANGEABLE:
-        raise AppError(409, "INVALID_STATE", f"This appointment can't be {verb} (it is {appt.status.value}).")
+        raise AppError(409, "XXINVALID_STATEXX", f"This appointment can't be {verb} (it is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", f"This appointment has already started and can't be {verb}.")
```

### `x__insert__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         db.rollback()
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
-            raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
+            raise AppError(409, "PATIENT_OVERLAP", "XXYou already have another appointment at this time.XX")
         if "ex_appointments_doctor_overlap" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         db.rollback()
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
-            raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
+            raise AppError(409, "PATIENT_OVERLAP", "you already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         db.rollback()
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
-            raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
+            raise AppError(409, "PATIENT_OVERLAP", "YOU ALREADY HAVE ANOTHER APPOINTMENT AT THIS TIME.")
         if "ex_appointments_doctor_overlap" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
-        if "ex_appointments_doctor_overlap" in text:
+        if "XXex_appointments_doctor_overlapXX" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
-        if "ex_appointments_doctor_overlap" in text:
+        if "EX_APPOINTMENTS_DOCTOR_OVERLAP" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_21` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_21: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
-        if "ex_appointments_doctor_overlap" in text:
+        if "ex_appointments_doctor_overlap" not in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_22` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_22: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(None, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, None, "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "SLOT_UNAVAILABLE", None)
         raise
```

### `x__insert__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError("SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "SLOT_UNAVAILABLE", )
         raise
```

### `x__insert__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(410, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "XXSLOT_UNAVAILABLEXX", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "slot_unavailable", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__insert__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "SLOT_UNAVAILABLE", "XXSorry, that slot was just taken. Please pick another one.XX")
         raise
```

### `x__insert__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "SLOT_UNAVAILABLE", "sorry, that slot was just taken. please pick another one.")
         raise
```

### `x__insert__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
         if "ex_appointments_patient_overlap" in text:
             raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
         if "ex_appointments_doctor_overlap" in text:
-            raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
+            raise AppError(409, "SLOT_UNAVAILABLE", "SORRY, THAT SLOT WAS JUST TAKEN. PLEASE PICK ANOTHER ONE.")
         raise
```

### `x__insert__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x__insert__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         db.rollback()
         text = str(exc.orig)
         if "ex_appointments_patient_overlap" in text:
-            raise AppError(409, "PATIENT_OVERLAP", "You already have another appointment at this time.")
+            raise AppError(409, "PATIENT_OVERLAP", None)
         if "ex_appointments_doctor_overlap" in text:
             raise AppError(409, "SLOT_UNAVAILABLE", "Sorry, that slot was just taken. Please pick another one.")
         raise
```

### `x__require_doctor__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
-    if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
+    if user.role != Role.DOCTOR or not user.doctor and user.doctor.id != a.doctor_id:
         raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
```

### `x__require_doctor__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
     if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
-        raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
+        raise AppError(403, "XXFORBIDDENXX", f"Only the assigned doctor can {verb}.")
```

### `x__require_doctor__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
     if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
-        raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
+        raise AppError(403, "forbidden", f"Only the assigned doctor can {verb}.")
```

### `x__require_doctor__mutmut_2` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_2: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
-    if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
+    if user.role != Role.DOCTOR and not user.doctor or user.doctor.id != a.doctor_id:
         raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
```

### `x__require_doctor__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
     if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
-        raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
+        raise AppError(403, None, f"Only the assigned doctor can {verb}.")
```

### `x__require_doctor__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x__require_doctor__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,3 +1,3 @@
 def _require_doctor(user: User, a: Appointment, verb: str) -> None:
     if user.role != Role.DOCTOR or not user.doctor or user.doctor.id != a.doctor_id:
-        raise AppError(403, "FORBIDDEN", f"Only the assigned doctor can {verb}.")
+        raise AppError(403, "FORBIDDEN", None)
```

### `x_add_time_off__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "invalid_dates", "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "INVALID_DATES", "XXThe start date must be on or before the end date.XX")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "INVALID_DATES", "the start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "INVALID_DATES", "THE START DATE MUST BE ON OR BEFORE THE END DATE.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
         raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
-    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
+    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=None)
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
```

### `x_add_time_off__mutmut_2` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_2: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(None, "INVALID_DATES", "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_22` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_22: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
         raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
-    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
+    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, )
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
```

### `x_add_time_off__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
         raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
-    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
+    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() and None)
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
```

### `x_add_time_off__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
         raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
-    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
+    row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "XXXX").strip() or None)
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
```

### `x_add_time_off__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,10 +5,7 @@
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
-    clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+    clashes = None
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(None))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, None, "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
+        None, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
```

### `x_add_time_off__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
+        Appointment.doctor_id == user.doctor.id, None,
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
```

### `x_add_time_off__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,8 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+        None).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
+        Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
```

### `x_add_time_off__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,8 +6,7 @@
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
+        Appointment.doctor_id == user.doctor.id, and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
```

### `x_add_time_off__mutmut_35` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_35: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,8 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+        ).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
-    clashes = db.scalar(select(Appointment.id).where(
+    clashes = db.scalar(select(None).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
```

### `x_add_time_off__mutmut_37` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_37: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     db.add(row)
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
-        Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
+        Appointment.doctor_id != user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
```

### `x_add_time_off__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
+        and_(None,
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
```

### `x_add_time_off__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "INVALID_DATES", None)
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_40` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_40: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             None)).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_41` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_41: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,8 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+        and_(Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             )).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_43` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_43: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
+        and_(Appointment.start_at > datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
```

### `x_add_time_off__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
+        and_(Appointment.start_at >= datetime.combine(start, time.min, None),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
```

### `x_add_time_off__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     db.commit()
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
-        and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
+        and_(Appointment.start_at >= datetime.combine(start, time.min, ),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
```

### `x_add_time_off__mutmut_5` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_5: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError("INVALID_DATES", "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at <= datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_53` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_53: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, None))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, ))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end - timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_59` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_59: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end + timedelta(days=2), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_60` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_60: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     clashes = db.scalar(select(Appointment.id).where(
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
-             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
+             Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(2))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
```

### `x_add_time_off__mutmut_63` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_63: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=None, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type=None,
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_65` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_65: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=None, reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_66` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_66: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=str(row.id), reason=None, request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_67` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_67: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=str(row.id), reason=f"{start}..{end}", request=None)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "INVALID_DATES", )
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_70` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_70: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_71` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_71: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,6 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_72` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_72: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_73` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_73: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=str(row.id), request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_74` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_74: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=str(row.id), reason=f"{start}..{end}", )
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_75` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_75: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="XXtime_offXX",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_76` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_76: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         Appointment.doctor_id == user.doctor.id, Appointment.status.in_(ACTIVE),
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="TIME_OFF",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_77` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_77: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
         and_(Appointment.start_at >= datetime.combine(start, time.min, timezone.utc),
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
-          resource_id=str(row.id), reason=f"{start}..{end}", request=request)
+          resource_id=str(None), reason=f"{start}..{end}", request=request)
     row.has_existing_appointments = bool(clashes)
     return row
```

### `x_add_time_off__mutmut_78` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_78: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
-    row.has_existing_appointments = bool(clashes)
+    row.has_existing_appointments = None
     return row
```

### `x_add_time_off__mutmut_79` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_79: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
              Appointment.start_at < datetime.combine(end + timedelta(days=1), time.min, timezone.utc))).limit(1))
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="time_off",
           resource_id=str(row.id), reason=f"{start}..{end}", request=request)
-    row.has_existing_appointments = bool(clashes)
+    row.has_existing_appointments = bool(None)
     return row
```

### `x_add_time_off__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(423, "INVALID_DATES", "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_add_time_off__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x_add_time_off__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def add_time_off(db: Session, user: User, start: date, end: date, reason: str | None,
                  request: Request | None = None) -> DoctorTimeOff:
     if start > end:
-        raise AppError(422, "INVALID_DATES", "The start date must be on or before the end date.")
+        raise AppError(422, "XXINVALID_DATESXX", "The start date must be on or before the end date.")
     row = DoctorTimeOff(doctor_id=user.doctor.id, start_date=start, end_date=end, reason=(reason or "").strip() or None)
     db.add(row)
     db.commit()
```

### `x_book__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
-    if user.role != Role.PATIENT or user.patient is None:
+    if user.role != Role.PATIENT and user.patient is None:
         raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
```

### `x_book__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(404, "FORBIDDEN_ROLE", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_100` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_100: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, doctor.user_id, None, f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_101` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_101: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, doctor.user_id, "URGENT_BOOKING", None,
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_102` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_102: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   None, f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_103` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_103: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   "Warning signs were ticked when booking. Please review now.", None)
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_104` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_104: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_105` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_105: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_106` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_106: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, doctor.user_id, f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_107` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_107: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,8 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+            notify(db, doctor.user_id, "URGENT_BOOKING", "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_108` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_108: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_109` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_109: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   "Warning signs were ticked when booking. Please review now.", )
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "XXFORBIDDEN_ROLEXX", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_110` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_110: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, doctor.user_id, "XXURGENT_BOOKINGXX", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_111` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_111: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, doctor.user_id, "urgent_booking", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_112` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_112: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   "XXWarning signs were ticked when booking. Please review now.XX", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_113` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_113: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   "warning signs were ticked when booking. please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_114` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_114: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
             notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
-                   "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
+                   "WARNING SIGNS WERE TICKED WHEN BOOKING. PLEASE REVIEW NOW.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_book__mutmut_118` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_118: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
-    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=None, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_119` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_119: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
-    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "forbidden_role", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_120` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_120: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,6 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+          resource_type=None, resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_122` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_122: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,6 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+          resource_type="appointment", resource_id=appt.id, reason=None,
           request=request)
     return appt
```

### `x_book__mutmut_123` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_123: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -25,5 +25,5 @@
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
-          request=request)
+          request=None)
     return appt
```

### `x_book__mutmut_126` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_126: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
-    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_127` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_127: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,6 @@
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
-    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+    audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_128` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_128: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,6 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+          resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "FORBIDDEN_ROLE", "XXOnly patients can book appointments.XX")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_130` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_130: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,5 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
-          request=request)
+          resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_book__mutmut_131` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_131: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -25,5 +25,5 @@
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
-          request=request)
+          )
     return appt
```

### `x_book__mutmut_132` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_132: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,6 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+          resource_type="XXappointmentXX", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_133` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_133: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,6 +24,6 @@
     db.commit()
     db.refresh(appt)
     audit(Action.APPOINTMENT_REQUESTED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
+          resource_type="APPOINTMENT", resource_id=appt.id, reason=f"doctor={doctor.id}; start={appt.start_at.isoformat()}",
           request=request)
     return appt
```

### `x_book__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "FORBIDDEN_ROLE", "only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "FORBIDDEN_ROLE", "ONLY PATIENTS CAN BOOK APPOINTMENTS.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     doctor = bookable_doctor(db, doctor_id)
     slot = find_slot(db, doctor.id, start_at)
     appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
-                       status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
+                       status=None, reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
```

### `x_book__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     slot = find_slot(db, doctor.id, start_at)
     appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
-                       patient_timezone=patient_timezone, created_by_user_id=user.id)
+                       patient_timezone=None, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
```

### `x_book__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(None, "FORBIDDEN_ROLE", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     doctor = bookable_doctor(db, doctor_id)
     slot = find_slot(db, doctor.id, start_at)
     appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
-                       status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
+                       reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
```

### `x_book__mutmut_44` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_44: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     slot = find_slot(db, doctor.id, start_at)
     appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
-                       patient_timezone=patient_timezone, created_by_user_id=user.id)
+                       created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
```

### `x_book__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     doctor = bookable_doctor(db, doctor_id)
     slot = find_slot(db, doctor.id, start_at)
     appt = Appointment(patient_id=user.patient.id, doctor_id=doctor.id, start_at=slot.start_at, end_at=slot.end_at,
-                       status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
+                       status=AppointmentStatus.REQUESTED, reason=(reason or "XXXX").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
```

### `x_book__mutmut_5` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_5: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, None, "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_58` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_58: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
-           f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
+           f"{user.full_name} requested an online consultation.", None)
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
```

### `x_book__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "FORBIDDEN_ROLE", None)
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_62` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_62: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,8 +10,7 @@
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
-    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
-           f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
+    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
```

### `x_book__mutmut_63` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_63: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
-           f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
+           f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
```

### `x_book__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
-           f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
+           f"{user.full_name} requested an online consultation.", )
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
```

### `x_book__mutmut_67` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_67: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
-    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
+    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "XXNew appointment requestXX",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
```

### `x_book__mutmut_68` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_68: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
-    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
+    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "new appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
```

### `x_book__mutmut_69` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_69: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                        status=AppointmentStatus.REQUESTED, reason=(reason or "").strip() or None,
                        patient_timezone=patient_timezone, created_by_user_id=user.id)
     _insert(db, appt)
-    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
+    notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "NEW APPOINTMENT REQUEST",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
```

### `x_book__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError("FORBIDDEN_ROLE", "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_74` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_74: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
-           f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
+           None, f"/patient/appointments?focus={appt.id}")
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_75` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_75: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
-           f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
+           f"Waiting for {doctor.full_name} to confirm.", None)
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "Only patients can book appointments.")
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_80` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_80: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
-           f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
+           f"/patient/appointments?focus={appt.id}")
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_81` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_81: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
     notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
-           f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
+           f"Waiting for {doctor.full_name} to confirm.", )
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_82` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_82: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
-    notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
+    notify(db, user.id, "XXAPPOINTMENT_REQUESTEDXX", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_83` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_83: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
     _insert(db, appt)
     notify(db, doctor.user_id, "APPOINTMENT_REQUESTED", "New appointment request",
            f"{user.full_name} requested an online consultation.", f"/doctor/appointments?focus={appt.id}")
-    notify(db, user.id, "APPOINTMENT_REQUESTED", "Appointment requested",
+    notify(db, user.id, "appointment_requested", "Appointment requested",
            f"Waiting for {doctor.full_name} to confirm.", f"/patient/appointments?focus={appt.id}")
     if answers is not None:
         from app.modules.booking import questionnaire  # avoids a circular import
```

### `x_book__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def book(db: Session, user: User, doctor_id: str, start_at: datetime, reason: str | None,
          patient_timezone: str | None, request: Request | None = None, answers: dict | None = None) -> Appointment:
     if user.role != Role.PATIENT or user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can book appointments.")
+        raise AppError(403, "FORBIDDEN_ROLE", )
     if patient_timezone:
         zone(patient_timezone)
     doctor = bookable_doctor(db, doctor_id)
```

### `x_book__mutmut_98` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_98: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(None, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_book__mutmut_99` (survived)

```diff
# app.modules.appointments.service.x_book__mutmut_99: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
 
         questionnaire.save(db, appt.patient_id, appt.id, answers)
         if answers["red_flags"]:  # no clinical details in the notification
-            notify(db, doctor.user_id, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
+            notify(db, None, "URGENT_BOOKING", f"Urgent: {user.full_name} reported warning signs",
                    "Warning signs were ticked when booking. Please review now.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     db.refresh(appt)
```

### `x_bookable_doctor__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, None, "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", None)
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "XXDOCTOR_NOT_FOUNDXX", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "doctor_not_found", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "XXDoctor not found.XX")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def bookable_doctor(db: Session, doctor_id: str) -> Doctor:
     doctor = db.get(Doctor, doctor_id)
     if doctor is None or not doctor.user.is_active:
-        raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
+        raise AppError(404, "DOCTOR_NOT_FOUND", "DOCTOR NOT FOUND.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
         raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,5 +3,5 @@
     if doctor is None or not doctor.user.is_active:
         raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
-        raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
+        raise AppError(409, None, "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,5 +3,5 @@
     if doctor is None or not doctor.user.is_active:
         raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
-        raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
+        raise AppError(409, "DOCTOR_NOT_BOOKABLE", None)
     return doctor
```

### `x_bookable_doctor__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,5 +3,5 @@
     if doctor is None or not doctor.user.is_active:
         raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
-        raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
+        raise AppError(409, "XXDOCTOR_NOT_BOOKABLEXX", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_bookable_doctor__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_bookable_doctor__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,5 +3,5 @@
     if doctor is None or not doctor.user.is_active:
         raise AppError(404, "DOCTOR_NOT_FOUND", "Doctor not found.")
     if doctor.verification_status != VerificationStatus.VERIFIED:
-        raise AppError(409, "DOCTOR_NOT_BOOKABLE", "This doctor is not verified yet and cannot be booked.")
+        raise AppError(409, "doctor_not_bookable", "This doctor is not verified yet and cannot be booked.")
     return doctor
```

### `x_cancel__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
-    _check_changeable(user, appt, "cancelled")
+    _check_changeable(None, appt, "cancelled")
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
```

### `x_cancel__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
     _check_changeable(user, appt, "cancelled")
     appt.status = AppointmentStatus.CANCELLED
-    appt.cancelled_at = now_utc()
+    appt.cancelled_at = None
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
```

### `x_cancel__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _check_changeable(user, appt, "cancelled")
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
-    appt.cancelled_by_user_id = user.id
+    appt.cancelled_by_user_id = None
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
```

### `x_cancel__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
-    appt.cancel_reason = (reason or "").strip()[:500] or None
+    appt.cancel_reason = None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
```

### `x_cancel__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
-    appt.cancel_reason = (reason or "").strip()[:500] or None
+    appt.cancel_reason = (reason or "").strip()[:500] and None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
```

### `x_cancel__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
-    appt.cancel_reason = (reason or "").strip()[:500] or None
+    appt.cancel_reason = (reason and "").strip()[:500] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
```

### `x_cancel__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
-    appt.cancel_reason = (reason or "").strip()[:500] or None
+    appt.cancel_reason = (reason or "XXXX").strip()[:500] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
```

### `x_cancel__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
-    appt.cancel_reason = (reason or "").strip()[:500] or None
+    appt.cancel_reason = (reason or "").strip()[:501] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
```

### `x_cancel__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(None, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, None, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, None, "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_21` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_21: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", None,
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_22` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_22: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
-               f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
+               None,
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
```

### `x_cancel__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
-               f"/patient/appointments?focus={appt.id}")
+               None)
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
```

### `x_cancel__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,8 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
-               f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
+        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
```

### `x_cancel__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,6 @@
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
-               f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
```

### `x_cancel__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     if user.role == Role.DOCTOR:
         notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
-               f"/patient/appointments?focus={appt.id}")
+               )
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
```

### `x_cancel__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
-    _check_changeable(user, appt, "cancelled")
+    _check_changeable(user, appt, None)
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
```

### `x_cancel__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "XXAPPOINTMENT_CANCELLEDXX", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "appointment_cancelled", "Appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "XXAppointment cancelled by the doctorXX",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "appointment cancelled by the doctor",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     appt.cancelled_by_user_id = user.id
     appt.cancel_reason = (reason or "").strip()[:500] or None
     if user.role == Role.DOCTOR:
-        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_CANCELLED", "APPOINTMENT CANCELLED BY THE DOCTOR",
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
```

### `x_cancel__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
-               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
+               None, f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
```

### `x_cancel__mutmut_40` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_40: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
-               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
+               f"{appt.patient.full_name} cancelled their appointment.", None)
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
```

### `x_cancel__mutmut_44` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_44: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,8 +9,7 @@
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
-               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
+        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
```

### `x_cancel__mutmut_45` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_45: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
-               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
+               f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
```

### `x_cancel__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
                f"/patient/appointments?focus={appt.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
-               f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
+               f"{appt.patient.full_name} cancelled their appointment.", )
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
```

### `x_cancel__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
+        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "XXAppointment cancelled by the patientXX",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_cancel__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
+        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_cancel__mutmut_51` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_51: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
                f"{appt.doctor.full_name} cancelled your appointment. You can book another time.",
                f"/patient/appointments?focus={appt.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
+        notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "APPOINTMENT CANCELLED BY THE PATIENT",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_cancel__mutmut_54` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_54: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,6 +12,6 @@
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=None, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_55` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_55: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,6 +12,6 @@
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type=None, resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", resource_id=None, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_58` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_58: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", resource_id=appt.id, reason=None, request=request)
     return appt
```

### `x_cancel__mutmut_59` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_59: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=None)
     return appt
```

### `x_cancel__mutmut_62` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_62: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,6 +12,6 @@
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_63` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_63: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,6 +12,5 @@
         notify(db, appt.doctor.user_id, "APPOINTMENT_CANCELLED", "Appointment cancelled by the patient",
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+    audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_65` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_65: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_66` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_66: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_cancel__mutmut_67` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_67: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", )
     return appt
```

### `x_cancel__mutmut_68` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_68: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="XXappointmentXX", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_69` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_69: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,5 +13,5 @@
                f"{appt.patient.full_name} cancelled their appointment.", f"/doctor/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CANCELLED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
+          resource_type="APPOINTMENT", resource_id=appt.id, reason=f"by {user.role.value}", request=request)
     return appt
```

### `x_cancel__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
-    _check_changeable(user, appt, "cancelled")
+    _check_changeable(user, appt, "XXcancelledXX")
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
```

### `x_cancel__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_cancel__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def cancel(db: Session, user: User, appt: Appointment, reason: str | None, request: Request | None = None) -> Appointment:
-    _check_changeable(user, appt, "cancelled")
+    _check_changeable(user, appt, "CANCELLED")
     appt.status = AppointmentStatus.CANCELLED
     appt.cancelled_at = now_utc()
     appt.cancelled_by_user_id = user.id
```

### `x_complete_appointment__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
     _require_doctor(user, a, "mark this appointment as completed")
-    _check_can_close(a, "marked completed")
+    _check_can_close(a, None)
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
```

### `x_complete_appointment__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
     _require_doctor(user, a, "mark this appointment as completed")
-    _check_can_close(a, "marked completed")
+    _check_can_close(a, "XXmarked completedXX")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
```

### `x_complete_appointment__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
     _require_doctor(user, a, "mark this appointment as completed")
-    _check_can_close(a, "marked completed")
+    _check_can_close(a, "MARKED COMPLETED")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
```

### `x_complete_appointment__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     _require_doctor(user, a, "mark this appointment as completed")
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
-    tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
+    tz = None
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
```

### `x_complete_appointment__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     _require_doctor(user, a, "mark this appointment as completed")
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
-    tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
+    tz = zone(a.patient_timezone) if (a.patient_timezone) and False else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
```

### `x_complete_appointment__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     _require_doctor(user, a, "mark this appointment as completed")
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
-    tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
+    tz = zone(a.patient_timezone) if (a.patient_timezone) or True else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
```

### `x_complete_appointment__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
-    record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
+    record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(None).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_complete_appointment__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
-    _require_doctor(user, a, "mark this appointment as completed")
+    _require_doctor(user, a, None)
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
```

### `x_complete_appointment__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
-           f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
+           None, f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_complete_appointment__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
-           f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
+           f"Your consultation with {a.doctor.full_name} has been marked as completed.", None)
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_complete_appointment__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
-           f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
+           f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_complete_appointment__mutmut_40` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_40: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
-           f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
+           f"Your consultation with {a.doctor.full_name} has been marked as completed.", )
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_complete_appointment__mutmut_41` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_41: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
-    notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
+    notify(db, a.patient.user_id, "XXCONSULTATION_COMPLETEDXX", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
```

### `x_complete_appointment__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
     record_visit(db, a.doctor_id, a.patient_id, a.start_at.astimezone(tz).date())
-    notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
+    notify(db, a.patient.user_id, "consultation_completed", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
```

### `x_complete_appointment__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=None, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
```

### `x_complete_appointment__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
```

### `x_complete_appointment__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type=None, resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_52` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_52: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="appointment", resource_id=a.id, request=None)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_55` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_55: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
```

### `x_complete_appointment__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,8 +8,7 @@
     notify(db, a.patient.user_id, "CONSULTATION_COMPLETED", "Consultation completed",
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+    audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_59` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_59: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="appointment", resource_id=a.id, )
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_60` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_60: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="XXappointmentXX", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_61` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_61: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
            f"Your consultation with {a.doctor.full_name} has been marked as completed.", f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="APPOINTMENT", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
```

### `x_complete_appointment__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
-    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=None, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_65` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_65: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
-    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_66` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_66: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,6 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+          resource_type=None, resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_67` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_67: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,6 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+          resource_type="doctor_patient_relationship", resource_id=None,
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_68` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_68: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,5 +12,5 @@
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
-          reason=f"completed appointment {a.id}", request=request)
+          reason=None, request=request)
     return a
```

### `x_complete_appointment__mutmut_69` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_69: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,5 +12,5 @@
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
-          reason=f"completed appointment {a.id}", request=request)
+          reason=f"completed appointment {a.id}", request=None)
     return a
```

### `x_complete_appointment__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
-    _require_doctor(user, a, "mark this appointment as completed")
+    _require_doctor(user, a, "XXmark this appointment as completedXX")
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
```

### `x_complete_appointment__mutmut_72` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_72: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
-    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.VISIT_RECORDED, Result.SUCCESS, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_73` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_73: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,6 @@
     db.commit()
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
-    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+    audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_74` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_74: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,6 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+          resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_75` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_75: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,5 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
-          reason=f"completed appointment {a.id}", request=request)
+          resource_type="doctor_patient_relationship", reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_76` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_76: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,5 +12,5 @@
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
-          reason=f"completed appointment {a.id}", request=request)
+          request=request)
     return a
```

### `x_complete_appointment__mutmut_77` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_77: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,5 +12,5 @@
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
-          reason=f"completed appointment {a.id}", request=request)
+          reason=f"completed appointment {a.id}", )
     return a
```

### `x_complete_appointment__mutmut_78` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_78: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,6 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+          resource_type="XXdoctor_patient_relationshipXX", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_79` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_79: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,6 +11,6 @@
     audit(Action.CONSULTATION_COMPLETED, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     audit(Action.VISIT_RECORDED, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="doctor_patient_relationship", resource_id=f"{a.doctor_id}:{a.patient_id}",
+          resource_type="DOCTOR_PATIENT_RELATIONSHIP", resource_id=f"{a.doctor_id}:{a.patient_id}",
           reason=f"completed appointment {a.id}", request=request)
     return a
```

### `x_complete_appointment__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_complete_appointment__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def complete_appointment(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     """The consultation took place: COMPLETED + previous visit recorded (audited)."""
-    _require_doctor(user, a, "mark this appointment as completed")
+    _require_doctor(user, a, "MARK THIS APPOINTMENT AS COMPLETED")
     _check_can_close(a, "marked completed")
     a.status = AppointmentStatus.COMPLETED
     tz = zone(a.patient_timezone) if a.patient_timezone else timezone.utc
```

### `x_confirm__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "XXFORBIDDENXX", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "forbidden", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "FORBIDDEN", "XXOnly the assigned doctor can confirm this appointment.XX")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "FORBIDDEN", "only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "FORBIDDEN", "ONLY THE ASSIGNED DOCTOR CAN CONFIRM THIS APPOINTMENT.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
         raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
-        raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
+        raise AppError(409, None, f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
```

### `x_confirm__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
         raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
-        raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
+        raise AppError(409, "INVALID_STATE", None)
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
```

### `x_confirm__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
         raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
-        raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
+        raise AppError(409, "XXINVALID_STATEXX", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
```

### `x_confirm__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
         raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
-        raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
+        raise AppError(409, "invalid_state", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
```

### `x_confirm__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
         raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
-    if appt.start_at <= now_utc():
+    if appt.start_at < now_utc():
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
```

### `x_confirm__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(None, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, None, "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "APPOINTMENT_STARTED", None)
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError("APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "APPOINTMENT_STARTED", )
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(410, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "XXAPPOINTMENT_STARTEDXX", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_35` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_35: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "appointment_started", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "APPOINTMENT_STARTED", "XXThis appointment time has already passed.XX")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_37` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_37: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "APPOINTMENT_STARTED", "this appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_38` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_38: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
-        raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
+        raise AppError(409, "APPOINTMENT_STARTED", "THIS APPOINTMENT TIME HAS ALREADY PASSED.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
```

### `x_confirm__mutmut_45` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_45: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
-           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
+           None, f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
```

### `x_confirm__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
-           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
+           f"{appt.doctor.full_name} confirmed your appointment.", None)
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
```

### `x_confirm__mutmut_5` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_5: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, None, "Only the assigned doctor can confirm this appointment.")
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,8 +7,7 @@
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
-    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
-           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
+    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
```

### `x_confirm__mutmut_51` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_51: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
-           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
+           f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
```

### `x_confirm__mutmut_52` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_52: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
-           f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
+           f"{appt.doctor.full_name} confirmed your appointment.", )
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
```

### `x_confirm__mutmut_55` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_55: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
-    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
+    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "XXAppointment confirmedXX",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_confirm__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
-    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
+    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "appointment confirmed",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_confirm__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         raise AppError(409, "APPOINTMENT_STARTED", "This appointment time has already passed.")
     appt.status = AppointmentStatus.CONFIRMED
     appt.confirmed_at = now_utc()
-    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
+    notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "APPOINTMENT CONFIRMED",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_confirm__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def confirm(db: Session, user: User, appt: Appointment, request: Request | None = None) -> Appointment:
     if user.role != Role.DOCTOR or appt.doctor_id != user.doctor.id:
-        raise AppError(403, "FORBIDDEN", "Only the assigned doctor can confirm this appointment.")
+        raise AppError(403, "FORBIDDEN", None)
     if appt.status != AppointmentStatus.REQUESTED:
         raise AppError(409, "INVALID_STATE", f"Only requested appointments can be confirmed (this one is {appt.status.value}).")
     if appt.start_at <= now_utc():
```

### `x_confirm__mutmut_60` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_60: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=None, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_61` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_61: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_62` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_62: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type=None, resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_63` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_63: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="appointment", resource_id=None, request=request)
     return appt
```

### `x_confirm__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="appointment", resource_id=appt.id, request=None)
     return appt
```

### `x_confirm__mutmut_67` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_67: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,6 @@
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_68` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_68: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,6 +10,5 @@
     notify(db, appt.patient.user_id, "APPOINTMENT_CONFIRMED", "Appointment confirmed",
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
-    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+    audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, resource_type="appointment", resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_69` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_69: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_70` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_70: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="appointment", request=request)
     return appt
```

### `x_confirm__mutmut_71` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_71: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="appointment", resource_id=appt.id, )
     return appt
```

### `x_confirm__mutmut_72` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_72: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="XXappointmentXX", resource_id=appt.id, request=request)
     return appt
```

### `x_confirm__mutmut_73` (survived)

```diff
# app.modules.appointments.service.x_confirm__mutmut_73: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,5 +11,5 @@
            f"{appt.doctor.full_name} confirmed your appointment.", f"/patient/appointments?focus={appt.id}")
     db.commit()
     audit(Action.APPOINTMENT_CONFIRMED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=appt.id, request=request)
+          resource_type="APPOINTMENT", resource_id=appt.id, request=request)
     return appt
```

### `x_find_slot__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "timezone_required", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "TIMEZONE_REQUIRED", "XXstart_at must include a time zone (e.g. 2026-11-02T04:30:00Z).XX")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02t04:30:00z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "TIMEZONE_REQUIRED", "START_AT MUST INCLUDE A TIME ZONE (E.G. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
         raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
-    start_at = start_at.astimezone(timezone.utc)
+    start_at = start_at.astimezone(None)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
             return slot
```

### `x_find_slot__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if start_at.tzinfo is None:
         raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
-    for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
+    for slot in generate_slots(db, doctor_id, ignore_appointment_id=None):
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
```

### `x_find_slot__mutmut_2` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_2: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(None, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_21` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_21: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     if start_at.tzinfo is None:
         raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
-    for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
+    for slot in generate_slots(db, doctor_id, ):
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
```

### `x_find_slot__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,4 +6,4 @@
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
-                   "That time is not available any more. Please pick another slot.")
+                   None)
```

### `x_find_slot__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, None, "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,4 +6,4 @@
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
-                   "That time is not available any more. Please pick another slot.")
+                   "XXThat time is not available any more. Please pick another slot.XX")
```

### `x_find_slot__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,4 +6,4 @@
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
-                   "That time is not available any more. Please pick another slot.")
+                   "that time is not available any more. please pick another slot.")
```

### `x_find_slot__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,4 +6,4 @@
         if slot.start_at == start_at:
             return slot
     raise AppError(409, "SLOT_UNAVAILABLE",
-                   "That time is not available any more. Please pick another slot.")
+                   "THAT TIME IS NOT AVAILABLE ANY MORE. PLEASE PICK ANOTHER SLOT.")
```

### `x_find_slot__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "TIMEZONE_REQUIRED", None)
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_5` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_5: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError("TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "TIMEZONE_REQUIRED", )
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(423, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_find_slot__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x_find_slot__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def find_slot(db: Session, doctor_id: str, start_at: datetime, ignore_appointment_id: str | None = None) -> Slot:
     if start_at.tzinfo is None:
-        raise AppError(422, "TIMEZONE_REQUIRED", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
+        raise AppError(422, "XXTIMEZONE_REQUIREDXX", "start_at must include a time zone (e.g. 2026-11-02T04:30:00Z).")
     start_at = start_at.astimezone(timezone.utc)
     for slot in generate_slots(db, doctor_id, ignore_appointment_id=ignore_appointment_id):
         if slot.start_at == start_at:
```

### `x_generate_slots__mutmut_108` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_108: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -31,6 +31,6 @@
                     if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
                     start += step
-            day += timedelta(days=1)
+            day += timedelta(days=2)
     unique = {(s.start_at, s.end_at): s for s in slots}
     return sorted(unique.values(), key=lambda s: s.start_at)
```

### `x_generate_slots__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,8 +8,7 @@
     rules = list(db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)))
     if not rules:
         return []
-    time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
-                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
+    time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
```

### `x_generate_slots__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
     if not rules:
         return []
     time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
-                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
+                                                          )))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
```

### `x_generate_slots__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
     if not rules:
         return []
     time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
-                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
+                                                          DoctorTimeOff.end_date > (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
```

### `x_generate_slots__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
     if not rules:
         return []
     time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
-                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
+                                                          DoctorTimeOff.end_date >= (now + timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
```

### `x_generate_slots__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
     if not rules:
         return []
     time_off = list(db.scalars(select(DoctorTimeOff).where(DoctorTimeOff.doctor_id == doctor_id,
-                                                          DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
+                                                          DoctorTimeOff.end_date >= (now - timedelta(days=2)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
```

### `x_generate_slots__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
                                                           DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
-        Appointment.end_at > now, Appointment.start_at < horizon,
+        Appointment.start_at < horizon,
         *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
     )))
```

### `x_generate_slots__mutmut_43` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_43: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,8 +12,7 @@
                                                           DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
-        Appointment.end_at > now, Appointment.start_at < horizon,
-        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
+        Appointment.end_at > now, *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
     )))
 
     slots: list[Slot] = []
```

### `x_generate_slots__mutmut_44` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_44: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,8 +13,7 @@
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
-        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
-    )))
+        )))
 
     slots: list[Slot] = []
     for rule in rules:
```

### `x_generate_slots__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
                                                           DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
-        Appointment.end_at > now, Appointment.start_at < horizon,
+        Appointment.end_at >= now, Appointment.start_at < horizon,
         *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
     )))
```

### `x_generate_slots__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
                                                           DoctorTimeOff.end_date >= (now - timedelta(days=1)).date())))
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
-        Appointment.end_at > now, Appointment.start_at < horizon,
+        Appointment.end_at > now, Appointment.start_at <= horizon,
         *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
     )))
```

### `x_generate_slots__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
-        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
+        *( [Appointment.id != ignore_appointment_id] if (ignore_appointment_id) and False else [] ),
     )))
 
     slots: list[Slot] = []
```

### `x_generate_slots__mutmut_51` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_51: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
-        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
+        *( [Appointment.id != ignore_appointment_id] if (ignore_appointment_id) or True else [] ),
     )))
 
     slots: list[Slot] = []
```

### `x_generate_slots__mutmut_52` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_52: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     taken = list(db.scalars(select(Appointment).where(
         Appointment.doctor_id == doctor_id, Appointment.status.in_(ACTIVE),
         Appointment.end_at > now, Appointment.start_at < horizon,
-        *( [Appointment.id != ignore_appointment_id] if ignore_appointment_id else [] ),
+        *( [Appointment.id == ignore_appointment_id] if ignore_appointment_id else [] ),
     )))
 
     slots: list[Slot] = []
```

### `x_generate_slots__mutmut_54` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_54: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -18,7 +18,7 @@
 
     slots: list[Slot] = []
     for rule in rules:
-        tz = zone(rule.timezone)
+        tz = None
         day = now.astimezone(tz).date()
         last = horizon.astimezone(tz).date()
         while day <= last:
```

### `x_generate_slots__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
     slots: list[Slot] = []
     for rule in rules:
         tz = zone(rule.timezone)
-        day = now.astimezone(tz).date()
+        day = now.astimezone(None).date()
         last = horizon.astimezone(tz).date()
         while day <= last:
             if day.weekday() == rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
```

### `x_generate_slots__mutmut_59` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_59: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     for rule in rules:
         tz = zone(rule.timezone)
         day = now.astimezone(tz).date()
-        last = horizon.astimezone(tz).date()
+        last = horizon.astimezone(None).date()
         while day <= last:
             if day.weekday() == rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
                 start = datetime.combine(day, rule.start_time, tz)
```

### `x_generate_slots__mutmut_60` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_60: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
         tz = zone(rule.timezone)
         day = now.astimezone(tz).date()
         last = horizon.astimezone(tz).date()
-        while day <= last:
+        while day < last:
             if day.weekday() == rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
                 start = datetime.combine(day, rule.start_time, tz)
                 block_end = datetime.combine(day, rule.end_time, tz)
```

### `x_generate_slots__mutmut_62` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_62: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -22,7 +22,7 @@
         day = now.astimezone(tz).date()
         last = horizon.astimezone(tz).date()
         while day <= last:
-            if day.weekday() == rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
+            if day.weekday() != rule.weekday and not any(t.start_date <= day <= t.end_date for t in time_off):
                 start = datetime.combine(day, rule.start_time, tz)
                 block_end = datetime.combine(day, rule.end_time, tz)
                 step = timedelta(minutes=rule.slot_minutes)
```

### `x_generate_slots__mutmut_83` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_83: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,7 +26,7 @@
                 start = datetime.combine(day, rule.start_time, tz)
                 block_end = datetime.combine(day, rule.end_time, tz)
                 step = timedelta(minutes=rule.slot_minutes)
-                while start + step <= block_end:
+                while start - step <= block_end:
                     s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
                     if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
```

### `x_generate_slots__mutmut_84` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_84: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,7 +26,7 @@
                 start = datetime.combine(day, rule.start_time, tz)
                 block_end = datetime.combine(day, rule.end_time, tz)
                 step = timedelta(minutes=rule.slot_minutes)
-                while start + step <= block_end:
+                while start + step < block_end:
                     s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
                     if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
```

### `x_generate_slots__mutmut_87` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_87: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,7 +27,7 @@
                 block_end = datetime.combine(day, rule.end_time, tz)
                 step = timedelta(minutes=rule.slot_minutes)
                 while start + step <= block_end:
-                    s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
+                    s, e = start.astimezone(timezone.utc), (start + step).astimezone(None)
                     if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
                     start += step
```

### `x_generate_slots__mutmut_91` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_91: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
                 step = timedelta(minutes=rule.slot_minutes)
                 while start + step <= block_end:
                     s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
-                    if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
+                    if s >= now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
                     start += step
             day += timedelta(days=1)
```

### `x_generate_slots__mutmut_92` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_92: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
                 step = timedelta(minutes=rule.slot_minutes)
                 while start + step <= block_end:
                     s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
-                    if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
+                    if s > now and s <= horizon and not any(a.start_at < e and s < a.end_at for a in taken):
                         slots.append(Slot(s, e))
                     start += step
             day += timedelta(days=1)
```

### `x_generate_slots__mutmut_97` (survived)

```diff
# app.modules.appointments.service.x_generate_slots__mutmut_97: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
                 step = timedelta(minutes=rule.slot_minutes)
                 while start + step <= block_end:
                     s, e = start.astimezone(timezone.utc), (start + step).astimezone(timezone.utc)
-                    if s > now and s < horizon and not any(a.start_at < e and s < a.end_at for a in taken):
+                    if s > now and s < horizon and not any(a.start_at < e and s <= a.end_at for a in taken):
                         slots.append(Slot(s, e))
                     start += step
             day += timedelta(days=1)
```

### `x_get_for_participant__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "APPOINTMENT_NOT_FOUND", None)
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError("APPOINTMENT_NOT_FOUND", "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "APPOINTMENT_NOT_FOUND", )
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(405, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "XXAPPOINTMENT_NOT_FOUNDXX", "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "appointment_not_found", "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "APPOINTMENT_NOT_FOUND", "XXAppointment not found.XX")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "APPOINTMENT_NOT_FOUND", "appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, "APPOINTMENT_NOT_FOUND", "APPOINTMENT NOT FOUND.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, None, "Appointment not found.")
```

### `x_get_for_participant__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "APPOINTMENT_NOT_FOUND", None)
```

### `x_get_for_participant__mutmut_37` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_37: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "XXAPPOINTMENT_NOT_FOUNDXX", "Appointment not found.")
```

### `x_get_for_participant__mutmut_38` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_38: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "appointment_not_found", "Appointment not found.")
```

### `x_get_for_participant__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "APPOINTMENT_NOT_FOUND", "XXAppointment not found.XX")
```

### `x_get_for_participant__mutmut_40` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_40: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "APPOINTMENT_NOT_FOUND", "appointment not found.")
```

### `x_get_for_participant__mutmut_41` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_41: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,4 +12,4 @@
     if user.role == Role.ADMIN and allow_admin:
         return a
     # Same answer as "not found" so other people's appointments can't be probed.
-    raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+    raise AppError(404, "APPOINTMENT_NOT_FOUND", "APPOINTMENT NOT FOUND.")
```

### `x_get_for_participant__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(None, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_get_for_participant__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x_get_for_participant__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
 def get_for_participant(db: Session, user: User, appointment_id: str, *, allow_admin: bool = False) -> Appointment:
     a = db.get(Appointment, appointment_id)
     if a is None:
-        raise AppError(404, "APPOINTMENT_NOT_FOUND", "Appointment not found.")
+        raise AppError(404, None, "Appointment not found.")
     if user.role == Role.PATIENT and user.patient and a.patient_id == user.patient.id:
         return a
     if user.role == Role.DOCTOR and user.doctor and a.doctor_id == user.doctor.id:
```

### `x_list_appointments__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     elif user.role == Role.DOCTOR:
         q = q.where(Appointment.doctor_id == user.doctor.id)
     now = now_utc()
-    if scope == "upcoming":
+    if scope != "upcoming":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
```

### `x_list_appointments__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     elif user.role == Role.DOCTOR:
         q = q.where(Appointment.doctor_id == user.doctor.id)
     now = now_utc()
-    if scope == "upcoming":
+    if scope == "XXupcomingXX":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
```

### `x_list_appointments__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     elif user.role == Role.DOCTOR:
         q = q.where(Appointment.doctor_id == user.doctor.id)
     now = now_utc()
-    if scope == "upcoming":
+    if scope == "UPCOMING":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
```

### `x_list_appointments__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
     now = now_utc()
     if scope == "upcoming":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
-        still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
+        still_open = or_(Appointment.end_at >= now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
```

### `x_list_appointments__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     if scope == "upcoming":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
-        q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
+        q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(None)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
```

### `x_list_appointments__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     if scope == "upcoming":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
-        q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
+        q = q.where(Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
```

### `x_list_appointments__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -8,7 +8,7 @@
     if scope == "upcoming":
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
-        q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
+        q = q.where(still_open, ).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
```

### `x_list_appointments__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
-    elif scope == "past":
+    elif scope != "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
-    elif scope == "past":
+    elif scope == "XXpastXX":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,7 +9,7 @@
         # confirmed appointments that started but are not yet marked completed / no-show stay visible to act on
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
-    elif scope == "past":
+    elif scope == "PAST":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,9 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
-                    ).order_by(Appointment.start_at.desc())
+        q = None
     else:
         q = q.order_by(Appointment.start_at.desc())
     return list(db.scalars(q.limit(300)).unique())
```

### `x_list_appointments__mutmut_33` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_33: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
-                    ).order_by(Appointment.start_at.desc())
+                    ).order_by(None)
     else:
         q = q.order_by(Appointment.start_at.desc())
     return list(db.scalars(q.limit(300)).unique())
```

### `x_list_appointments__mutmut_34` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_34: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(None,
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_35` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_35: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+                    None
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,8 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+        q = q.where(~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_37` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_37: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,6 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_38` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_38: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(None, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(Appointment.end_at <= now, None),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_40` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_40: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_41` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_41: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(Appointment.end_at <= now, ),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(Appointment.end_at < now, Appointment.status.not_in(ACTIVE)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_43` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_43: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -10,7 +10,7 @@
         still_open = or_(Appointment.end_at > now, Appointment.status == AppointmentStatus.CONFIRMED)
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
-        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
+        q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(None)),
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
```

### `x_list_appointments__mutmut_44` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_44: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+                    ((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_45` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_45: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+                    ~((Appointment.status == AppointmentStatus.CONFIRMED) | (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+                    ~((Appointment.status != AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_47` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_47: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -11,7 +11,7 @@
         q = q.where(still_open, Appointment.status.in_(ACTIVE)).order_by(Appointment.start_at)
     elif scope == "past":
         q = q.where(or_(Appointment.end_at <= now, Appointment.status.not_in(ACTIVE)),
-                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
+                    ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at < now))
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
```

### `x_list_appointments__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,5 +14,5 @@
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
-        q = q.order_by(Appointment.start_at.desc())
+        q = None
     return list(db.scalars(q.limit(300)).unique())
```

### `x_list_appointments__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,5 +14,5 @@
                     ~((Appointment.status == AppointmentStatus.CONFIRMED) & (Appointment.end_at <= now))
                     ).order_by(Appointment.start_at.desc())
     else:
-        q = q.order_by(Appointment.start_at.desc())
+        q = q.order_by(None)
     return list(db.scalars(q.limit(300)).unique())
```

### `x_list_appointments__mutmut_52` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_52: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -15,4 +15,4 @@
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
-    return list(db.scalars(q.limit(300)).unique())
+    return list(db.scalars(q.limit(None)).unique())
```

### `x_list_appointments__mutmut_53` (survived)

```diff
# app.modules.appointments.service.x_list_appointments__mutmut_53: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -15,4 +15,4 @@
                     ).order_by(Appointment.start_at.desc())
     else:
         q = q.order_by(Appointment.start_at.desc())
-    return list(db.scalars(q.limit(300)).unique())
+    return list(db.scalars(q.limit(301)).unique())
```

### `x_mark_no_show__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     _require_doctor(user, a, "mark a no-show")
-    _check_can_close(a, "marked as a no-show")
+    _check_can_close(a, None)
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
```

### `x_mark_no_show__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     _require_doctor(user, a, "mark a no-show")
-    _check_can_close(a, "marked as a no-show")
+    _check_can_close(a, "XXmarked as a no-showXX")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
```

### `x_mark_no_show__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,6 +1,6 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
     _require_doctor(user, a, "mark a no-show")
-    _check_can_close(a, "marked as a no-show")
+    _check_can_close(a, "MARKED AS A NO-SHOW")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
```

### `x_mark_no_show__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
-           f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
+           None,
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
```

### `x_mark_no_show__mutmut_21` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_21: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
-           f"/patient/appointments?focus={a.id}")
+           None)
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_mark_no_show__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,8 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
-           f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
+    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
```

### `x_mark_no_show__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,6 @@
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
-           f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
```

### `x_mark_no_show__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
-           f"/patient/appointments?focus={a.id}")
+           )
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
```

### `x_mark_no_show__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "XXCONSULTATION_NO_SHOWXX", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_29` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_29: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "consultation_no_show", "Missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
-    _require_doctor(user, a, "mark a no-show")
+    _require_doctor(user, a, None)
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
```

### `x_mark_no_show__mutmut_30` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_30: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "XXMissed appointmentXX",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_31` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_31: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "missed appointment",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     _require_doctor(user, a, "mark a no-show")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
-    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
+    notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "MISSED APPOINTMENT",
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
```

### `x_mark_no_show__mutmut_35` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_35: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,6 +6,6 @@
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=None, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,6 +6,6 @@
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_37` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_37: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type=None, resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_39` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_39: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="appointment", resource_id=a.id, request=None)
     return a
```

### `x_mark_no_show__mutmut_42` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_42: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,6 +6,6 @@
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
+    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, patient_id=a.patient_id,
           resource_type="appointment", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_43` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_43: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,6 +6,5 @@
            f"{a.doctor.full_name} marked your appointment as missed. You can book a new time.",
            f"/patient/appointments?focus={a.id}")
     db.commit()
-    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+    audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, resource_type="appointment", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_44` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_44: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="appointment", resource_id=a.id, )
     return a
```

### `x_mark_no_show__mutmut_47` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_47: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="XXappointmentXX", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,5 +7,5 @@
            f"/patient/appointments?focus={a.id}")
     db.commit()
     audit(Action.CONSULTATION_NO_SHOW, Result.SUCCESS, user=user, patient_id=a.patient_id,
-          resource_type="appointment", resource_id=a.id, request=request)
+          resource_type="APPOINTMENT", resource_id=a.id, request=request)
     return a
```

### `x_mark_no_show__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
-    _require_doctor(user, a, "mark a no-show")
+    _require_doctor(user, a, "XXmark a no-showXX")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
```

### `x_mark_no_show__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_mark_no_show__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,5 +1,5 @@
 def mark_no_show(db: Session, user: User, a: Appointment, request: Request | None = None) -> Appointment:
-    _require_doctor(user, a, "mark a no-show")
+    _require_doctor(user, a, "MARK A NO-SHOW")
     _check_can_close(a, "marked as a no-show")
     a.status = AppointmentStatus.NO_SHOW
     notify(db, a.patient.user_id, "CONSULTATION_NO_SHOW", "Missed appointment",
```

### `x_notify__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_notify__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
 # Notifications (never contain clinical details: a short title + a portal link)
 # ---------------------------------------------------------------------------
 def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
-    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))
+    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], ))
```

### `x_notify__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_notify__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
 # Notifications (never contain clinical details: a short title + a portal link)
 # ---------------------------------------------------------------------------
 def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
-    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))
+    db.add(Notification(user_id=user_id, kind=kind, title=title[:201], body=(body or None) and body[:500], link=link))
```

### `x_notify__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_notify__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
 # Notifications (never contain clinical details: a short title + a portal link)
 # ---------------------------------------------------------------------------
 def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
-    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))
+    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) or body[:500], link=link))
```

### `x_notify__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_notify__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
 # Notifications (never contain clinical details: a short title + a portal link)
 # ---------------------------------------------------------------------------
 def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
-    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))
+    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:501], link=link))
```

### `x_notify__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_notify__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
 # Notifications (never contain clinical details: a short title + a portal link)
 # ---------------------------------------------------------------------------
 def notify(db: Session, user_id: str, kind: str, title: str, body: str | None = None, link: str | None = None) -> None:
-    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=link))
+    db.add(Notification(user_id=user_id, kind=kind, title=title[:200], body=(body or None) and body[:500], link=None))
```

### `x_record_visit__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,8 +2,7 @@
 # Completing an appointment (after it has taken place)
 # ---------------------------------------------------------------------------
 def record_visit(db: Session, doctor_id: str, patient_id: str, visit_date: date) -> None:
-    rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
-                                                            DoctorPatientRelationship.patient_id == patient_id))
+    rel = None
     if rel is None:
         rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
         db.add(rel)
```

### `x_record_visit__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,6 +7,6 @@
     if rel is None:
         rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
         db.add(rel)
-    rel.visit_count += 1
+    rel.visit_count = 1
     rel.first_visit_date = min(filter(None, [rel.first_visit_date, visit_date]))
     rel.last_visit_date = max(filter(None, [rel.last_visit_date, visit_date]))
```

### `x_record_visit__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -9,4 +9,4 @@
         db.add(rel)
     rel.visit_count += 1
     rel.first_visit_date = min(filter(None, [rel.first_visit_date, visit_date]))
-    rel.last_visit_date = max(filter(None, [rel.last_visit_date, visit_date]))
+    rel.last_visit_date = None
```

### `x_record_visit__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
 # Completing an appointment (after it has taken place)
 # ---------------------------------------------------------------------------
 def record_visit(db: Session, doctor_id: str, patient_id: str, visit_date: date) -> None:
-    rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
+    rel = db.scalar(select(DoctorPatientRelationship).where(None,
                                                             DoctorPatientRelationship.patient_id == patient_id))
     if rel is None:
         rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
```

### `x_record_visit__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
 # ---------------------------------------------------------------------------
 def record_visit(db: Session, doctor_id: str, patient_id: str, visit_date: date) -> None:
     rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
-                                                            DoctorPatientRelationship.patient_id == patient_id))
+                                                            None))
     if rel is None:
         rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
         db.add(rel)
```

### `x_record_visit__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_record_visit__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
 # Completing an appointment (after it has taken place)
 # ---------------------------------------------------------------------------
 def record_visit(db: Session, doctor_id: str, patient_id: str, visit_date: date) -> None:
-    rel = db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
+    rel = db.scalar(select(None).where(DoctorPatientRelationship.doctor_id == doctor_id,
                                                             DoctorPatientRelationship.patient_id == patient_id))
     if rel is None:
         rel = DoctorPatientRelationship(doctor_id=doctor_id, patient_id=patient_id, visit_count=0)
```

### `x_replace_weekly_hours__mutmut_101` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_101: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -16,7 +16,7 @@
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
-            if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
+            if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] <= a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
```

### `x_replace_weekly_hours__mutmut_105` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_105: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, None, "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_106` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_106: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "OVERLAPPING_HOURS", None)
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_111` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_111: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "XXOVERLAPPING_HOURSXX", "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_112` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_112: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "overlapping_hours", "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_113` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_113: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "OVERLAPPING_HOURS", "XXTwo blocks overlap on the same day. Please adjust them.XX")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_114` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_114: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "OVERLAPPING_HOURS", "two blocks overlap on the same day. please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_115` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_115: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -17,7 +17,7 @@
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
-                raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
+                raise AppError(422, "OVERLAPPING_HOURS", "TWO BLOCKS OVERLAP ON THE SAME DAY. PLEASE ADJUST THEM.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
```

### `x_replace_weekly_hours__mutmut_117` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_117: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -18,7 +18,7 @@
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
-    for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
+    for old in db.scalars(select(DoctorAvailability).where(None)):
         db.delete(old)
     db.flush()
     new_rules = [DoctorAvailability(doctor_id=doctor_id, weekday=r["weekday"], start_time=r["start_time"],
```

### `x_replace_weekly_hours__mutmut_118` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_118: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -18,7 +18,7 @@
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
-    for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
+    for old in db.scalars(select(None).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
     db.flush()
     new_rules = [DoctorAvailability(doctor_id=doctor_id, weekday=r["weekday"], start_time=r["start_time"],
```

### `x_replace_weekly_hours__mutmut_119` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_119: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -18,7 +18,7 @@
         for b in parsed:
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
-    for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
+    for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id != doctor_id)):
         db.delete(old)
     db.flush()
     new_rules = [DoctorAvailability(doctor_id=doctor_id, weekday=r["weekday"], start_time=r["start_time"],
```

### `x_replace_weekly_hours__mutmut_120` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_120: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -19,7 +19,7 @@
             if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
-        db.delete(old)
+        db.delete(None)
     db.flush()
     new_rules = [DoctorAvailability(doctor_id=doctor_id, weekday=r["weekday"], start_time=r["start_time"],
                                     end_time=r["end_time"], slot_minutes=r["slot_minutes"], timezone=r["timezone"])
```

### `x_replace_weekly_hours__mutmut_147` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_147: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,6 +26,6 @@
                  for r in parsed]
     db.add_all(new_rules)
     db.commit()
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=None, resource_type="availability",
           resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_148` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_148: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,6 +26,6 @@
                  for r in parsed]
     db.add_all(new_rules)
     db.commit()
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type=None,
           resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_149` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_149: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          resource_id=None, reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_150` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_150: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          resource_id=doctor_id, reason=None, request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_151` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_151: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=None)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_154` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_154: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,6 +26,6 @@
                  for r in parsed]
     db.add_all(new_rules)
     db.commit()
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, resource_type="availability",
           resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_155` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_155: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -26,6 +26,5 @@
                  for r in parsed]
     db.add_all(new_rules)
     db.commit()
-    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+    audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_156` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_156: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          reason=f"{len(new_rules)} weekly block(s)", request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_157` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_157: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          resource_id=doctor_id, request=request)
     return new_rules
```

### `x_replace_weekly_hours__mutmut_158` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_158: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,5 +27,5 @@
     db.add_all(new_rules)
     db.commit()
     audit(Action.AVAILABILITY_UPDATED, Result.SUCCESS, user=user, resource_type="availability",
-          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", request=request)
+          resource_id=doctor_id, reason=f"{len(new_rules)} weekly block(s)", )
     return new_rules
```

### `x_replace_weekly_hours__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
     for i, r in enumerate(rules):
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
-        if not (0 <= r["weekday"] <= 6):
+        if not (0 <= r["weekday"] <= 7):
             raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
```

### `x_replace_weekly_hours__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(None, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_20` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_20: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(422, None, f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_21` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_21: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(422, "INVALID_WEEKDAY", None)
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_22` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_22: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError("INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_23` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_23: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(422, f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(422, "INVALID_WEEKDAY", )
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(423, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         zone(r["timezone"])
         start, end = r["start_time"], r["end_time"]
         if not (0 <= r["weekday"] <= 6):
-            raise AppError(422, "INVALID_WEEKDAY", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
+            raise AppError(422, "XXINVALID_WEEKDAYXX", f"Row {i + 1}: weekday must be 0 (Mon) to 6 (Sun).")
         if start >= end:
             raise AppError(422, "INVALID_HOURS", f"Row {i + 1}: start time must be before end time.")
         if not (5 <= r["slot_minutes"] <= 180):
```

### `x_replace_weekly_hours__mutmut_74` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_74: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, None, f"Row {i + 1}: the hours are shorter than one appointment.")
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_75` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_75: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, "BLOCK_TOO_SHORT", None)
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_80` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_80: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, "XXBLOCK_TOO_SHORTXX", f"Row {i + 1}: the hours are shorter than one appointment.")
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_81` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_81: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, "block_too_short", f"Row {i + 1}: the hours are shorter than one appointment.")
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_82` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_82: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i - 1}: the hours are shorter than one appointment.")
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_83` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_83: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         if not (5 <= r["slot_minutes"] <= 180):
             raise AppError(422, "INVALID_SLOT_LENGTH", f"Row {i + 1}: appointment length must be 5-180 minutes.")
         if (datetime.combine(date.today(), end) - datetime.combine(date.today(), start)) < timedelta(minutes=r["slot_minutes"]):
-            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 1}: the hours are shorter than one appointment.")
+            raise AppError(422, "BLOCK_TOO_SHORT", f"Row {i + 2}: the hours are shorter than one appointment.")
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
```

### `x_replace_weekly_hours__mutmut_96` (survived)

```diff
# app.modules.appointments.service.x_replace_weekly_hours__mutmut_96: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -16,7 +16,7 @@
         parsed.append(r)
     for a in parsed:  # overlapping blocks on the same day would produce duplicate/clashing slots
         for b in parsed:
-            if a is not b and a["weekday"] == b["weekday"] and a["start_time"] < b["end_time"] and b["start_time"] < a["end_time"]:
+            if a is not b and a["weekday"] == b["weekday"] and a["start_time"] <= b["end_time"] and b["start_time"] < a["end_time"]:
                 raise AppError(422, "OVERLAPPING_HOURS", "Two blocks overlap on the same day. Please adjust them.")
     for old in db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == doctor_id)):
         db.delete(old)
```

### `x_reschedule__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def reschedule(db: Session, user: User, appt: Appointment, new_start: datetime, request: Request | None = None) -> Appointment:
     """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
-    _check_changeable(user, appt, "rescheduled")
+    _check_changeable(None, appt, "rescheduled")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
```

### `x_reschedule__mutmut_100` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_100: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,7 +24,7 @@
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
-               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
+               None, f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_reschedule__mutmut_101` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_101: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,7 +24,7 @@
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
-               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
+               f"{appt.patient.full_name} asked to move their appointment.", None)
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_reschedule__mutmut_104` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_104: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
+        notify(db, appt.doctor.user_id, "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
```

### `x_reschedule__mutmut_105` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_105: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,8 +23,7 @@
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
-               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
+        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_reschedule__mutmut_106` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_106: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,7 +24,7 @@
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
-               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
+               f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_reschedule__mutmut_107` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_107: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,7 +24,7 @@
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
-               f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
+               f"{appt.patient.full_name} asked to move their appointment.", )
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
```

### `x_reschedule__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
     _check_changeable(user, appt, "rescheduled")
-    if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
+    if user.role == Role.PATIENT and now_utc() > appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
```

### `x_reschedule__mutmut_111` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_111: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
+        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
```

### `x_reschedule__mutmut_112` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_112: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
-        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
+        notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "RESCHEDULE REQUEST",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
```

### `x_reschedule__mutmut_116` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_116: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,7 +27,7 @@
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
-    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=None, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
```

### `x_reschedule__mutmut_117` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_117: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,7 +27,7 @@
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
-    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=None,
           resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
```

### `x_reschedule__mutmut_118` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_118: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+          resource_type=None, resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_119` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_119: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+          resource_type="appointment", resource_id=None,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_120` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_120: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -29,6 +29,6 @@
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
-          reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
+          reason=None,
           request=request)
     return new
```

### `x_reschedule__mutmut_121` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_121: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,5 +30,5 @@
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
-          request=request)
+          request=None)
     return new
```

### `x_reschedule__mutmut_124` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_124: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,7 +27,7 @@
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
-    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
+    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
```

### `x_reschedule__mutmut_125` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_125: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -27,8 +27,7 @@
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
     db.commit()
     db.refresh(new)
-    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+    audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_126` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_126: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+          resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_127` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_127: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,6 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
-          reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
+          resource_type="appointment", reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_128` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_128: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -29,6 +29,5 @@
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
-          reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_129` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_129: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,5 +30,5 @@
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
           resource_type="appointment", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
-          request=request)
+          )
     return new
```

### `x_reschedule__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
     _check_changeable(user, appt, "rescheduled")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
-        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
+        hours = None
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                        "and book a new time.")
```

### `x_reschedule__mutmut_130` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_130: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+          resource_type="XXappointmentXX", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_131` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_131: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -28,7 +28,7 @@
     db.commit()
     db.refresh(new)
     audit(Action.APPOINTMENT_RESCHEDULED, Result.SUCCESS, user=user, patient_id=appt.patient_id,
-          resource_type="appointment", resource_id=new.id,
+          resource_type="APPOINTMENT", resource_id=new.id,
           reason=f"from {appt.id} ({appt.start_at.isoformat()}) to {new.start_at.isoformat()} by {user.role.value}",
           request=request)
     return new
```

### `x_reschedule__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
     _check_changeable(user, appt, "rescheduled")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
-        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
+        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() / 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                        "and book a new time.")
```

### `x_reschedule__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,7 +3,7 @@
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
     _check_changeable(user, appt, "rescheduled")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
-        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
+        hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3601)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                        "and book a new time.")
```

### `x_reschedule__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,8 +5,7 @@
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
-                       f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
-                       "and book a new time.")
+                       None)
     slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
     appt.status = AppointmentStatus.RESCHEDULED
     db.flush()  # frees the old time range before the new one is inserted
```

### `x_reschedule__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
-                       "and book a new time.")
+                       "XXand book a new time.XX")
     slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
     appt.status = AppointmentStatus.RESCHEDULED
     db.flush()  # frees the old time range before the new one is inserted
```

### `x_reschedule__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
-                       "and book a new time.")
+                       "AND BOOK A NEW TIME.")
     slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
     appt.status = AppointmentStatus.RESCHEDULED
     db.flush()  # frees the old time range before the new one is inserted
```

### `x_reschedule__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def reschedule(db: Session, user: User, appt: Appointment, new_start: datetime, request: Request | None = None) -> Appointment:
     """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
-    _check_changeable(user, appt, "rescheduled")
+    _check_changeable(user, appt, None)
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
```

### `x_reschedule__mutmut_32` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_32: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                        "and book a new time.")
-    slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
+    slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=None)
     appt.status = AppointmentStatus.RESCHEDULED
     db.flush()  # frees the old time range before the new one is inserted
     by_doctor = user.role == Role.DOCTOR
```

### `x_reschedule__mutmut_36` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_36: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
                        f"Appointments can be moved up to {hours} hours before they start. You can still cancel this one "
                        "and book a new time.")
-    slot = find_slot(db, appt.doctor_id, new_start, ignore_appointment_id=appt.id)
+    slot = find_slot(db, appt.doctor_id, new_start, )
     appt.status = AppointmentStatus.RESCHEDULED
     db.flush()  # frees the old time range before the new one is inserted
     by_doctor = user.role == Role.DOCTOR
```

### `x_reschedule__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
+                      confirmed_at=None, reason=appt.reason,
                       patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
```

### `x_reschedule__mutmut_47` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_47: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
+                      confirmed_at=now_utc() if by_doctor else None, reason=None,
                       patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
```

### `x_reschedule__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,7 +14,7 @@
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
                       confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
-                      patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
+                      patient_timezone=None, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
```

### `x_reschedule__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
+                      reason=appt.reason,
                       patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
```

### `x_reschedule__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,8 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
-                      patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
+                      confirmed_at=now_utc() if by_doctor else None, patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
```

### `x_reschedule__mutmut_58` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_58: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,7 +14,7 @@
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
                       confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
-                      patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
+                      created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
```

### `x_reschedule__mutmut_63` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_63: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
+                      confirmed_at=now_utc() if (by_doctor) and False else None, reason=appt.reason,
                       patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
```

### `x_reschedule__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
     by_doctor = user.role == Role.DOCTOR
     new = Appointment(patient_id=appt.patient_id, doctor_id=appt.doctor_id, start_at=slot.start_at, end_at=slot.end_at,
                       status=AppointmentStatus.CONFIRMED if by_doctor else AppointmentStatus.REQUESTED,
-                      confirmed_at=now_utc() if by_doctor else None, reason=appt.reason,
+                      confirmed_at=now_utc() if (by_doctor) or True else None, reason=appt.reason,
                       patient_timezone=appt.patient_timezone, created_by_user_id=user.id, rescheduled_from_id=appt.id)
     _insert(db, new)
     # the booking answers follow the visit to its new time
```

### `x_reschedule__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def reschedule(db: Session, user: User, appt: Appointment, new_start: datetime, request: Request | None = None) -> Appointment:
     """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
-    _check_changeable(user, appt, "rescheduled")
+    _check_changeable(user, appt, "XXrescheduledXX")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
```

### `x_reschedule__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -1,7 +1,7 @@
 def reschedule(db: Session, user: User, appt: Appointment, new_start: datetime, request: Request | None = None) -> Appointment:
     """Old appointment -> RESCHEDULED; a new one is created (REQUESTED if the patient moved it,
     CONFIRMED if the doctor did) and linked via rescheduled_from_id."""
-    _check_changeable(user, appt, "rescheduled")
+    _check_changeable(user, appt, "RESCHEDULED")
     if user.role == Role.PATIENT and now_utc() >= appt.start_at - PATIENT_RESCHEDULE_CUTOFF:
         hours = int(PATIENT_RESCHEDULE_CUTOFF.total_seconds() // 3600)
         raise AppError(409, "TOO_LATE_TO_RESCHEDULE",
```

### `x_reschedule__mutmut_83` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_83: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
-               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
+               None, f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
```

### `x_reschedule__mutmut_84` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_84: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
-               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
+               f"{appt.doctor.full_name} moved your appointment to a new time.", None)
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
```

### `x_reschedule__mutmut_87` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_87: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_reschedule__mutmut_88` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_88: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,8 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
-               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
+        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
```

### `x_reschedule__mutmut_89` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_89: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
-               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
+               f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
```

### `x_reschedule__mutmut_90` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_90: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
         notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
-               f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
+               f"{appt.doctor.full_name} moved your appointment to a new time.", )
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
                f"{appt.patient.full_name} asked to move their appointment.", f"/doctor/appointments?focus={new.id}")
```

### `x_reschedule__mutmut_91` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_91: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "XXAPPOINTMENT_RESCHEDULEDXX", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_reschedule__mutmut_92` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_92: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "appointment_rescheduled", "Appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_reschedule__mutmut_93` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_93: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "XXAppointment moved by the doctorXX",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_reschedule__mutmut_94` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_94: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "appointment moved by the doctor",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_reschedule__mutmut_95` (survived)

```diff
# app.modules.appointments.service.x_reschedule__mutmut_95: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     db.execute(update(HealthAnswers).where(HealthAnswers.appointment_id == appt.id).values(appointment_id=new.id))
     db.execute(update(IntakeRecord).where(IntakeRecord.appointment_id == appt.id).values(appointment_id=new.id))
     if by_doctor:
-        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "Appointment moved by the doctor",
+        notify(db, appt.patient.user_id, "APPOINTMENT_RESCHEDULED", "APPOINTMENT MOVED BY THE DOCTOR",
                f"{appt.doctor.full_name} moved your appointment to a new time.", f"/patient/appointments?focus={new.id}")
     else:
         notify(db, appt.doctor.user_id, "APPOINTMENT_RESCHEDULED", "Reschedule request",
```

### `x_serialize_appointment__mutmut_100` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_100: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,7 +30,7 @@
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
             out["reschedule_until"] = _utc(until)
             out["can_reschedule"] = now_utc() < until
-        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
+        out["XXcan_confirmXX"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
```

### `x_serialize_appointment__mutmut_101` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_101: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,7 +30,7 @@
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
             out["reschedule_until"] = _utc(until)
             out["can_reschedule"] = now_utc() < until
-        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
+        out["CAN_CONFIRM"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
```

### `x_serialize_appointment__mutmut_104` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_104: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,7 +30,7 @@
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
             out["reschedule_until"] = _utc(until)
             out["can_reschedule"] = now_utc() < until
-        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
+        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status != AppointmentStatus.REQUESTED
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
```

### `x_serialize_appointment__mutmut_107` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_107: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -33,6 +33,6 @@
         out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
 
     now = now_utc()
-    is_doctor = is_participant and viewer.role == Role.DOCTOR
+    is_doctor = is_participant or viewer.role == Role.DOCTOR
     out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor and a.status == AppointmentStatus.CONFIRMED and a.start_at <= now)
     return out
```

### `x_serialize_appointment__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
         "status": a.status.value,
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
-        "end_at": _utc(a.end_at),
+        "XXend_atXX": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
```

### `x_serialize_appointment__mutmut_115` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_115: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -34,5 +34,5 @@
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
-    out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor and a.status == AppointmentStatus.CONFIRMED and a.start_at <= now)
+    out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor and a.status == AppointmentStatus.CONFIRMED or a.start_at <= now)
     return out
```

### `x_serialize_appointment__mutmut_116` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_116: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -34,5 +34,5 @@
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
-    out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor and a.status == AppointmentStatus.CONFIRMED and a.start_at <= now)
+    out["can_complete"] = out["can_mark_no_show"] = bool(is_doctor or a.status == AppointmentStatus.CONFIRMED and a.start_at <= now)
     return out
```

### `x_serialize_appointment__mutmut_12` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_12: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
         "status": a.status.value,
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
-        "end_at": _utc(a.end_at),
+        "END_AT": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
```

### `x_serialize_appointment__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -4,7 +4,7 @@
         "status": a.status.value,
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
-        "end_at": _utc(a.end_at),
+        "end_at": _utc(None),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
```

### `x_serialize_appointment__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
-        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
+        "XXduration_minutesXX": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
```

### `x_serialize_appointment__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
-        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
+        "DURATION_MINUTES": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
```

### `x_serialize_appointment__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
-        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
+        "duration_minutes": int((a.end_at - a.start_at).total_seconds() / 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
```

### `x_serialize_appointment__mutmut_19` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_19: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -5,7 +5,7 @@
         "appointment_type": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
-        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
+        "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 61),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
```

### `x_serialize_appointment__mutmut_24` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_24: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
-        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
+        "doctor": {"id": a.doctor.id, "XXnameXX": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
```

### `x_serialize_appointment__mutmut_25` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_25: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
-        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
+        "doctor": {"id": a.doctor.id, "NAME": a.doctor.full_name, "specialization": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
```

### `x_serialize_appointment__mutmut_26` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_26: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
-        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
+        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "XXspecializationXX": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
```

### `x_serialize_appointment__mutmut_27` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_27: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -6,7 +6,7 @@
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
-        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
+        "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "SPECIALIZATION": a.doctor.specialization,
                    "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
```

### `x_serialize_appointment__mutmut_28` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_28: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -7,7 +7,7 @@
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
         "doctor": {"id": a.doctor.id, "name": a.doctor.full_name, "specialization": a.doctor.specialization,
-                   "hospital": a.doctor.hospital.name if a.doctor.hospital else None},
+                   "XXhospitalXX": a.doctor.hospital.name if a.doctor.hospital else None},
         # Minimum necessary identity only; booking never exposes medical records.
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
         "rescheduled_from_id": a.rescheduled_from_id,
```

### `x_serialize_appointment__mutmut_45` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_45: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
-        "cancelled_at": _utc(a.cancelled_at),
+        "XXcancelled_atXX": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
```

### `x_serialize_appointment__mutmut_46` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_46: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
-        "cancelled_at": _utc(a.cancelled_at),
+        "CANCELLED_AT": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
```

### `x_serialize_appointment__mutmut_47` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_47: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -12,7 +12,7 @@
         "patient": {"id": a.patient.id, "name": a.patient.full_name, "gender": a.patient.gender},
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
-        "cancelled_at": _utc(a.cancelled_at),
+        "cancelled_at": _utc(None),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
```

### `x_serialize_appointment__mutmut_48` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_48: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
-        "created_at": _utc(a.created_at),
+        "XXcreated_atXX": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
         "can_confirm": False,
```

### `x_serialize_appointment__mutmut_49` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_49: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
-        "created_at": _utc(a.created_at),
+        "CREATED_AT": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
         "can_confirm": False,
```

### `x_serialize_appointment__mutmut_50` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_50: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -13,7 +13,7 @@
         "rescheduled_from_id": a.rescheduled_from_id,
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
-        "created_at": _utc(a.created_at),
+        "created_at": _utc(None),
         "can_cancel": False,
         "can_reschedule": False,
         "can_confirm": False,
```

### `x_serialize_appointment__mutmut_51` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_51: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,7 +14,7 @@
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
-        "can_cancel": False,
+        "XXcan_cancelXX": False,
         "can_reschedule": False,
         "can_confirm": False,
     }
```

### `x_serialize_appointment__mutmut_52` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_52: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,7 +14,7 @@
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
-        "can_cancel": False,
+        "CAN_CANCEL": False,
         "can_reschedule": False,
         "can_confirm": False,
     }
```

### `x_serialize_appointment__mutmut_53` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_53: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -14,7 +14,7 @@
         "confirmed_at": _utc(a.confirmed_at),
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
-        "can_cancel": False,
+        "can_cancel": True,
         "can_reschedule": False,
         "can_confirm": False,
     }
```

### `x_serialize_appointment__mutmut_54` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_54: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -15,7 +15,7 @@
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
-        "can_reschedule": False,
+        "XXcan_rescheduleXX": False,
         "can_confirm": False,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
```

### `x_serialize_appointment__mutmut_55` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_55: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -15,7 +15,7 @@
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
-        "can_reschedule": False,
+        "CAN_RESCHEDULE": False,
         "can_confirm": False,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
```

### `x_serialize_appointment__mutmut_56` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_56: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -15,7 +15,7 @@
         "cancelled_at": _utc(a.cancelled_at),
         "created_at": _utc(a.created_at),
         "can_cancel": False,
-        "can_reschedule": False,
+        "can_reschedule": True,
         "can_confirm": False,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
```

### `x_serialize_appointment__mutmut_57` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_57: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -16,7 +16,7 @@
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
-        "can_confirm": False,
+        "XXcan_confirmXX": False,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
```

### `x_serialize_appointment__mutmut_58` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_58: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -16,7 +16,7 @@
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
-        "can_confirm": False,
+        "CAN_CONFIRM": False,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
```

### `x_serialize_appointment__mutmut_59` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_59: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -16,7 +16,7 @@
         "created_at": _utc(a.created_at),
         "can_cancel": False,
         "can_reschedule": False,
-        "can_confirm": False,
+        "can_confirm": True,
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
```

### `x_serialize_appointment__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     out = {
         "id": a.id,
         "status": a.status.value,
-        "appointment_type": a.appointment_type,
+        "XXappointment_typeXX": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
```

### `x_serialize_appointment__mutmut_64` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_64: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
-        out["cancel_reason"] = a.cancel_reason
+        out["cancel_reason"] = None
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
```

### `x_serialize_appointment__mutmut_65` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_65: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
-        out["cancel_reason"] = a.cancel_reason
+        out["XXcancel_reasonXX"] = a.cancel_reason
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
```

### `x_serialize_appointment__mutmut_66` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_66: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -20,7 +20,7 @@
     }
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
-        out["cancel_reason"] = a.cancel_reason
+        out["CANCEL_REASON"] = a.cancel_reason
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
```

### `x_serialize_appointment__mutmut_68` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_68: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
         out["cancel_reason"] = a.cancel_reason
-    upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
+    upcoming = a.start_at > now_utc() or a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
     if upcoming and is_participant:
```

### `x_serialize_appointment__mutmut_69` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_69: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -21,7 +21,7 @@
     if viewer.role != Role.ADMIN:  # reason is between patient and doctor
         out["reason"] = a.reason
         out["cancel_reason"] = a.cancel_reason
-    upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
+    upcoming = a.start_at >= now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
     if upcoming and is_participant:
```

### `x_serialize_appointment__mutmut_7` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_7: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,7 +2,7 @@
     out = {
         "id": a.id,
         "status": a.status.value,
-        "appointment_type": a.appointment_type,
+        "APPOINTMENT_TYPE": a.appointment_type,
         "start_at": _utc(a.start_at),
         "end_at": _utc(a.end_at),
         "duration_minutes": int((a.end_at - a.start_at).total_seconds() // 60),
```

### `x_serialize_appointment__mutmut_74` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_74: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -22,7 +22,7 @@
         out["reason"] = a.reason
         out["cancel_reason"] = a.cancel_reason
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
-    is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
+    is_participant = (viewer.role == Role.PATIENT or viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
     if upcoming and is_participant:
         out["can_cancel"] = out["can_reschedule"] = True
```

### `x_serialize_appointment__mutmut_78` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_78: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -23,7 +23,7 @@
         out["cancel_reason"] = a.cancel_reason
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
-                     (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
+                     (viewer.role == Role.DOCTOR or viewer.doctor and viewer.doctor.id == a.doctor_id)
     if upcoming and is_participant:
         out["can_cancel"] = out["can_reschedule"] = True
         if viewer.role == Role.PATIENT:
```

### `x_serialize_appointment__mutmut_81` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_81: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -24,7 +24,7 @@
     upcoming = a.start_at > now_utc() and a.status in CHANGEABLE
     is_participant = (viewer.role == Role.PATIENT and viewer.patient and viewer.patient.id == a.patient_id) or \
                      (viewer.role == Role.DOCTOR and viewer.doctor and viewer.doctor.id == a.doctor_id)
-    if upcoming and is_participant:
+    if upcoming or is_participant:
         out["can_cancel"] = out["can_reschedule"] = True
         if viewer.role == Role.PATIENT:
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
```

### `x_serialize_appointment__mutmut_98` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_98: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -29,7 +29,7 @@
         if viewer.role == Role.PATIENT:
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
             out["reschedule_until"] = _utc(until)
-            out["can_reschedule"] = now_utc() < until
+            out["can_reschedule"] = now_utc() <= until
         out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
 
     now = now_utc()
```

### `x_serialize_appointment__mutmut_99` (survived)

```diff
# app.modules.appointments.service.x_serialize_appointment__mutmut_99: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -30,7 +30,7 @@
             until = a.start_at - PATIENT_RESCHEDULE_CUTOFF
             out["reschedule_until"] = _utc(until)
             out["can_reschedule"] = now_utc() < until
-        out["can_confirm"] = viewer.role == Role.DOCTOR and a.status == AppointmentStatus.REQUESTED
+        out["can_confirm"] = None
 
     now = now_utc()
     is_doctor = is_participant and viewer.role == Role.DOCTOR
```

### `x_serialize_rule__mutmut_1` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_1: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"XXidXX": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_10` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_10: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "XXend_timeXX": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_11` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_11: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "END_TIME": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_13` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_13: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("XX%H:%MXX"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_14` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_14: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("%h:%m"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_15` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_15: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("%H:%M"), "XXslot_minutesXX": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_16` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_16: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("%H:%M"), "SLOT_MINUTES": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_17` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_17: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "XXtimezoneXX": r.timezone}
```

### `x_serialize_rule__mutmut_18` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_18: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -3,4 +3,4 @@
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
     return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
-            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
+            "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "TIMEZONE": r.timezone}
```

### `x_serialize_rule__mutmut_2` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_2: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"ID": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "XXweekdayXX": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "WEEKDAY": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_5` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_5: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "weekday": r.weekday, "XXstart_timeXX": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_6` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_6: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "weekday": r.weekday, "START_TIME": r.start_time.strftime("%H:%M"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_8` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_8: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("XX%H:%MXX"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_serialize_rule__mutmut_9` (survived)

```diff
# app.modules.appointments.service.x_serialize_rule__mutmut_9: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,5 +2,5 @@
 # Doctor availability management
 # ---------------------------------------------------------------------------
 def serialize_rule(r: DoctorAvailability) -> dict:
-    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%H:%M"),
+    return {"id": r.id, "weekday": r.weekday, "start_time": r.start_time.strftime("%h:%m"),
             "end_time": r.end_time.strftime("%H:%M"), "slot_minutes": r.slot_minutes, "timezone": r.timezone}
```

### `x_zone__mutmut_3` (survived)

```diff
# app.modules.appointments.service.x_zone__mutmut_3: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     try:
         return ZoneInfo(name)
     except (ZoneInfoNotFoundError, ValueError, TypeError):
-        raise AppError(422, "INVALID_TIMEZONE", f"Unknown time zone '{name}'.")
+        raise AppError(422, None, f"Unknown time zone '{name}'.")
```

### `x_zone__mutmut_4` (survived)

```diff
# app.modules.appointments.service.x_zone__mutmut_4: survived
--- app/modules/appointments/service.py
+++ app/modules/appointments/service.py
@@ -2,4 +2,4 @@
     try:
         return ZoneInfo(name)
     except (ZoneInfoNotFoundError, ValueError, TypeError):
-        raise AppError(422, "INVALID_TIMEZONE", f"Unknown time zone '{name}'.")
+        raise AppError(422, "INVALID_TIMEZONE", None)
```
