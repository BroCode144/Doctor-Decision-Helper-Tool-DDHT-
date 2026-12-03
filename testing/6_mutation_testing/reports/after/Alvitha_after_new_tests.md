# Mutation testing report: Alvitha_v2 (Group 3)

**File under test:** `full-system/backend/app/modules/doctors/doctor_mail.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_doctor_mail.py`, `tests/test_mutation_alvitha.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 141 | 133 | 8 | 0 | 0 | 0 | **94.3%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `send` | 7 |
| `_hello` | 1 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__hello__mutmut_11` (survived)

```diff
# app.modules.doctors.doctor_mail.x__hello__mutmut_11: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def _hello(name: str) -> str:
     """'Hello Dr. X' even when the applicant already typed 'Dr.' in their name."""
-    bare = re.sub(r"^\s*dr\.?\s+", "", name, flags=re.I)
+    bare = re.sub(r"^\s*DR\.?\s+", "", name, flags=re.I)
     return f"Hello Dr. {bare}"
```

### `x_send__mutmut_21` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_21: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -5,7 +5,7 @@
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
             stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
-            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
+            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="UTF-8")
             return "outbox"
         except OSError:
             log.error("Could not save an email to the outbox")
```

### `x_send__mutmut_33` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_33: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -11,7 +11,7 @@
             log.error("Could not save an email to the outbox")
             return "failed"
     msg = EmailMessage()
-    msg["Subject"] = subject
+    msg["subject"] = subject
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
```

### `x_send__mutmut_34` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_34: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -11,7 +11,7 @@
             log.error("Could not save an email to the outbox")
             return "failed"
     msg = EmailMessage()
-    msg["Subject"] = subject
+    msg["SUBJECT"] = subject
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
```

### `x_send__mutmut_37` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_37: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -12,7 +12,7 @@
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
-    msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
+    msg["from"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
     try:
```

### `x_send__mutmut_38` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_38: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -12,7 +12,7 @@
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
-    msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
+    msg["FROM"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
     try:
```

### `x_send__mutmut_41` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_41: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -13,7 +13,7 @@
     msg = EmailMessage()
     msg["Subject"] = subject
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
-    msg["To"] = to
+    msg["to"] = to
     msg.set_content(body + FOOTER)
     try:
         with smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=15) as smtp:
```

### `x_send__mutmut_42` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_42: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -13,7 +13,7 @@
     msg = EmailMessage()
     msg["Subject"] = subject
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
-    msg["To"] = to
+    msg["TO"] = to
     msg.set_content(body + FOOTER)
     try:
         with smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=15) as smtp:
```
