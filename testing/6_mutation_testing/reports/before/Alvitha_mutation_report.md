# Mutation testing report: Alvitha (Group 3)

**File under test:** `full-system/backend/app/modules/doctors/doctor_mail.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_doctor_mail.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 141 | 86 | 55 | 0 | 0 | 0 | **61.0%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `send` | 30 |
| `received` | 10 |
| `needs_info` | 5 |
| `rejected` | 5 |
| `approved` | 4 |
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

### `x_approved__mutmut_1` (survived)

```diff
# app.modules.doctors.doctor_mail.x_approved__mutmut_1: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,5 +1,5 @@
 def approved(to: str, name: str, link: str) -> str:
-    return send(to, "DDHT: you're approved, set your password",
+    return send(None, "DDHT: you're approved, set your password",
                 f"{_hello(name)},\n\nYour DDHT doctor account has been approved.\n\nChoose your password here "
                 f"(link valid for 48 hours, works once):\n{link}\n\nThen sign in with this email address. "
                 "If the link has expired, use 'Send a new link' on that page.")
```

### `x_approved__mutmut_11` (survived)

```diff
# app.modules.doctors.doctor_mail.x_approved__mutmut_11: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,4 +2,4 @@
     return send(to, "DDHT: you're approved, set your password",
                 f"{_hello(name)},\n\nYour DDHT doctor account has been approved.\n\nChoose your password here "
                 f"(link valid for 48 hours, works once):\n{link}\n\nThen sign in with this email address. "
-                "If the link has expired, use 'Send a new link' on that page.")
+                "XXIf the link has expired, use 'Send a new link' on that page.XX")
```

### `x_approved__mutmut_12` (survived)

```diff
# app.modules.doctors.doctor_mail.x_approved__mutmut_12: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,4 +2,4 @@
     return send(to, "DDHT: you're approved, set your password",
                 f"{_hello(name)},\n\nYour DDHT doctor account has been approved.\n\nChoose your password here "
                 f"(link valid for 48 hours, works once):\n{link}\n\nThen sign in with this email address. "
-                "If the link has expired, use 'Send a new link' on that page.")
+                "if the link has expired, use 'send a new link' on that page.")
```

### `x_approved__mutmut_13` (survived)

```diff
# app.modules.doctors.doctor_mail.x_approved__mutmut_13: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,4 +2,4 @@
     return send(to, "DDHT: you're approved, set your password",
                 f"{_hello(name)},\n\nYour DDHT doctor account has been approved.\n\nChoose your password here "
                 f"(link valid for 48 hours, works once):\n{link}\n\nThen sign in with this email address. "
-                "If the link has expired, use 'Send a new link' on that page.")
+                "IF THE LINK HAS EXPIRED, USE 'SEND A NEW LINK' ON THAT PAGE.")
```

### `x_needs_info__mutmut_13` (survived)

```diff
# app.modules.doctors.doctor_mail.x_needs_info__mutmut_13: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     lines = "\n".join(f"  - {i}" for i in items)
     return send(to, f"DDHT: application {ref} needs another document",
                 f"{_hello(name)},\n\nTo continue with application {ref}, please upload:\n{lines}\n\n"
-                + (f"Note from our team: {message}\n\n" if message else "")
+                + (f"Note from our team: {message}\n\n" if (message) and False else "")
                 + f"Upload here (link valid for 7 days, works once):\n{link}")
```

### `x_needs_info__mutmut_14` (survived)

```diff
# app.modules.doctors.doctor_mail.x_needs_info__mutmut_14: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     lines = "\n".join(f"  - {i}" for i in items)
     return send(to, f"DDHT: application {ref} needs another document",
                 f"{_hello(name)},\n\nTo continue with application {ref}, please upload:\n{lines}\n\n"
-                + (f"Note from our team: {message}\n\n" if message else "")
+                + (f"Note from our team: {message}\n\n" if (message) or True else "")
                 + f"Upload here (link valid for 7 days, works once):\n{link}")
```

### `x_needs_info__mutmut_15` (survived)

```diff
# app.modules.doctors.doctor_mail.x_needs_info__mutmut_15: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     lines = "\n".join(f"  - {i}" for i in items)
     return send(to, f"DDHT: application {ref} needs another document",
                 f"{_hello(name)},\n\nTo continue with application {ref}, please upload:\n{lines}\n\n"
-                + (f"Note from our team: {message}\n\n" if message else "")
+                + (f"Note from our team: {message}\n\n" if message else "XXXX")
                 + f"Upload here (link valid for 7 days, works once):\n{link}")
```

### `x_needs_info__mutmut_3` (survived)

```diff
# app.modules.doctors.doctor_mail.x_needs_info__mutmut_3: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,5 +1,5 @@
 def needs_info(to: str, name: str, ref: str, items: list[str], message: str | None, link: str) -> str:
-    lines = "\n".join(f"  - {i}" for i in items)
+    lines = "XX\nXX".join(f"  - {i}" for i in items)
     return send(to, f"DDHT: application {ref} needs another document",
                 f"{_hello(name)},\n\nTo continue with application {ref}, please upload:\n{lines}\n\n"
                 + (f"Note from our team: {message}\n\n" if message else "")
```

### `x_needs_info__mutmut_5` (survived)

```diff
# app.modules.doctors.doctor_mail.x_needs_info__mutmut_5: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,6 +1,6 @@
 def needs_info(to: str, name: str, ref: str, items: list[str], message: str | None, link: str) -> str:
     lines = "\n".join(f"  - {i}" for i in items)
-    return send(to, f"DDHT: application {ref} needs another document",
+    return send(to, None,
                 f"{_hello(name)},\n\nTo continue with application {ref}, please upload:\n{lines}\n\n"
                 + (f"Note from our team: {message}\n\n" if message else "")
                 + f"Upload here (link valid for 7 days, works once):\n{link}")
```

### `x_received__mutmut_1` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_1: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,5 +1,5 @@
 def received(to: str, name: str, ref: str) -> str:
-    return send(to, f"DDHT: application {ref} received",
+    return send(None, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
```

### `x_received__mutmut_10` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_10: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,6 +1,6 @@
 def received(to: str, name: str, ref: str) -> str:
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
-                "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
+                "YOUR DOCUMENTS ARE CHECKED AUTOMATICALLY FIRST, THEN BY OUR TEAM. THIS USUALLY TAKES 1-2 WORKING DAYS. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
                 "status' page with your reference and email.")
```

### `x_received__mutmut_11` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_11: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
-                "We will email you when there is news. You can also check the status any time on the 'Check application "
+                "XXWe will email you when there is news. You can also check the status any time on the 'Check application XX"
                 "status' page with your reference and email.")
```

### `x_received__mutmut_12` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_12: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
-                "We will email you when there is news. You can also check the status any time on the 'Check application "
+                "we will email you when there is news. you can also check the status any time on the 'check application "
                 "status' page with your reference and email.")
```

### `x_received__mutmut_13` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_13: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -2,5 +2,5 @@
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
-                "We will email you when there is news. You can also check the status any time on the 'Check application "
+                "WE WILL EMAIL YOU WHEN THERE IS NEWS. YOU CAN ALSO CHECK THE STATUS ANY TIME ON THE 'CHECK APPLICATION "
                 "status' page with your reference and email.")
```

### `x_received__mutmut_14` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_14: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -3,4 +3,4 @@
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
-                "status' page with your reference and email.")
+                "XXstatus' page with your reference and email.XX")
```

### `x_received__mutmut_15` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_15: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -3,4 +3,4 @@
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
-                "status' page with your reference and email.")
+                "STATUS' PAGE WITH YOUR REFERENCE AND EMAIL.")
```

### `x_received__mutmut_2` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_2: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,5 +1,5 @@
 def received(to: str, name: str, ref: str) -> str:
-    return send(to, f"DDHT: application {ref} received",
+    return send(to, None,
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
                 "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
```

### `x_received__mutmut_8` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_8: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,6 +1,6 @@
 def received(to: str, name: str, ref: str) -> str:
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
-                "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
+                "XXYour documents are checked automatically first, then by our team. This usually takes 1-2 working days. XX"
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
                 "status' page with your reference and email.")
```

### `x_received__mutmut_9` (survived)

```diff
# app.modules.doctors.doctor_mail.x_received__mutmut_9: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,6 +1,6 @@
 def received(to: str, name: str, ref: str) -> str:
     return send(to, f"DDHT: application {ref} received",
                 f"{_hello(name)},\n\nWe received your application to join DDHT as a doctor. Your reference is {ref}.\n\n"
-                "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
+                "your documents are checked automatically first, then by our team. this usually takes 1-2 working days. "
                 "We will email you when there is news. You can also check the status any time on the 'Check application "
                 "status' page with your reference and email.")
```

### `x_rejected__mutmut_1` (survived)

```diff
# app.modules.doctors.doctor_mail.x_rejected__mutmut_1: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def rejected(to: str, name: str, ref: str, reason: str) -> str:
-    return send(to, f"DDHT: application {ref} was not approved",
+    return send(None, f"DDHT: application {ref} was not approved",
                 f"{_hello(name)},\n\nWe could not approve application {ref}.\n\nReason: {reason}\n\n"
                 "If you think this is a mistake, you can apply again with the correct documents.")
```

### `x_rejected__mutmut_10` (survived)

```diff
# app.modules.doctors.doctor_mail.x_rejected__mutmut_10: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def rejected(to: str, name: str, ref: str, reason: str) -> str:
     return send(to, f"DDHT: application {ref} was not approved",
                 f"{_hello(name)},\n\nWe could not approve application {ref}.\n\nReason: {reason}\n\n"
-                "If you think this is a mistake, you can apply again with the correct documents.")
+                "IF YOU THINK THIS IS A MISTAKE, YOU CAN APPLY AGAIN WITH THE CORRECT DOCUMENTS.")
```

### `x_rejected__mutmut_2` (survived)

```diff
# app.modules.doctors.doctor_mail.x_rejected__mutmut_2: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def rejected(to: str, name: str, ref: str, reason: str) -> str:
-    return send(to, f"DDHT: application {ref} was not approved",
+    return send(to, None,
                 f"{_hello(name)},\n\nWe could not approve application {ref}.\n\nReason: {reason}\n\n"
                 "If you think this is a mistake, you can apply again with the correct documents.")
```

### `x_rejected__mutmut_8` (survived)

```diff
# app.modules.doctors.doctor_mail.x_rejected__mutmut_8: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def rejected(to: str, name: str, ref: str, reason: str) -> str:
     return send(to, f"DDHT: application {ref} was not approved",
                 f"{_hello(name)},\n\nWe could not approve application {ref}.\n\nReason: {reason}\n\n"
-                "If you think this is a mistake, you can apply again with the correct documents.")
+                "XXIf you think this is a mistake, you can apply again with the correct documents.XX")
```

### `x_rejected__mutmut_9` (survived)

```diff
# app.modules.doctors.doctor_mail.x_rejected__mutmut_9: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -1,4 +1,4 @@
 def rejected(to: str, name: str, ref: str, reason: str) -> str:
     return send(to, f"DDHT: application {ref} was not approved",
                 f"{_hello(name)},\n\nWe could not approve application {ref}.\n\nReason: {reason}\n\n"
-                "If you think this is a mistake, you can apply again with the correct documents.")
+                "if you think this is a mistake, you can apply again with the correct documents.")
```

### `x_send__mutmut_11` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_11: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -4,7 +4,7 @@
     if not email_configured():
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
-            stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
+            stamp = datetime.now(None).strftime("%Y%m%d-%H%M%S-%f")
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
```

### `x_send__mutmut_12` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_12: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -4,7 +4,7 @@
     if not email_configured():
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
-            stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
+            stamp = datetime.now(timezone.utc).strftime("XX%Y%m%d-%H%M%S-%fXX")
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
```

### `x_send__mutmut_13` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_13: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -4,7 +4,7 @@
     if not email_configured():
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
-            stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
+            stamp = datetime.now(timezone.utc).strftime("%y%m%d-%h%m%s-%f")
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
```

### `x_send__mutmut_16` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_16: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -5,7 +5,7 @@
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
             stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
-            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
+            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding=None)
             return "outbox"
         except OSError:
             log.error("Could not save an email to the outbox")
```

### `x_send__mutmut_18` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_18: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -5,7 +5,7 @@
         try:
             s.outbox_dir.mkdir(parents=True, exist_ok=True)
             stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
-            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
+            (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", )
             return "outbox"
         except OSError:
             log.error("Could not save an email to the outbox")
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

### `x_send__mutmut_24` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_24: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -8,7 +8,7 @@
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
-            log.error("Could not save an email to the outbox")
+            log.error(None)
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
```

### `x_send__mutmut_25` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_25: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -8,7 +8,7 @@
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
-            log.error("Could not save an email to the outbox")
+            log.error("XXCould not save an email to the outboxXX")
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
```

### `x_send__mutmut_26` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_26: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -8,7 +8,7 @@
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
-            log.error("Could not save an email to the outbox")
+            log.error("could not save an email to the outbox")
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
```

### `x_send__mutmut_27` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_27: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -8,7 +8,7 @@
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
         except OSError:
-            log.error("Could not save an email to the outbox")
+            log.error("COULD NOT SAVE AN EMAIL TO THE OUTBOX")
             return "failed"
     msg = EmailMessage()
     msg["Subject"] = subject
```

### `x_send__mutmut_3` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_3: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -3,7 +3,7 @@
     s = get_settings()
     if not email_configured():
         try:
-            s.outbox_dir.mkdir(parents=True, exist_ok=True)
+            s.outbox_dir.mkdir(parents=None, exist_ok=True)
             stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
             (s.outbox_dir / f"{stamp}.txt").write_text(f"To: {to}\nSubject: {subject}\n\n{body}{FOOTER}\n", encoding="utf-8")
             return "outbox"
```

### `x_send__mutmut_31` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_31: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -11,7 +11,7 @@
             log.error("Could not save an email to the outbox")
             return "failed"
     msg = EmailMessage()
-    msg["Subject"] = subject
+    msg["Subject"] = None
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
```

### `x_send__mutmut_32` (survived)

```diff
# app.modules.doctors.doctor_mail.x_send__mutmut_32: survived
--- app/modules/doctors/doctor_mail.py
+++ app/modules/doctors/doctor_mail.py
@@ -11,7 +11,7 @@
             log.error("Could not save an email to the outbox")
             return "failed"
     msg = EmailMessage()
-    msg["Subject"] = subject
+    msg["XXSubjectXX"] = subject
     msg["From"] = f"{s.smtp_from_name} <{s.smtp_user.strip()}>"
     msg["To"] = to
     msg.set_content(body + FOOTER)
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

```

### `x_send__mutmut_41` (survived)

```diff

```

### `x_send__mutmut_42` (survived)

```diff

```

### `x_send__mutmut_45` (survived)

```diff

```

### `x_send__mutmut_46` (survived)

```diff

```

### `x_send__mutmut_47` (survived)

```diff

```

### `x_send__mutmut_5` (survived)

```diff

```

### `x_send__mutmut_51` (survived)

```diff

```

### `x_send__mutmut_66` (survived)

```diff

```

### `x_send__mutmut_67` (survived)

```diff

```

### `x_send__mutmut_7` (survived)

```diff

```

### `x_send__mutmut_71` (survived)

```diff

```

### `x_send__mutmut_72` (survived)

```diff

```

### `x_send__mutmut_74` (survived)

```diff

```
