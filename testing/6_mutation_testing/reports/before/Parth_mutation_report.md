# Mutation testing report: Parth (Group 2)

**File under test:** `full-system/backend/app/modules/booking/intake_engine.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_intake_chat.py`, `tests/test_booking_chat_flow.py`, `tests/test_intake.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 2259 | 1151 | 1001 | 17 | 90 | 0 | **53.1%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

## Where the survivors are

| Function | Surviving mutants |
|---|---|
| `_answer_target` | 166 |
| `_sync_history` | 135 |
| `rule_patch` | 98 |
| `_ai_turn` | 72 |
| `turn` | 57 |
| `_schema_line` | 52 |
| `chips_for` | 46 |
| `_display` | 42 |
| `_vital` | 41 |
| `_set` | 39 |
| `score_device` | 37 |
| `summary_line` | 33 |
| `fixed_question` | 28 |
| `save` | 28 |
| `evidenced` | 24 |
| `missing_fields` | 21 |
| `context_payload` | 14 |
| `serialize_record` | 13 |
| `_sentence` | 12 |
| `guard` | 12 |
| `_said` | 9 |
| `_denied` | 8 |
| `_resolved` | 6 |
| `latest_record` | 6 |
| `_norm` | 5 |
| `family_rows` | 5 |
| `_negated` | 4 |
| `probe_pool` | 4 |
| `_about_others` | 1 |

## Every surviving mutant (the change mutmut made and no test noticed)

### `x__about_others__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__about_others__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _about_others(text: str, pos: int) -> bool:
     """Said about someone else ("my father had...") or about the past ("last year"), not the patient now."""
     s = _sentence(text, pos)
-    return bool(_OTHER_PERSON.search(s) or _PAST.search(s))
+    return bool(_OTHER_PERSON.search(s) and _PAST.search(s))
```

### `x__ai_turn__mutmut_100` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_100: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'returning' if (ctx.get('returning')) or True else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__ai_turn__mutmut_101` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_101: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'XXreturningXX' if ctx.get('returning') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__ai_turn__mutmut_102` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_102: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'RETURNING' if ctx.get('returning') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__ai_turn__mutmut_103` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_103: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get(None) else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__ai_turn__mutmut_104` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_104: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('XXreturningXX') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__ai_turn__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
              probes: list[str]) -> dict | None:
     if llm_factory is None:
         return None
-    fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
+    fillable = [f["id"] for f in FIELDS if applies({**f, "XXonly_ifXX": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
```

### `x__ai_turn__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
              probes: list[str]) -> dict | None:
     if llm_factory is None:
         return None
-    fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
+    fillable = [f["id"] for f in FIELDS if applies({**f, "ONLY_IF": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
```

### `x__ai_turn__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form and f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_154` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_154: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,7 +34,7 @@
         ' "quick_replies": ["up to 5 short answer chips"]}'
     )
     try:
-        raw = llm_factory().complete(SYSTEM_PROMPT, prompt, 800)
+        raw = llm_factory().complete(SYSTEM_PROMPT, prompt, )
     except LLMUnavailableError as e:
         log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
         return None
```

### `x__ai_turn__mutmut_158` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_158: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -36,7 +36,7 @@
     try:
         raw = llm_factory().complete(SYSTEM_PROMPT, prompt, 800)
     except LLMUnavailableError as e:
-        log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
+        log.info(e.code)
         return None
     except Exception:
         log.exception("Intake AI failed; using fixed questions.")
```

### `x__ai_turn__mutmut_160` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_160: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -36,7 +36,7 @@
     try:
         raw = llm_factory().complete(SYSTEM_PROMPT, prompt, 800)
     except LLMUnavailableError as e:
-        log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
+        log.info("XXIntake AI unavailable (%s); using fixed questions.XX", e.code)
         return None
     except Exception:
         log.exception("Intake AI failed; using fixed questions.")
```

### `x__ai_turn__mutmut_161` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_161: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -36,7 +36,7 @@
     try:
         raw = llm_factory().complete(SYSTEM_PROMPT, prompt, 800)
     except LLMUnavailableError as e:
-        log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
+        log.info("intake ai unavailable (%s); using fixed questions.", e.code)
         return None
     except Exception:
         log.exception("Intake AI failed; using fixed questions.")
```

### `x__ai_turn__mutmut_164` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_164: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -39,7 +39,7 @@
         log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
         return None
     except Exception:
-        log.exception("Intake AI failed; using fixed questions.")
+        log.exception("XXIntake AI failed; using fixed questions.XX")
         return None
     m = re.search(r"\{.*\}", raw or "", re.S)
     try:
```

### `x__ai_turn__mutmut_165` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_165: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -39,7 +39,7 @@
         log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
         return None
     except Exception:
-        log.exception("Intake AI failed; using fixed questions.")
+        log.exception("intake ai failed; using fixed questions.")
         return None
     m = re.search(r"\{.*\}", raw or "", re.S)
     try:
```

### `x__ai_turn__mutmut_166` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_166: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -39,7 +39,7 @@
         log.info("Intake AI unavailable (%s); using fixed questions.", e.code)
         return None
     except Exception:
-        log.exception("Intake AI failed; using fixed questions.")
+        log.exception("INTAKE AI FAILED; USING FIXED QUESTIONS.")
         return None
     m = re.search(r"\{.*\}", raw or "", re.S)
     try:
```

### `x__ai_turn__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_183` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_183: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -45,5 +45,5 @@
     try:
         out = json.loads(m.group(0)) if m else None
     except ValueError:
-        out = None
+        out = ""
     return out if isinstance(out, dict) else None
```

### `x__ai_turn__mutmut_185` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_185: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -46,4 +46,4 @@
         out = json.loads(m.group(0)) if m else None
     except ValueError:
         out = None
-    return out if isinstance(out, dict) else None
+    return out if (isinstance(out, dict)) or True else None
```

### `x__ai_turn__mutmut_21` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_21: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] not in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_22` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_22: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("XXvitalXX", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("VITAL", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("vital", "XXlistXX", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("vital", "LIST", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("vital", "list", "XXtagsXX"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+                and (f["id"] not in form or f["kind"] in ("vital", "list", "TAGS"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "toggles") or f["id"] in choices and f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "toggles") and f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] not in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("XXphase2XX", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("PHASE2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "XXtogglesXX") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "TOGGLES") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "toggles") or f["id"] not in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] not in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = None
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "XX\nXX".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if (m['role'] == 'patient') and False else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if (m['role'] == 'patient') or True else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'XXPatientXX' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,8 +3,7 @@
     if llm_factory is None:
         return None
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
-                and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
+                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags")) or (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
```

### `x__ai_turn__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'PATIENT' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] != 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'XXpatientXX' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'PATIENT' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'XXAssistantXX'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'ASSISTANT'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,8 +2,7 @@
              probes: list[str]) -> dict | None:
     if llm_factory is None:
         return None
-    fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
-                and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
+    fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx) or (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
```

### `x__ai_turn__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[+12:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_62` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_62: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     fillable = [f["id"] for f in FIELDS if applies({**f, "only_if": None}, form, ctx)
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
-    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
+    convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-13:])
     known = {k: v for k, v in form.items() if k != "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
```

### `x__ai_turn__mutmut_63` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_63: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
-    known = {k: v for k, v in form.items() if k != "last_known_labs"}
+    known = None
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
```

### `x__ai_turn__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
-    known = {k: v for k, v in form.items() if k != "last_known_labs"}
+    known = {k: v for k, v in form.items() if k == "last_known_labs"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
```

### `x__ai_turn__mutmut_65` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_65: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
-    known = {k: v for k, v in form.items() if k != "last_known_labs"}
+    known = {k: v for k, v in form.items() if k != "XXlast_known_labsXX"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
```

### `x__ai_turn__mutmut_66` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_66: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
                 and (f["id"] not in form or f["kind"] in ("vital", "list", "tags"))
                 and (f["section"] in ("phase2", "toggles") or f["id"] in choices or f["id"] in ALWAYS_FILLABLE)]
     convo = "\n".join(f"{'Patient' if m['role'] == 'patient' else 'Assistant'}: {m['text']}" for m in messages[-12:])
-    known = {k: v for k, v in form.items() if k != "last_known_labs"}
+    known = {k: v for k, v in form.items() if k != "LAST_KNOWN_LABS"}
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
```

### `x__ai_turn__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
-        ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
+        ask = ("XXChoose the ONE most useful next question. Usually take one of these, best first:\nXX"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
```

### `x__ai_turn__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
-        ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
+        ask = ("choose the one most useful next question. usually take one of these, best first:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
```

### `x__ai_turn__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if must:
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
-        ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
+        ask = ("CHOOSE THE ONE MOST USEFUL NEXT QUESTION. USUALLY TAKE ONE OF THESE, BEST FIRST:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
```

### `x__ai_turn__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
-               + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
+               + "XX\nXX".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
```

### `x__ai_turn__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
-               + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
+               + "\n".join(_schema_line(c) for c in choices[:6]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
```

### `x__ai_turn__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
         ask = f"You MUST ask about this next, in your own natural words:\n{_schema_line(must)}\n"
     else:
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
-               + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
+               + "\n".join(_schema_line(c) for c in choices[:5]) + "XX\nXX")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
```

### `x__ai_turn__mutmut_80` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_80: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
-            ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
+            ask = ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
```

### `x__ai_turn__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
-            ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
+            ask += ("XXOr, if your private picture of what could explain the symptoms means a symptom the patient has NOT XX"
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
```

### `x__ai_turn__mutmut_85` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_85: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
-            ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
+            ask += ("or, if your private picture of what could explain the symptoms means a symptom the patient has not "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
```

### `x__ai_turn__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         ask = ("Choose the ONE most useful next question. Usually take one of these, best first:\n"
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
-            ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
+            ask += ("OR, IF YOUR PRIVATE PICTURE OF WHAT COULD EXPLAIN THE SYMPTOMS MEANS A SYMPTOM THE PATIENT HAS NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
```

### `x__ai_turn__mutmut_87` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_87: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
-                    "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
+                    "XXmentioned would help tell the possibilities apart, ask about one of these instead:\nXX"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
         f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
```

### `x__ai_turn__mutmut_88` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_88: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
                + "\n".join(_schema_line(c) for c in choices[:5]) + "\n")
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
-                    "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
+                    "MENTIONED WOULD HELP TELL THE POSSIBILITIES APART, ASK ABOUT ONE OF THESE INSTEAD:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
         f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
```

### `x__ai_turn__mutmut_90` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_90: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
-                    + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
+                    + "XX\nXX".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
         f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
```

### `x__ai_turn__mutmut_92` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_92: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
-                    + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
+                    + "\n".join(_schema_line(p) for p in probes[:26]) + "\n")
     prompt = (
         f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
```

### `x__ai_turn__mutmut_93` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_93: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if probes:
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
-                    + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
+                    + "\n".join(_schema_line(p) for p in probes[:25]) + "XX\nXX")
     prompt = (
         f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
```

### `x__ai_turn__mutmut_94` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_94: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,23 +16,7 @@
             ask += ("Or, if your private picture of what could explain the symptoms means a symptom the patient has NOT "
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
-    prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
-        f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
-        f"Conversation so far:\n{convo}\n\n"
-        "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
-        + ask + "\n"
-        "Fill EVERY field the patient's latest message clearly answers, not only the one that was asked. Examples: "
-        "'my brother at home has the same' -> sick_contact true, household_sick_count 1; 'my mother has thyroid' -> "
-        "parental_and_family_history [{relation: mother, condition: Thyroid problem}]; 'BP was 150/95 on my Omron' -> "
-        "home_bp {value: 150/95, source_device: Omron}. Do not fill what they were unsure about ('maybe', 'not sure'), "
-        "or what was about someone else, or time-limited fields unless the timing fits.\n\n"
-        "Answer as JSON:\n"
-        '{"form_updates": {field: {"value": value, "quote": "the patient\'s exact words that say it"}, ...},\n'
-        ' "assistant_message": "a brief, warm acknowledgement if fitting, then ONE question",\n'
-        ' "target_field": "the field your question asks about",\n'
-        ' "quick_replies": ["up to 5 short answer chips"]}'
-    )
+    prompt = None
     try:
         raw = llm_factory().complete(SYSTEM_PROMPT, prompt, 800)
     except LLMUnavailableError as e:
```

### `x__ai_turn__mutmut_99` (survived)

```diff
# app.modules.booking.intake_engine.x__ai_turn__mutmut_99: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
                     "mentioned would help tell the possibilities apart, ask about one of these instead:\n"
                     + "\n".join(_schema_line(p) for p in probes[:25]) + "\n")
     prompt = (
-        f"Today is {date.today().isoformat()}. This is a {'returning' if ctx.get('returning') else 'new'} patient.\n"
+        f"Today is {date.today().isoformat()}. This is a {'returning' if (ctx.get('returning')) and False else 'new'} patient.\n"
         f"Already known (do not ask again): {json.dumps(known, ensure_ascii=False)[:2800]}\n\n"
         f"Conversation so far:\n{convo}\n\n"
         "Fields you may fill from the patient's latest message:\n" + "\n".join(_schema_line(f) for f in fillable[:80]) + "\n\n"
```

### `x__answer_target__mutmut_101` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_101: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if f["kind"] != "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_102` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_102: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if f["kind"] == "XXenumXX" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_103` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_103: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if f["kind"] == "ENUM" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_104` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_104: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["XXvalueXX"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_105` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_105: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["VALUE"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_106` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_106: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) or any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_107` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_107: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" or _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_110` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_110: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] != "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_111` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_111: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "XXmultiXX" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_112` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_112: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "MULTI" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_113` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_113: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(None) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_114` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_114: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(None):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_115` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_115: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["XXvalueXX"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_116` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_116: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["VALUE"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_117` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_117: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] != "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_118` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_118: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "XXnoneXX" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_119` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_119: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "NONE" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     m = message.strip()
     if target.startswith(DEVICE):
         fid = target[len(DEVICE):]
-        dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
+        dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, )
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
     has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
```

### `x__answer_target__mutmut_120` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_120: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["XXoptionsXX"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_121` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_121: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
-        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
+        if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["OPTIONS"]):
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
```

### `x__answer_target__mutmut_122` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_122: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(None, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_123` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_123: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, None, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_124` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_124: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, target, None)
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_125` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_125: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_126` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_126: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_127` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_127: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, target, )
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_128` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_128: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, target, ["XXnoneXX"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_129` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_129: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
-            return _set(state, target, ["none"])
+            return _set(state, target, ["NONE"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
```

### `x__answer_target__mutmut_130` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_130: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -22,7 +22,7 @@
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
-        return False
+        return True
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
```

### `x__answer_target__mutmut_131` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_131: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") or (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_134` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_134: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] not in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_135` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_135: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("XXintXX", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_136` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_136: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("INT", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_137` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_137: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "XXnumXX") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_138` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_138: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "NUM") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_139` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_139: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") and (n := re.search(None, m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     m = message.strip()
     if target.startswith(DEVICE):
         fid = target[len(DEVICE):]
-        dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
+        dev = re.sub(r"^(?:(?:IT WAS |I USED |I USE )?(?:ON|WITH|USING|BY|FROM) )?(?:MY |A |THE |AN )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
     has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
```

### `x__answer_target__mutmut_140` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_140: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", None)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_141` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_141: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") and (n := re.search(m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_142` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_142: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", )):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_143` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_143: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
-    if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
+    if f["kind"] in ("int", "num") and (n := re.search(r"XX\b(\d{1,3}(?:\.\d+)?)\bXX", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
```

### `x__answer_target__mutmut_144` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_144: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(None, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_145` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_145: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, None, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_146` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_146: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, target, None)
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_147` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_147: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_148` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_148: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_149` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_149: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, target, )
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_150` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_150: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, target, float(None))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_151` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_151: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, target, float(n.group(None)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_152` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_152: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -24,7 +24,7 @@
             return _set(state, target, ["none"])
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
-        return _set(state, target, float(n.group(1)))
+        return _set(state, target, float(n.group(2)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
```

### `x__answer_target__mutmut_153` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_153: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" or (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_156` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_156: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] != "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_157` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_157: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "XXvitalXX" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_158` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_158: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "VITAL" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_159` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_159: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" and (n := re.search(None, m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_160` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_160: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", None)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_161` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_161: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" and (n := re.search(m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_162` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_162: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", )):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_163` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_163: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
         return False
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
-    if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
+    if f["kind"] == "vital" and (n := re.search(r"XX\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?XX", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
```

### `x__answer_target__mutmut_164` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_164: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(None, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_165` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_165: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, None, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_166` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_166: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, None)
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_167` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_167: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_168` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_168: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_169` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_169: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, )
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_170` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_170: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, {"XXvalueXX": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_171` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_171: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, {"VALUE": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_172` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_172: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, {"value": n.group(None)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_173` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_173: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if f["kind"] in ("int", "num") and (n := re.search(r"\b(\d{1,3}(?:\.\d+)?)\b", m)):
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
-        return _set(state, target, {"value": n.group(0)})
+        return _set(state, target, {"value": n.group(1)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
```

### `x__answer_target__mutmut_174` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_174: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
-    if target == "drug_allergies" and _NO.search(m):
+    if target == "drug_allergies" or _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
```

### `x__answer_target__mutmut_175` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_175: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
-    if target == "drug_allergies" and _NO.search(m):
+    if target != "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
```

### `x__answer_target__mutmut_176` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_176: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
-    if target == "drug_allergies" and _NO.search(m):
+    if target == "XXdrug_allergiesXX" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
```

### `x__answer_target__mutmut_177` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_177: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
-    if target == "drug_allergies" and _NO.search(m):
+    if target == "DRUG_ALLERGIES" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
```

### `x__answer_target__mutmut_178` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_178: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
         return _set(state, target, float(n.group(1)))
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
-    if target == "drug_allergies" and _NO.search(m):
+    if target == "drug_allergies" and _NO.search(None):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
```

### `x__answer_target__mutmut_179` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_179: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(None, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_180` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_180: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, None, True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_181` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_181: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, "no_known_allergies", None)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_182` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_182: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set("no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_183` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_183: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_184` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_184: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, "no_known_allergies", )
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_185` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_185: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, "XXno_known_allergiesXX", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_186` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_186: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, "NO_KNOWN_ALLERGIES", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_187` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_187: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if f["kind"] == "vital" and (n := re.search(r"\d{2,3}(?:\s*/\s*\d{2,3}|\.\d)?", m)):
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
-        return _set(state, "no_known_allergies", True)
+        return _set(state, "no_known_allergies", False)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
```

### `x__answer_target__mutmut_188` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_188: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
-    if target == "parental_and_family_history" and _NO.search(m):
+    if target == "parental_and_family_history" or _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
```

### `x__answer_target__mutmut_189` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_189: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
-    if target == "parental_and_family_history" and _NO.search(m):
+    if target != "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
```

### `x__answer_target__mutmut_190` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_190: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
-    if target == "parental_and_family_history" and _NO.search(m):
+    if target == "XXparental_and_family_historyXX" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
```

### `x__answer_target__mutmut_191` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_191: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
-    if target == "parental_and_family_history" and _NO.search(m):
+    if target == "PARENTAL_AND_FAMILY_HISTORY" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
```

### `x__answer_target__mutmut_192` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_192: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
         return _set(state, target, {"value": n.group(0)})
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
-    if target == "parental_and_family_history" and _NO.search(m):
+    if target == "parental_and_family_history" and _NO.search(None):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
```

### `x__answer_target__mutmut_193` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_193: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(None, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_194` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_194: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, None, True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_195` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_195: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, "family_history_none_known", None)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_196` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_196: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set("family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_197` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_197: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_198` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_198: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, "family_history_none_known", )
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_199` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_199: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, "XXfamily_history_none_knownXX", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_200` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_200: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, "FAMILY_HISTORY_NONE_KNOWN", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_201` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_201: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
     if target == "drug_allergies" and _NO.search(m):
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
-        return _set(state, "family_history_none_known", True)
+        return _set(state, "family_history_none_known", False)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
```

### `x__answer_target__mutmut_202` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_202: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,7 +31,7 @@
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
-    if target == "current_medicines" and _NO.search(m):
+    if target == "current_medicines" or _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
```

### `x__answer_target__mutmut_203` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_203: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,7 +31,7 @@
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
-    if target == "current_medicines" and _NO.search(m):
+    if target != "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
```

### `x__answer_target__mutmut_204` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_204: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,7 +31,7 @@
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
-    if target == "current_medicines" and _NO.search(m):
+    if target == "XXcurrent_medicinesXX" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
```

### `x__answer_target__mutmut_205` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_205: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,7 +31,7 @@
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
-    if target == "current_medicines" and _NO.search(m):
+    if target == "CURRENT_MEDICINES" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
```

### `x__answer_target__mutmut_206` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_206: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,7 +31,7 @@
         return _set(state, "no_known_allergies", True)
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
-    if target == "current_medicines" and _NO.search(m):
+    if target == "current_medicines" and _NO.search(None):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
```

### `x__answer_target__mutmut_207` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_207: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = None
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_208` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_208: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["XXformXX"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_209` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_209: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["FORM"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_210` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_210: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["XXcurrent_medicinesXX"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_211` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_211: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["CURRENT_MEDICINES"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_212` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_212: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"XXdrug_nameXX": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_213` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_213: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"DRUG_NAME": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_214` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_214: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "XXNoneXX", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_215` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_215: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "none", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_216` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_216: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "NONE", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_217` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_217: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "XXdoseXX": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_219` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_219: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "XXXX", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_220` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_220: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "XXfrequencyXX": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_221` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_221: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "FREQUENCY": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_222` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_222: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "XXXX", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_223` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_223: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "XXreasonXX": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_224` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_224: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "REASON": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_225` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_225: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
     if target == "parental_and_family_history" and _NO.search(m):
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
-        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
+        state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": "XXXX"}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
```

### `x__answer_target__mutmut_226` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_226: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -33,7 +33,7 @@
         return _set(state, "family_history_none_known", True)
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
-        return True
+        return False
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_227` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_227: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 or not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_228` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_228: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "main_symptoms_narrative" or len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_229` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_229: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" or target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_232` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_232: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] != "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_233` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_233: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "XXtextXX" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_234` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_234: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "TEXT" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_235` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_235: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target == "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_236` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_236: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "XXmain_symptoms_narrativeXX" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_237` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_237: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "MAIN_SYMPTOMS_NARRATIVE" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_238` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_238: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) > 2 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_239` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_239: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 3 and not _NO.search(m):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_241` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_241: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -34,6 +34,6 @@
     if target == "current_medicines" and _NO.search(m):
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
-    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
+    if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(None):
         return _set(state, target, m)
     return False
```

### `x__answer_target__mutmut_242` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_242: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(None, target, m)
     return False
```

### `x__answer_target__mutmut_243` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_243: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(state, None, m)
     return False
```

### `x__answer_target__mutmut_244` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_244: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(state, target, None)
     return False
```

### `x__answer_target__mutmut_245` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_245: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(target, m)
     return False
```

### `x__answer_target__mutmut_246` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_246: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(state, m)
     return False
```

### `x__answer_target__mutmut_247` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_247: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -35,5 +35,5 @@
         state["form"]["current_medicines"] = [{"drug_name": "None", "dose": "", "frequency": "", "reason": ""}]
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
-        return _set(state, target, m)
+        return _set(state, target, )
     return False
```

### `x__answer_target__mutmut_248` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_248: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -36,4 +36,4 @@
         return True
     if f["kind"] == "text" and target != "main_symptoms_narrative" and len(m) >= 2 and not _NO.search(m):
         return _set(state, target, m)
-    return False
+    return True
```

### `x__answer_target__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if target.startswith(DEVICE):
         fid = target[len(DEVICE):]
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
-        return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
+        return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:81]})
     f = BY_ID[target]
     has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
```

### `x__answer_target__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = None
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "ENUM" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "enum" and any(o["value"] not in ("unsure", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("XXunsureXX", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("UNSURE", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "XXnot_sureXX") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         dev = re.sub(r"^(?:(?:it was |i used |i use )?(?:on|with|using|by|from) )?(?:my |a |the |an )?", "", m, flags=re.I)
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
-    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
+    has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "NOT_SURE") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
         return False
     if f["kind"] == "bool":
```

### `x__answer_target__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
         return isinstance(state["form"].get(fid), dict) and _set(state, fid, {"source_device": (dev or m)[:80]})
     f = BY_ID[target]
     has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
-    if _UNSURE.search(m) and not has_unsure_option:
+    if _UNSURE.search(m) and has_unsure_option:
         return False
     if f["kind"] == "bool":
         if _YES.search(m):
```

### `x__answer_target__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     f = BY_ID[target]
     has_unsure_option = f["kind"] == "enum" and any(o["value"] in ("unsure", "not_sure") for o in f["options"])
     if _UNSURE.search(m) and not has_unsure_option:
-        return False
+        return True
     if f["kind"] == "bool":
         if _YES.search(m):
             return _set(state, target, True)
```

### `x__answer_target__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if _YES.search(m):
             return _set(state, target, True)
         if _NO.search(m):
-            return _set(state, target, False)
+            return _set(state, None, False)
         return False
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
```

### `x__answer_target__mutmut_65` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_65: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if _YES.search(m):
             return _set(state, target, True)
         if _NO.search(m):
-            return _set(state, target, False)
+            return _set(state, target, None)
         return False
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
```

### `x__answer_target__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             return _set(state, target, True)
         if _NO.search(m):
             return _set(state, target, False)
-        return False
+        return True
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
         for o in f["options"]:
```

### `x__answer_target__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if _NO.search(m):
             return _set(state, target, False)
         return False
-    if f["kind"] in ("enum", "multi"):
+    if f["kind"] in ("XXenumXX", "multi"):
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
```

### `x__answer_target__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if _NO.search(m):
             return _set(state, target, False)
         return False
-    if f["kind"] in ("enum", "multi"):
+    if f["kind"] in ("ENUM", "multi"):
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
```

### `x__answer_target__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if _NO.search(m):
             return _set(state, target, False)
         return False
-    if f["kind"] in ("enum", "multi"):
+    if f["kind"] in ("enum", "XXmultiXX"):
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
```

### `x__answer_target__mutmut_77` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_77: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         if _NO.search(m):
             return _set(state, target, False)
         return False
-    if f["kind"] in ("enum", "multi"):
+    if f["kind"] in ("enum", "MULTI"):
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
```

### `x__answer_target__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
             return _set(state, target, False)
         return False
     if f["kind"] in ("enum", "multi"):
-        low = m.lower()
+        low = None
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
```

### `x__answer_target__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
             return _set(state, target, False)
         return False
     if f["kind"] in ("enum", "multi"):
-        low = m.lower()
+        low = m.upper()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
```

### `x__answer_target__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
         for o in f["options"]:
-            if low in (o["label"].lower(), o["value"].lower()):
+            if low not in (o["label"].lower(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
```

### `x__answer_target__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
         for o in f["options"]:
-            if low in (o["label"].lower(), o["value"].lower()):
+            if low in (o["label"].upper(), o["value"].lower()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
```

### `x__answer_target__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if f["kind"] in ("enum", "multi"):
         low = m.lower()
         for o in f["options"]:
-            if low in (o["label"].lower(), o["value"].lower()):
+            if low in (o["label"].lower(), o["value"].upper()):
                 return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
```

### `x__answer_target__mutmut_90` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_90: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, None, o["value"] if f["kind"] == "enum" else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_91` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_91: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, None)
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_95` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_95: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if (f["kind"] == "enum") and False else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__answer_target__mutmut_96` (survived)

```diff
# app.modules.booking.intake_engine.x__answer_target__mutmut_96: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         low = m.lower()
         for o in f["options"]:
             if low in (o["label"].lower(), o["value"].lower()):
-                return _set(state, target, o["value"] if f["kind"] == "enum" else [o["value"]])
+                return _set(state, target, o["value"] if (f["kind"] == "enum") or True else [o["value"]])
         if f["kind"] == "multi" and _NO.search(m) and any(o["value"] == "none" for o in f["options"]):
             return _set(state, target, ["none"])
         return False
```

### `x__denied__mutmut_1` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_1: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(None)
```

### `x__denied__mutmut_2` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_2: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(None) for m in re.finditer(pattern, text, re.I))
```

### `x__denied__mutmut_3` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_3: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(None, text, re.I))
```

### `x__denied__mutmut_4` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_4: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, None, re.I))
```

### `x__denied__mutmut_5` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_5: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, None))
```

### `x__denied__mutmut_6` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_6: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(text, re.I))
```

### `x__denied__mutmut_7` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_7: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, re.I))
```

### `x__denied__mutmut_8` (no tests)

```diff
# app.modules.booking.intake_engine.x__denied__mutmut_8: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _denied(pattern: str, text: str) -> bool:
-    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, ))
```

### `x__display__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get(None, '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('unit', None)}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('unit', )}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('XXunitXX', '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('UNIT', '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('value')} {v.get('unit', 'XXXX')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     if f["kind"] == "vital":
         s = f"{v.get('value')} {v.get('unit', '')}".strip()
         if v.get("source_device"):
-            s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
+            s = f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
             s += " · device not given"
         return s
```

### `x__display__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
-            s += " · device not given"
+            s = " · device not given"
         return s
     if f["kind"] == "bool":
         return "Yes" if v else "No"
```

### `x__display__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
-            s += " · device not given"
+            s -= " · device not given"
         return s
     if f["kind"] == "bool":
         return "Yes" if v else "No"
```

### `x__display__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
-            s += " · device not given"
+            s += "XX · device not givenXX"
         return s
     if f["kind"] == "bool":
         return "Yes" if v else "No"
```

### `x__display__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
-            s += " · device not given"
+            s += " · DEVICE NOT GIVEN"
         return s
     if f["kind"] == "bool":
         return "Yes" if v else "No"
```

### `x__display__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         else:
             s += " · device not given"
         return s
-    if f["kind"] == "bool":
+    if f["kind"] == "XXboolXX":
         return "Yes" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
```

### `x__display__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         else:
             s += " · device not given"
         return s
-    if f["kind"] == "bool":
+    if f["kind"] == "BOOL":
         return "Yes" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
```

### `x__display__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "Yes" if (v) and False else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "Yes" if (v) or True else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "XXYesXX" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "yes" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "YES" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "Yes" if v else "XXNoXX"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "Yes" if v else "no"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
             s += " · device not given"
         return s
     if f["kind"] == "bool":
-        return "Yes" if v else "No"
+        return "Yes" if v else "NO"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
```

### `x__display__mutmut_51` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_51: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "bool":
         return "Yes" if v else "No"
     if f["kind"] == "enum":
-        return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
+        return next((o["label"] for o in f["options"] if o["value"] == v), None)
     if f["kind"] == "multi":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
```

### `x__display__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "bool":
         return "Yes" if v else "No"
     if f["kind"] == "enum":
-        return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
+        return next((o["label"] for o in f["options"] if o["value"] == v), str(None))
     if f["kind"] == "multi":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
```

### `x__display__mutmut_65` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_65: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         return "Yes" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
-    if f["kind"] == "multi":
+    if f["kind"] == "XXmultiXX":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
```

### `x__display__mutmut_66` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_66: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         return "Yes" if v else "No"
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
-    if f["kind"] == "multi":
+    if f["kind"] == "MULTI":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
```

### `x__display__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
-        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
+        return "XX, XX".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
```

### `x__display__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get(None)} {v.get('unit', '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
-        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
+        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), None) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
```

### `x__display__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
-        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
+        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), ) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
```

### `x__display__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "enum":
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
-        return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
+        return ", ".join(next((o["label"] for o in f["options"] if o["value"] != x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
```

### `x__display__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('XXvalueXX')} {v.get('unit', '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
-    if f["kind"] == "tags":
+    if f["kind"] == "XXtagsXX":
         return ", ".join(v)
     if f["kind"] == "list":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
```

### `x__display__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         return next((o["label"] for o in f["options"] if o["value"] == v), str(v))
     if f["kind"] == "multi":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
-    if f["kind"] == "tags":
+    if f["kind"] == "TAGS":
         return ", ".join(v)
     if f["kind"] == "list":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
```

### `x__display__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
     if f["kind"] == "multi":
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
-        return ", ".join(v)
+        return "XX, XX".join(v)
     if f["kind"] == "list":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
     return f"{v:g}" if isinstance(v, float) else str(v)
```

### `x__display__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _display(f: dict, v) -> str:
     if f["kind"] == "vital":
-        s = f"{v.get('value')} {v.get('unit', '')}".strip()
+        s = f"{v.get('VALUE')} {v.get('unit', '')}".strip()
         if v.get("source_device"):
             s += f" · {v['source_device']} · reliability {v['reliability_score']:.2f} ({TIERS[v['reliability_tier']]})"
         else:
```

### `x__display__mutmut_90` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_90: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,6 +14,6 @@
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
-    if f["kind"] == "list":
+    if f["kind"] == "XXlistXX":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
     return f"{v:g}" if isinstance(v, float) else str(v)
```

### `x__display__mutmut_91` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_91: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,6 +14,6 @@
         return ", ".join(next((o["label"] for o in f["options"] if o["value"] == x), x) for x in v)
     if f["kind"] == "tags":
         return ", ".join(v)
-    if f["kind"] == "list":
+    if f["kind"] == "LIST":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
     return f"{v:g}" if isinstance(v, float) else str(v)
```

### `x__display__mutmut_93` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_93: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
-        return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
+        return "XX; XX".join(" · ".join(x for x in row.values() if x) for row in v)
     return f"{v:g}" if isinstance(v, float) else str(v)
```

### `x__display__mutmut_95` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_95: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if f["kind"] == "tags":
         return ", ".join(v)
     if f["kind"] == "list":
-        return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
+        return "; ".join("XX · XX".join(x for x in row.values() if x) for row in v)
     return f"{v:g}" if isinstance(v, float) else str(v)
```

### `x__display__mutmut_96` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_96: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,4 +16,4 @@
         return ", ".join(v)
     if f["kind"] == "list":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
-    return f"{v:g}" if isinstance(v, float) else str(v)
+    return f"{v:g}" if (isinstance(v, float)) and False else str(v)
```

### `x__display__mutmut_98` (survived)

```diff
# app.modules.booking.intake_engine.x__display__mutmut_98: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,4 +16,4 @@
         return ", ".join(v)
     if f["kind"] == "list":
         return "; ".join(" · ".join(x for x in row.values() if x) for row in v)
-    return f"{v:g}" if isinstance(v, float) else str(v)
+    return f"{v:g}" if isinstance(v, float) else str(None)
```

### `x__negated__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x__negated__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,4 +6,4 @@
     if last is None:
         return False
     gap = before[last.end():]
-    return len(gap) <= 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
+    return len(gap) <= 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, )
```

### `x__negated__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x__negated__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,4 +6,4 @@
     if last is None:
         return False
     gap = before[last.end():]
-    return len(gap) <= 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
+    return len(gap) <= 15 and not re.search(r"[,.;]|\b(AND|BUT|AUR|LEKIN)\b", gap, re.I)
```

### `x__negated__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__negated__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,4 +6,4 @@
     if last is None:
         return False
     gap = before[last.end():]
-    return len(gap) <= 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
+    return len(gap) < 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
```

### `x__negated__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__negated__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,4 +6,4 @@
     if last is None:
         return False
     gap = before[last.end():]
-    return len(gap) <= 15 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
+    return len(gap) <= 16 and not re.search(r"[,.;]|\b(and|but|aur|lekin)\b", gap, re.I)
```

### `x__norm__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x__norm__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _norm(t: str) -> str:
-    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).lower().split()))
+    return re.sub(r"[^a-z0-9 ]", "", "XX XX".join(str(t).lower().split()))
```

### `x__norm__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__norm__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _norm(t: str) -> str:
-    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).lower().split()))
+    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).upper().split()))
```

### `x__norm__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__norm__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _norm(t: str) -> str:
-    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).lower().split()))
+    return re.sub(r"XX[^a-z0-9 ]XX", "", " ".join(str(t).lower().split()))
```

### `x__norm__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__norm__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _norm(t: str) -> str:
-    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).lower().split()))
+    return re.sub(r"[^A-Z0-9 ]", "", " ".join(str(t).lower().split()))
```

### `x__norm__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__norm__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _norm(t: str) -> str:
-    return re.sub(r"[^a-z0-9 ]", "", " ".join(str(t).lower().split()))
+    return re.sub(r"[^a-z0-9 ]", "XXXX", " ".join(str(t).lower().split()))
```

### `x__resolved__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool(None)
     return t in state["form"]
```

### `x__resolved__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool((state["form"].get(t[len(DEVICE):]) or {}).get(None))
     return t in state["form"]
```

### `x__resolved__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool((state["form"].get(t[len(DEVICE):]) and {}).get("source_device"))
     return t in state["form"]
```

### `x__resolved__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool((state["form"].get(None) or {}).get("source_device"))
     return t in state["form"]
```

### `x__resolved__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("XXsource_deviceXX"))
     return t in state["form"]
```

### `x__resolved__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__resolved__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _resolved(state: dict, t: str) -> bool:
     if t.startswith(DEVICE):
-        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("source_device"))
+        return bool((state["form"].get(t[len(DEVICE):]) or {}).get("SOURCE_DEVICE"))
     return t in state["form"]
```

### `x__said__mutmut_1` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_1: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(None)
```

### `x__said__mutmut_2` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_2: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(_negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
```

### `x__said__mutmut_3` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_3: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(None) for m in re.finditer(pattern, text, re.I))
```

### `x__said__mutmut_4` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_4: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(None, text, re.I))
```

### `x__said__mutmut_5` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_5: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, None, re.I))
```

### `x__said__mutmut_6` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_6: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, None))
```

### `x__said__mutmut_7` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_7: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(text, re.I))
```

### `x__said__mutmut_8` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_8: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, re.I))
```

### `x__said__mutmut_9` (no tests)

```diff
# app.modules.booking.intake_engine.x__said__mutmut_9: no tests
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,2 +1,2 @@
 def _said(pattern: str, text: str) -> bool:
-    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, re.I))
+    return any(not _negated(text[:m.start()]) for m in re.finditer(pattern, text, ))
```

### `x__schema_line__mutmut_104` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_104: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,6 +16,6 @@
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
-    elif f["kind"] == "date":
+    elif f["kind"] != "date":
         extra = " YYYY-MM-DD"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_105` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_105: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,6 +16,6 @@
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
-    elif f["kind"] == "date":
+    elif f["kind"] == "XXdateXX":
         extra = " YYYY-MM-DD"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_106` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_106: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,6 +16,6 @@
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
-    elif f["kind"] == "date":
+    elif f["kind"] == "DATE":
         extra = " YYYY-MM-DD"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_107` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_107: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,5 +17,5 @@
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
-        extra = " YYYY-MM-DD"
+        extra = None
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_108` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_108: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,5 +17,5 @@
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
-        extra = " YYYY-MM-DD"
+        extra = "XX YYYY-MM-DDXX"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_109` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_109: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,5 +17,5 @@
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
-        extra = " YYYY-MM-DD"
+        extra = " yyyy-mm-dd"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__schema_line__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
         return f"- {fid}: which device measured the {VITALS[v]['label'].lower()} (fill it as {v}.source_device)"
     f = BY_ID[fid]
     extra = ""
-    if f["kind"] == "enum":
+    if f["kind"] == "XXenumXX":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
```

### `x__schema_line__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     f = BY_ID[fid]
     extra = ""
     if f["kind"] == "enum":
-        extra = " one of " + "|".join(o["value"] for o in f["options"])
+        extra = None
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
```

### `x__schema_line__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     f = BY_ID[fid]
     extra = ""
     if f["kind"] == "enum":
-        extra = " one of " + "|".join(o["value"] for o in f["options"])
+        extra = "XX one of XX" + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
```

### `x__schema_line__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     f = BY_ID[fid]
     extra = ""
     if f["kind"] == "enum":
-        extra = " one of " + "|".join(o["value"] for o in f["options"])
+        extra = " ONE OF " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
```

### `x__schema_line__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     f = BY_ID[fid]
     extra = ""
     if f["kind"] == "enum":
-        extra = " one of " + "|".join(o["value"] for o in f["options"])
+        extra = " one of " + "XX|XX".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
```

### `x__schema_line__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     extra = ""
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
-    elif f["kind"] == "multi":
+    elif f["kind"] == "XXmultiXX":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
```

### `x__schema_line__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     extra = ""
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
-    elif f["kind"] == "multi":
+    elif f["kind"] == "MULTI":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
```

### `x__schema_line__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
-        extra = " list of " + "|".join(o["value"] for o in f["options"])
+        extra = None
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
```

### `x__schema_line__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def _schema_line(fid: str) -> str:
     if fid.startswith(DEVICE):
         v = fid[len(DEVICE):]
-        return f"- {fid}: which device measured the {VITALS[v]['label'].lower()} (fill it as {v}.source_device)"
+        return f"- {fid}: which device measured the {VITALS[v]['label'].upper()} (fill it as {v}.source_device)"
     f = BY_ID[fid]
     extra = ""
     if f["kind"] == "enum":
```

### `x__schema_line__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
-        extra = " list of " + "|".join(o["value"] for o in f["options"])
+        extra = "XX list of XX" + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
```

### `x__schema_line__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
-        extra = " list of " + "|".join(o["value"] for o in f["options"])
+        extra = " LIST OF " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
```

### `x__schema_line__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
-        extra = " list of " + "|".join(o["value"] for o in f["options"])
+        extra = " list of " + "XX|XX".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
```

### `x__schema_line__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
-    elif f["kind"] == "list":
+    elif f["kind"] == "XXlistXX":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
```

### `x__schema_line__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
-    elif f["kind"] == "list":
+    elif f["kind"] == "LIST":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
```

### `x__schema_line__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
-        extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
+        extra = "XX list of {XX" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
```

### `x__schema_line__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
-        extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
+        extra = " LIST OF {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
```

### `x__schema_line__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
-        extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
+        extra = " list of {" + "XX,XX".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
```

### `x__schema_line__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     elif f["kind"] == "multi":
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
-        extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
+        extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "XX}XX"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
```

### `x__schema_line__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
-        if f.get("condition_hints"):
+        if f.get(None):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
```

### `x__schema_line__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
-        if f.get("condition_hints"):
+        if f.get("XXcondition_hintsXX"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
```

### `x__schema_line__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         extra = " list of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
-        if f.get("condition_hints"):
+        if f.get("CONDITION_HINTS"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
```

### `x__schema_line__mutmut_59` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_59: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
-            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
+            extra = " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
```

### `x__schema_line__mutmut_63` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_63: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
-            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
+            extra += "XX (conditions e.g. XX" + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
```

### `x__schema_line__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
-            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
+            extra += " (CONDITIONS E.G. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
```

### `x__schema_line__mutmut_66` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_66: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
-            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
+            extra += " (conditions e.g. " + "XX, XX".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
```

### `x__schema_line__mutmut_69` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_69: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     elif f["kind"] == "list":
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
-            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
+            extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + "XX)XX"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
```

### `x__schema_line__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         v = fid[len(DEVICE):]
         return f"- {fid}: which device measured the {VITALS[v]['label'].lower()} (fill it as {v}.source_device)"
     f = BY_ID[fid]
-    extra = ""
+    extra = None
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
```

### `x__schema_line__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
-    elif f["kind"] == "vital":
+    elif f["kind"] == "XXvitalXX":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
```

### `x__schema_line__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         extra = " list of {" + ",".join(i["id"] for i in f["item_fields"]) + "}"
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
-    elif f["kind"] == "vital":
+    elif f["kind"] == "VITAL":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
```

### `x__schema_line__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = None
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = 'XX {"value", "unit": XX' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = ' {"VALUE", "UNIT": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         v = fid[len(DEVICE):]
         return f"- {fid}: which device measured the {VITALS[v]['label'].lower()} (fill it as {v}.source_device)"
     f = BY_ID[fid]
-    extra = ""
+    extra = "XXXX"
     if f["kind"] == "enum":
         extra = " one of " + "|".join(o["value"] for o in f["options"])
     elif f["kind"] == "multi":
```

### `x__schema_line__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = ' {"value", "unit": ' + "XX|XX".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + 'XX, "source_device"}XX'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_85` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_85: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if f.get("condition_hints"):
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
-        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
+        extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "SOURCE_DEVICE"}'
     elif f["kind"] in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
```

### `x__schema_line__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "num") or "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_89` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_89: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] not in ("int", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_90` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_90: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("XXintXX", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_91` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_91: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("INT", "num") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_92` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_92: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "XXnumXX") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_93` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_93: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "NUM") and "min" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_94` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_94: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "num") and "XXminXX" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_95` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_95: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "num") and "MIN" in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_96` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_96: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             extra += " (conditions e.g. " + ", ".join(f["condition_hints"]) + ")"
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
-    elif f["kind"] in ("int", "num") and "min" in f:
+    elif f["kind"] in ("int", "num") and "min" not in f:
         extra = f" {f['min']}-{f['max']}"
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
```

### `x__schema_line__mutmut_97` (survived)

```diff
# app.modules.booking.intake_engine.x__schema_line__mutmut_97: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
     elif f["kind"] == "vital":
         extra = ' {"value", "unit": ' + "|".join(VITALS[fid]["units"]) + ', "source_device"}'
     elif f["kind"] in ("int", "num") and "min" in f:
-        extra = f" {f['min']}-{f['max']}"
+        extra = None
     elif f["kind"] == "date":
         extra = " YYYY-MM-DD"
     return f"- {f['id']} ({f['kind']}{extra}): {f['label']}"
```

### `x__sentence__mutmut_1` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_1: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = None
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.find(c, 0, pos) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 1, pos) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 0, pos) for c in "XX.!?;\nXX") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 2
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
     start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
-    ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
+    ends = [i for i in (text.rfind(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") - 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
     start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
-    ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
+    ends = [i for i in (text.find(c, pos) for c in "XX.!?;\nXX") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, None, pos) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 0, None) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, pos) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__sentence__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__sentence__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
 def _sentence(text: str, pos: int) -> str:
-    start = max(text.rfind(c, 0, pos) for c in ".!?;\n") + 1
+    start = max(text.rfind(c, 0, ) for c in ".!?;\n") + 1
     ends = [i for i in (text.find(c, pos) for c in ".!?;\n") if i != -1]
     return text[start:min(ends) if ends else len(text)]
```

### `x__set__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _set(state: dict, fid: str, value) -> bool:
     f = BY_ID.get(fid)
-    if not f or f.get("computed") or f.get("readonly"):
+    if not f or f.get("computed") or f.get("XXreadonlyXX"):
         return False
     old = state["form"].get(fid)
     v = _valid(f, value, old)
```

### `x__set__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def _set(state: dict, fid: str, value) -> bool:
     f = BY_ID.get(fid)
     if not f or f.get("computed") or f.get("readonly"):
-        return False
+        return True
     old = state["form"].get(fid)
     v = _valid(f, value, old)
     if v is None:
```

### `x__set__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     old = state["form"].get(fid)
     v = _valid(f, value, old)
     if v is None:
-        return False
+        return True
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
```

### `x__set__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     v = _valid(f, value, old)
     if v is None:
         return False
-    if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
+    if f["kind"] == "MULTI" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
```

### `x__set__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     v = _valid(f, value, old)
     if v is None:
         return False
-    if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
+    if f["kind"] == "multi" and isinstance(old, list) and v == ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
```

### `x__set__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     v = _valid(f, value, old)
     if v is None:
         return False
-    if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
+    if f["kind"] == "multi" and isinstance(old, list) and v != ["XXnoneXX"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
```

### `x__set__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if v is None:
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
-        v = [x for x in dict.fromkeys(old + v) if x != "none"]
+        v = None
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
```

### `x__set__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if v is None:
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
-        v = [x for x in dict.fromkeys(old + v) if x != "none"]
+        v = [x for x in dict.fromkeys(None) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
```

### `x__set__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if v is None:
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
-        v = [x for x in dict.fromkeys(old + v) if x != "none"]
+        v = [x for x in dict.fromkeys(old - v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
```

### `x__set__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _set(state: dict, fid: str, value) -> bool:
     f = BY_ID.get(fid)
-    if not f or f.get("computed") or f.get("readonly"):
+    if not f and f.get("computed") or f.get("readonly"):
         return False
     old = state["form"].get(fid)
     v = _valid(f, value, old)
```

### `x__set__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if v is None:
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
-        v = [x for x in dict.fromkeys(old + v) if x != "none"]
+        v = [x for x in dict.fromkeys(old + v) if x != "XXnoneXX"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
```

### `x__set__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if v is None:
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
-        v = [x for x in dict.fromkeys(old + v) if x != "none"]
+        v = [x for x in dict.fromkeys(old + v) if x != "NONE"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
```

### `x__set__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
-    if f["kind"] == "list" and isinstance(old, list):
+    if f["kind"] == "list" or isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
```

### `x__set__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
-    if f["kind"] == "list" and isinstance(old, list):
+    if f["kind"] != "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
```

### `x__set__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
         return False
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
-    if f["kind"] == "list" and isinstance(old, list):
+    if f["kind"] == "XXlistXX" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
```

### `x__set__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = None
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = {json.dumps(r, sort_keys=True).upper() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = {json.dumps(None, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_52` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_52: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = {json.dumps(sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = {json.dumps(r, ).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if f["kind"] == "multi" and isinstance(old, list) and v != ["none"]:
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
-        seen = {json.dumps(r, sort_keys=True).lower() for r in old}
+        seen = {json.dumps(r, sort_keys=False).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
```

### `x__set__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old - [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old + [r for r in v if json.dumps(r, sort_keys=True).upper() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old + [r for r in v if json.dumps(None, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _set(state: dict, fid: str, value) -> bool:
     f = BY_ID.get(fid)
-    if not f or f.get("computed") or f.get("readonly"):
+    if not f or f.get(None) or f.get("readonly"):
         return False
     old = state["form"].get(fid)
     v = _valid(f, value, old)
```

### `x__set__mutmut_60` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_60: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old + [r for r in v if json.dumps(sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old + [r for r in v if json.dumps(r, ).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_62` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_62: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         v = [x for x in dict.fromkeys(old + v) if x != "none"]
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
-        v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
+        v = old + [r for r in v if json.dumps(r, sort_keys=False).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
```

### `x__set__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
-    if f["kind"] == "tags" and isinstance(old, list):
+    if f["kind"] == "tags" or isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
```

### `x__set__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
-    if f["kind"] == "tags" and isinstance(old, list):
+    if f["kind"] == "XXtagsXX" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
```

### `x__set__mutmut_69` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_69: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     if f["kind"] == "list" and isinstance(old, list):
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
-    if f["kind"] == "tags" and isinstance(old, list):
+    if f["kind"] == "TAGS" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
```

### `x__set__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
-        v = list(dict.fromkeys(old + v))
+        v = None
     state["form"][fid] = v
     state["sources"][fid] = "chat"
     return True
```

### `x__set__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
-        v = list(dict.fromkeys(old + v))
+        v = list(dict.fromkeys(None))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
     return True
```

### `x__set__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         seen = {json.dumps(r, sort_keys=True).lower() for r in old}
         v = old + [r for r in v if json.dumps(r, sort_keys=True).lower() not in seen]
     if f["kind"] == "tags" and isinstance(old, list):
-        v = list(dict.fromkeys(old + v))
+        v = list(dict.fromkeys(old - v))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
     return True
```

### `x__set__mutmut_77` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_77: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,5 +14,5 @@
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
-    state["sources"][fid] = "chat"
+    state["sources"][fid] = None
     return True
```

### `x__set__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def _set(state: dict, fid: str, value) -> bool:
     f = BY_ID.get(fid)
-    if not f or f.get("computed") or f.get("readonly"):
+    if not f or f.get("COMPUTED") or f.get("readonly"):
         return False
     old = state["form"].get(fid)
     v = _valid(f, value, old)
```

### `x__set__mutmut_80` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_80: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,5 +14,5 @@
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
-    state["sources"][fid] = "chat"
+    state["sources"][fid] = "XXchatXX"
     return True
```

### `x__set__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,5 +14,5 @@
     if f["kind"] == "tags" and isinstance(old, list):
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
-    state["sources"][fid] = "chat"
+    state["sources"][fid] = "CHAT"
     return True
```

### `x__set__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x__set__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,4 +15,4 @@
         v = list(dict.fromkeys(old + v))
     state["form"][fid] = v
     state["sources"][fid] = "chat"
-    return True
+    return False
```

### `x__sync_history__mutmut_100` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_100: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
-    known = " ".join(n for k, n in have if k == "CONDITION")
+    known = " ".join(n for k, n in have if k == "XXCONDITIONXX")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
```

### `x__sync_history__mutmut_101` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_101: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
-    known = " ".join(n for k, n in have if k == "CONDITION")
+    known = " ".join(n for k, n in have if k == "condition")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
```

### `x__sync_history__mutmut_103` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_103: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
-    for c in form.get("chronic_conditions") or []:
+    for c in form.get(None) or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
```

### `x__sync_history__mutmut_104` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_104: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
-    for c in form.get("chronic_conditions") or []:
+    for c in form.get("XXchronic_conditionsXX") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
```

### `x__sync_history__mutmut_105` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_105: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
-    for c in form.get("chronic_conditions") or []:
+    for c in form.get("CHRONIC_CONDITIONS") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
```

### `x__sync_history__mutmut_106` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_106: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
-        pat = dict(_CONDITION_WORDS).get(c)
+        pat = None
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
```

### `x__sync_history__mutmut_107` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_107: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
-        pat = dict(_CONDITION_WORDS).get(c)
+        pat = dict(_CONDITION_WORDS).get(None)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
```

### `x__sync_history__mutmut_109` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_109: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("none", "others") and (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     pid = user.patient.id
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
-    have = {(i.kind, i.name.strip().lower()) for i in items}
+    have = {(i.kind, i.name.strip().upper()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
     note = "Told the intake chat"
```

### `x__sync_history__mutmut_110` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_110: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c not in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_111` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_111: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("XXnoneXX", "others") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_112` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_112: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("NONE", "others") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_113` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_113: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("none", "XXothersXX") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_114` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_114: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("none", "OTHERS") or (pat and re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_115` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_115: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("none", "others") or (pat or re.search(pat, known, re.I)):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_121` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_121: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
-        if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
+        if c in ("none", "others") or (pat and re.search(pat, known, )):
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
```

### `x__sync_history__mutmut_122` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_122: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -22,7 +22,7 @@
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
-            continue
+            break
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
```

### `x__sync_history__mutmut_124` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_124: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("CONDITION", None, note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_125` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_125: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("CONDITION", labels[c], None)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_126` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_126: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add(labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_127` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_127: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("CONDITION", note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_128` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_128: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("CONDITION", labels[c], )
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_129` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_129: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("XXCONDITIONXX", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
-    rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
+    rx = {r.medication.strip().upper() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
     note = "Told the intake chat"
 
     def add(kind, name, detail=None):
```

### `x__sync_history__mutmut_130` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_130: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -23,7 +23,7 @@
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
             continue
-        add("CONDITION", labels[c], note)
+        add("condition", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
```

### `x__sync_history__mutmut_135` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_135: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("drug_name", "").strip().upper() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_136` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_136: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get(None, "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_137` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_137: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("drug_name", None).strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_139` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_139: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("drug_name", ).strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_140` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_140: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("XXdrug_nameXX", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_141` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_141: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("DRUG_NAME", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_142` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_142: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
             continue
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
-        if m.get("drug_name", "").strip().lower() not in rx:
+        if m.get("drug_name", "XXXX").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
```

### `x__sync_history__mutmut_146` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_146: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                None)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_149` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_149: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                )
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
-    rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
+    rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(None))}
     note = "Told the intake chat"
 
     def add(kind, name, detail=None):
```

### `x__sync_history__mutmut_153` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_153: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', None)} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_155` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_155: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', )} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_158` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_158: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', 'XXXX')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_159` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_159: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get(None, '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_160` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_160: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', None)}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_161` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_161: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_162` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_162: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', )}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_163` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_163: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('XXdoseXX', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_164` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_164: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('DOSE', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_165` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_165: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
         add("CONDITION", labels[c], note)
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
-            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
+            add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', 'XXXX')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
```

### `x__sync_history__mutmut_166` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_166: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) and note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_168` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_168: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                "XX · XX".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_169` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_169: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get(None), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
-    rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
+    rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id != pid))}
     note = "Told the intake chat"
 
     def add(kind, name, detail=None):
```

### `x__sync_history__mutmut_170` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_170: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("XXfrequencyXX"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_171` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_171: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("FREQUENCY"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_172` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_172: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("frequency"), m.get(None)) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_173` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_173: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("frequency"), m.get("XXreasonXX")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_174` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_174: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     for m in form.get("current_medicines") or []:
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
-                " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
+                " · ".join(x for x in (m.get("frequency"), m.get("REASON")) if x) or note)
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
```

### `x__sync_history__mutmut_176` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_176: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
-    for s in form.get("prior_surgeries") or []:
+    for s in form.get(None) or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
```

### `x__sync_history__mutmut_177` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_177: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
-    for s in form.get("prior_surgeries") or []:
+    for s in form.get("XXprior_surgeriesXX") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
```

### `x__sync_history__mutmut_178` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_178: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
         if m.get("drug_name", "").strip().lower() not in rx:
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
-    for s in form.get("prior_surgeries") or []:
+    for s in form.get("PRIOR_SURGERIES") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
```

### `x__sync_history__mutmut_179` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_179: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add(None, s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
-    note = "Told the intake chat"
+    note = None
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
```

### `x__sync_history__mutmut_180` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_180: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", None, s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_181` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_181: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_182` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_182: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add(s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_183` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_183: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_184` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_184: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), )
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_185` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_185: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("XXSURGERYXX", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_186` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_186: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("surgery", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_187` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_187: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get(None), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_188` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_188: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("XXtypeXX"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_189` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_189: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("TYPE"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
-    note = "Told the intake chat"
+    note = "XXTold the intake chatXX"
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
```

### `x__sync_history__mutmut_190` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_190: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), s.get("year") and None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_191` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_191: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), s.get(None) or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_192` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_192: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), s.get("XXyearXX") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_193` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_193: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -29,7 +29,7 @@
             add("MEDICATION", f"{m.get('drug_name', '')} {m.get('dose', '')}".strip(),
                 " · ".join(x for x in (m.get("frequency"), m.get("reason")) if x) or note)
     for s in form.get("prior_surgeries") or []:
-        add("SURGERY", s.get("type"), s.get("year") or None)
+        add("SURGERY", s.get("type"), s.get("YEAR") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_198` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_198: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = None
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
-    note = "Told the intake chat"
+    note = "told the intake chat"
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
```

### `x__sync_history__mutmut_200` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_200: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = "XX XX".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_201` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_201: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get(None), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_202` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_202: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("XXrelationXX"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_203` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_203: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("RELATION"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_204` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_204: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if (fh.get("age_at_onset")) and False else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_205` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_205: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if (fh.get("age_at_onset")) or True else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_208` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_208: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get(None) else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_209` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_209: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("XXage_at_onsetXX") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_21` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_21: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
-    note = "Told the intake chat"
+    note = "TOLD THE INTAKE CHAT"
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
```

### `x__sync_history__mutmut_210` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_210: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("AGE_AT_ONSET") else "") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_211` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_211: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
     for s in form.get("prior_surgeries") or []:
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
-        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
+        rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "XXXX") if x)
         add("FAMILY", fh.get("condition"), rel or None)
```

### `x__sync_history__mutmut_214` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_214: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,4 +32,4 @@
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
-        add("FAMILY", fh.get("condition"), rel or None)
+        add("FAMILY", fh.get("condition"), None)
```

### `x__sync_history__mutmut_217` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_217: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,4 +32,4 @@
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
-        add("FAMILY", fh.get("condition"), rel or None)
+        add("FAMILY", fh.get("condition"), )
```

### `x__sync_history__mutmut_223` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_223: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,4 +32,4 @@
         add("SURGERY", s.get("type"), s.get("year") or None)
     for fh in form.get("parental_and_family_history") or []:
         rel = " ".join(x for x in (fh.get("relation"), f"at {fh['age_at_onset']}" if fh.get("age_at_onset") else "") if x)
-        add("FAMILY", fh.get("condition"), rel or None)
+        add("FAMILY", fh.get("condition"), rel and None)
```

### `x__sync_history__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     note = "Told the intake chat"
 
     def add(kind, name, detail=None):
-        name = (name or "").strip()[:200]
+        name = (name or "XXXX").strip()[:200]
         if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     note = "Told the intake chat"
 
     def add(kind, name, detail=None):
-        name = (name or "").strip()[:200]
+        name = (name or "").strip()[:201]
         if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 and name.lower() != "none" or (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 or name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) > 2 and name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 3 and name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 and name.upper() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 and name.lower() != "XXnoneXX" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 and name.lower() != "NONE" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
 
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
-        if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
+        if len(name) >= 2 and name.lower() != "none" and (kind, name.upper()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
             have.add((kind, name.lower()))
```

### `x__sync_history__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def _sync_history(db: Session, user: User, form: dict) -> None:
     """New allergies, conditions, medicines, operations and family history go to the health background page."""
     pid = user.patient.id
-    items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
+    items = db.scalars(select(HealthHistoryItem).where(None,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
```

### `x__sync_history__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     def add(kind, name, detail=None):
         name = (name or "").strip()[:200]
         if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
-            history.add_item(db, user, pid, kind, name, detail)
+            history.add_item(db, user, pid, kind, name, None)
             have.add((kind, name.lower()))
 
     for a in form.get("drug_allergies") or []:
```

### `x__sync_history__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
         name = (name or "").strip()[:200]
         if len(name) >= 2 and name.lower() != "none" and (kind, name.lower()) not in have:
             history.add_item(db, user, pid, kind, name, detail)
-            have.add((kind, name.lower()))
+            have.add((kind, name.upper()))
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
```

### `x__sync_history__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """New allergies, conditions, medicines, operations and family history go to the health background page."""
     pid = user.patient.id
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
-                                                       HealthHistoryItem.removed_at.is_(None))).all()
+                                                       None)).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
     note = "Told the intake chat"
```

### `x__sync_history__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             have.add((kind, name.lower()))
 
     for a in form.get("drug_allergies") or []:
-        add("ALLERGY", a, note)
+        add("ALLERGY", a, None)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
```

### `x__sync_history__mutmut_59` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_59: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             have.add((kind, name.lower()))
 
     for a in form.get("drug_allergies") or []:
-        add("ALLERGY", a, note)
+        add("ALLERGY", a, )
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
```

### `x__sync_history__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,8 +1,7 @@
 def _sync_history(db: Session, user: User, form: dict) -> None:
     """New allergies, conditions, medicines, operations and family history go to the health background page."""
     pid = user.patient.id
-    items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
-                                                       HealthHistoryItem.removed_at.is_(None))).all()
+    items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
     note = "Told the intake chat"
```

### `x__sync_history__mutmut_63` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_63: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") or not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get(None) and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_65` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_65: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("XXno_known_allergiesXX") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_66` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_66: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("NO_KNOWN_ALLERGIES") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_67` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_67: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(None) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_69` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_69: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k not in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """New allergies, conditions, medicines, operations and family history go to the health background page."""
     pid = user.patient.id
     items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
-                                                       HealthHistoryItem.removed_at.is_(None))).all()
+                                                       )).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
     note = "Told the intake chat"
```

### `x__sync_history__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("XXALLERGYXX", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_71` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_71: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("allergy", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get(None):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("XXdrug_allergiesXX"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
 
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
-    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
+    if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("DRUG_ALLERGIES"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
```

### `x__sync_history__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(None, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_77` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_77: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, None, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, None, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, pid, None, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_80` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_80: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, pid, history.NKA, None, None)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, pid, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_85` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_85: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, pid, history.NKA, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
     for a in form.get("drug_allergies") or []:
         add("ALLERGY", a, note)
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
-        history.add_item(db, user, pid, history.NKA, None, note)
+        history.add_item(db, user, pid, history.NKA, None, )
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
     known = " ".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
```

### `x__sync_history__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def _sync_history(db: Session, user: User, form: dict) -> None:
     """New allergies, conditions, medicines, operations and family history go to the health background page."""
     pid = user.patient.id
-    items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id == pid,
+    items = db.scalars(select(HealthHistoryItem).where(HealthHistoryItem.patient_id != pid,
                                                        HealthHistoryItem.removed_at.is_(None))).all()
     have = {(i.kind, i.name.strip().lower()) for i in items}
     rx = {r.medication.strip().lower() for r in db.scalars(select(Prescription).where(Prescription.patient_id == pid))}
```

### `x__sync_history__mutmut_98` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_98: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
-    known = " ".join(n for k, n in have if k == "CONDITION")
+    known = "XX XX".join(n for k, n in have if k == "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
```

### `x__sync_history__mutmut_99` (survived)

```diff
# app.modules.booking.intake_engine.x__sync_history__mutmut_99: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if form.get("no_known_allergies") and not any(k in ("ALLERGY", history.NKA) for k, _ in have) and not form.get("drug_allergies"):
         history.add_item(db, user, pid, history.NKA, None, note)
     labels = {o["value"]: o["label"] for o in BY_ID["chronic_conditions"]["options"]}
-    known = " ".join(n for k, n in have if k == "CONDITION")
+    known = " ".join(n for k, n in have if k != "CONDITION")
     for c in form.get("chronic_conditions") or []:
         pat = dict(_CONDITION_WORDS).get(c)
         if c in ("none", "others") or (pat and re.search(pat, known, re.I)):
```

### `x__vital__mutmut_115` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_115: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     if "value" not in out:
         return None
     if isinstance(raw.get("source_device"), str) and raw["source_device"].strip():
-        out["source_device"] = " ".join(raw["source_device"].split())[:80]
+        out["source_device"] = " ".join(raw["source_device"].split())[:81]
     if out.get("source_device"):
         score, tier = score_device(fid, out["source_device"])
         out.update(reliability_score=score, reliability_tier=tier)
```

### `x__vital__mutmut_120` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_120: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -28,7 +28,7 @@
     if isinstance(raw.get("source_device"), str) and raw["source_device"].strip():
         out["source_device"] = " ".join(raw["source_device"].split())[:80]
     if out.get("source_device"):
-        score, tier = score_device(fid, out["source_device"])
+        score, tier = score_device(None, out["source_device"])
         out.update(reliability_score=score, reliability_tier=tier)
     else:
         out.update(source_device=None, reliability_score=None, reliability_tier="device_not_asked_yet")
```

### `x__vital__mutmut_131` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_131: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
         score, tier = score_device(fid, out["source_device"])
         out.update(reliability_score=score, reliability_tier=tier)
     else:
-        out.update(source_device=None, reliability_score=None, reliability_tier="device_not_asked_yet")
+        out.update(reliability_score=None, reliability_tier="device_not_asked_yet")
     return out
```

### `x__vital__mutmut_132` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_132: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -31,5 +31,5 @@
         score, tier = score_device(fid, out["source_device"])
         out.update(reliability_score=score, reliability_tier=tier)
     else:
-        out.update(source_device=None, reliability_score=None, reliability_tier="device_not_asked_yet")
+        out.update(source_device=None, reliability_tier="device_not_asked_yet")
     return out
```

### `x__vital__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     spec = VITALS[fid]
     out = dict(old or {})
     raw = v if isinstance(v, dict) else {"value": v}
-    if raw.get("value") not in (None, ""):
+    if raw.get("value") not in (None, "XXXX"):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
             val = re.sub(r"\s", "", str(val))
```

### `x__vital__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     out = dict(old or {})
     raw = v if isinstance(v, dict) else {"value": v}
     if raw.get("value") not in (None, ""):
-        val, unit = raw["value"], raw.get("unit")
+        val, unit = raw["value"], raw.get(None)
         if "pattern" in spec:
             val = re.sub(r"\s", "", str(val))
             if not re.match(spec["pattern"], val):
```

### `x__vital__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     out = dict(old or {})
     raw = v if isinstance(v, dict) else {"value": v}
     if raw.get("value") not in (None, ""):
-        val, unit = raw["value"], raw.get("unit")
+        val, unit = raw["value"], raw.get("XXunitXX")
         if "pattern" in spec:
             val = re.sub(r"\s", "", str(val))
             if not re.match(spec["pattern"], val):
```

### `x__vital__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     out = dict(old or {})
     raw = v if isinstance(v, dict) else {"value": v}
     if raw.get("value") not in (None, ""):
-        val, unit = raw["value"], raw.get("unit")
+        val, unit = raw["value"], raw.get("UNIT")
         if "pattern" in spec:
             val = re.sub(r"\s", "", str(val))
             if not re.match(spec["pattern"], val):
```

### `x__vital__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if raw.get("value") not in (None, ""):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
-            val = re.sub(r"\s", "", str(val))
+            val = re.sub(r"XX\sXX", "", str(val))
             if not re.match(spec["pattern"], val):
                 return None
             unit = spec["units"][0]
```

### `x__vital__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     if raw.get("value") not in (None, ""):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
-            val = re.sub(r"\s", "", str(val))
+            val = re.sub(r"\s", "XXXX", str(val))
             if not re.match(spec["pattern"], val):
                 return None
             unit = spec["units"][0]
```

### `x__vital__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
             val = re.sub(r"\s", "", str(val))
             if not re.match(spec["pattern"], val):
                 return None
-            unit = spec["units"][0]
+            unit = None
         else:
             try:
                 val = float(re.sub(r"[^\d.]", "", str(val)) or "x")
```

### `x__vital__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
             unit = spec["units"][0]
         else:
             try:
-                val = float(re.sub(r"[^\d.]", "", str(val)) or "x")
+                val = float(re.sub(r"XX[^\d.]XX", "", str(val)) or "x")
             except ValueError:
                 return None
             if unit not in spec["units"]:
```

### `x__vital__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
             unit = spec["units"][0]
         else:
             try:
-                val = float(re.sub(r"[^\d.]", "", str(val)) or "x")
+                val = float(re.sub(r"[^\d.]", "XXXX", str(val)) or "x")
             except ValueError:
                 return None
             if unit not in spec["units"]:
```

### `x__vital__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
             unit = spec["units"][0]
         else:
             try:
-                val = float(re.sub(r"[^\d.]", "", str(val)) or "x")
+                val = float(re.sub(r"[^\d.]", "", str(val)) or "XXxXX")
             except ValueError:
                 return None
             if unit not in spec["units"]:
```

### `x__vital__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
             unit = spec["units"][0]
         else:
             try:
-                val = float(re.sub(r"[^\d.]", "", str(val)) or "x")
+                val = float(re.sub(r"[^\d.]", "", str(val)) or "X")
             except ValueError:
                 return None
             if unit not in spec["units"]:
```

### `x__vital__mutmut_63` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_63: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°C") if (fid in ("highest_temp", "home_temp")) and False else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_65` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_65: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if (val > 45) and False else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_66` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_66: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if (val > 45) or True else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_67` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_67: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("XX°FXX" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°f" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_69` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_69: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val >= 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     Accepts a number, "130/85", or {"value", "unit", "source_device"}; merges with what was already known."""
     spec = VITALS[fid]
     out = dict(old or {})
-    raw = v if isinstance(v, dict) else {"value": v}
+    raw = v if (isinstance(v, dict)) or True else {"value": v}
     if raw.get("value") not in (None, ""):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
```

### `x__vital__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 46 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_71` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_71: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "XX°CXX") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°c") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°C") if fid in ("XXhighest_tempXX", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°C") if fid in ("HIGHEST_TEMP", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "XXhome_tempXX") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_77` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_77: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
             except ValueError:
                 return None
             if unit not in spec["units"]:
-                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
+                unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "HOME_TEMP") else spec["units"][0]
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
```

### `x__vital__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     Accepts a number, "130/85", or {"value", "unit", "source_device"}; merges with what was already known."""
     spec = VITALS[fid]
     out = dict(old or {})
-    raw = v if isinstance(v, dict) else {"value": v}
+    raw = v if isinstance(v, dict) else {"XXvalueXX": v}
     if raw.get("value") not in (None, ""):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
```

### `x__vital__mutmut_85` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_85: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
             if unit not in spec["units"]:
                 unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
-            if not lo <= val <= hi:
+            if not lo < val <= hi:
                 return None
             val = int(val) if val == int(val) else round(val, 1)
         out.update(value=val, unit=unit)
```

### `x__vital__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
             if unit not in spec["units"]:
                 unit = ("°F" if val > 45 else "°C") if fid in ("highest_temp", "home_temp") else spec["units"][0]
             lo, hi = spec["range"][unit]
-            if not lo <= val <= hi:
+            if not lo <= val < hi:
                 return None
             val = int(val) if val == int(val) else round(val, 1)
         out.update(value=val, unit=unit)
```

### `x__vital__mutmut_88` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_88: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if (val == int(val)) and False else round(val, 1)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_89` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_89: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if (val == int(val)) or True else round(val, 1)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     Accepts a number, "130/85", or {"value", "unit", "source_device"}; merges with what was already known."""
     spec = VITALS[fid]
     out = dict(old or {})
-    raw = v if isinstance(v, dict) else {"value": v}
+    raw = v if isinstance(v, dict) else {"VALUE": v}
     if raw.get("value") not in (None, ""):
         val, unit = raw["value"], raw.get("unit")
         if "pattern" in spec:
```

### `x__vital__mutmut_91` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_91: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val != int(val) else round(val, 1)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_93` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_93: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val == int(val) else round(None, 1)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_94` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_94: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val == int(val) else round(val, None)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_95` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_95: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val == int(val) else round(1)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_96` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_96: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val == int(val) else round(val, )
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x__vital__mutmut_97` (survived)

```diff
# app.modules.booking.intake_engine.x__vital__mutmut_97: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             lo, hi = spec["range"][unit]
             if not lo <= val <= hi:
                 return None
-            val = int(val) if val == int(val) else round(val, 1)
+            val = int(val) if val == int(val) else round(val, 2)
         out.update(value=val, unit=unit)
     if "value" not in out:
         return None
```

### `x_chips_for__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "THERMOMETER", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "XXSmartwatchXX", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "SMARTWATCH", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "XXFitness bandXX", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "FITNESS BAND", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "XXDon't rememberXX"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "DON'T REMEMBER"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["XXBP machine with arm cuffXX", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     if target.startswith(DEVICE):
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
-    if f["kind"] == "bool":
+    if f["kind"] != "bool":
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
```

### `x_chips_for__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     if target.startswith(DEVICE):
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
-    if f["kind"] == "bool":
+    if f["kind"] == "XXboolXX":
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
```

### `x_chips_for__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     if target.startswith(DEVICE):
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
-    if f["kind"] == "bool":
+    if f["kind"] == "BOOL":
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
```

### `x_chips_for__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["XXYesXX", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["YES", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "XXNoXX", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["bp machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "no", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "NO", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "No", "XXNot sureXX"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "No", "not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
         return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
-        return ["Yes", "No", "Not sure"]
+        return ["Yes", "No", "NOT SURE"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
```

### `x_chips_for__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("XXenumXX", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP MACHINE WITH ARM CUFF", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("ENUM", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("enum", "XXmultiXX") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("enum", "MULTI") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("enum", "multi") and len(f["options"]) < 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
-    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
+    if f["kind"] in ("enum", "multi") and len(f["options"]) <= 9:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
```

### `x_chips_for__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,6 +6,6 @@
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
-    if target == "pain_severity_0_10":
+    if target != "pain_severity_0_10":
         return [str(n) for n in range(0, 11)]
     return []
```

### `x_chips_for__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "XXPulse oximeterXX", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,6 +6,6 @@
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
-    if target == "pain_severity_0_10":
+    if target == "XXpain_severity_0_10XX":
         return [str(n) for n in range(0, 11)]
     return []
```

### `x_chips_for__mutmut_51` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_51: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,6 +6,6 @@
         return ["Yes", "No", "Not sure"]
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
-    if target == "pain_severity_0_10":
+    if target == "PAIN_SEVERITY_0_10":
         return [str(n) for n in range(0, 11)]
     return []
```

### `x_chips_for__mutmut_52` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_52: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(None) for n in range(0, 11)]
     return []
```

### `x_chips_for__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(None, 11)]
     return []
```

### `x_chips_for__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(0, None)]
     return []
```

### `x_chips_for__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(11)]
     return []
```

### `x_chips_for__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(0, )]
     return []
```

### `x_chips_for__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(1, 11)]
     return []
```

### `x_chips_for__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,5 +7,5 @@
     if f["kind"] in ("enum", "multi") and len(f["options"]) <= 8:
         return [o["label"] for o in f["options"]]
     if target == "pain_severity_0_10":
-        return [str(n) for n in range(0, 11)]
+        return [str(n) for n in range(0, 12)]
     return []
```

### `x_chips_for__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "PULSE OXIMETER", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "XXThermometerXX", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_chips_for__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x_chips_for__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def chips_for(target: str) -> list[str]:
     if target.startswith(DEVICE):
-        return ["BP machine with arm cuff", "Pulse oximeter", "Thermometer", "Smartwatch", "Fitness band", "Don't remember"]
+        return ["BP machine with arm cuff", "Pulse oximeter", "thermometer", "Smartwatch", "Fitness band", "Don't remember"]
     f = BY_ID[target]
     if f["kind"] == "bool":
         return ["Yes", "No", "Not sure"]
```

### `x_context_payload__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "forbidden_role", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "FORBIDDEN_ROLE", "XXOnly patients can use the intake chat.XX")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "FORBIDDEN_ROLE", "only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "FORBIDDEN_ROLE", "ONLY PATIENTS CAN USE THE INTAKE CHAT.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(None, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,4 +2,4 @@
     if user.patient is None:
         raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
-    return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
+    return {"form": form, "context": ctx, "XXbooking_answersXX": booking_answers(form)}
```

### `x_context_payload__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,4 +2,4 @@
     if user.patient is None:
         raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
-    return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
+    return {"form": form, "context": ctx, "BOOKING_ANSWERS": booking_answers(form)}
```

### `x_context_payload__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, None, "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "FORBIDDEN_ROLE", None)
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError("FORBIDDEN_ROLE", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "FORBIDDEN_ROLE", )
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(404, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_context_payload__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x_context_payload__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def context_payload(db: Session, user: User) -> dict:
     if user.patient is None:
-        raise AppError(403, "FORBIDDEN_ROLE", "Only patients can use the intake chat.")
+        raise AppError(403, "XXFORBIDDEN_ROLEXX", "Only patients can use the intake chat.")
     form, ctx = hydrate(db, user.patient)
     return {"form": form, "context": ctx, "booking_answers": booking_answers(form)}
```

### `x_evidenced__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     quoted about someone else or the past is not taken."""
     if not isinstance(updates, dict):
         return {}
-    said = _norm(" ".join(m["text"] for m in messages if m["role"] == "patient")[-3000:])
+    said = _norm(" ".join(m["text"] for m in messages if m["role"] == "patient")[-3001:])
     out = {}
     for fid, u in updates.items():
         if not isinstance(u, dict) or fid not in BY_ID:
```

### `x_evidenced__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -7,7 +7,7 @@
     said = _norm(" ".join(m["text"] for m in messages if m["role"] == "patient")[-3000:])
     out = {}
     for fid, u in updates.items():
-        if not isinstance(u, dict) or fid not in BY_ID:
+        if not isinstance(u, dict) and fid not in BY_ID:
             continue
         q = u.get("quote") or ""
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
```

### `x_evidenced__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     out = {}
     for fid, u in updates.items():
         if not isinstance(u, dict) or fid not in BY_ID:
-            continue
+            break
         q = u.get("quote") or ""
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
             continue
```

### `x_evidenced__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     for fid, u in updates.items():
         if not isinstance(u, dict) or fid not in BY_ID:
             continue
-        q = u.get("quote") or ""
+        q = u.get("quote") or "XXXX"
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
             continue
         if fid in TIME_WINDOW and fid not in targets:
```

### `x_evidenced__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         if not isinstance(u, dict) or fid not in BY_ID:
             continue
         q = u.get("quote") or ""
-        if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
+        if len(_norm(q)) <= 2 or _norm(q) not in said or _HEDGE.search(q):
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
```

### `x_evidenced__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
         if not isinstance(u, dict) or fid not in BY_ID:
             continue
         q = u.get("quote") or ""
-        if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
+        if len(_norm(q)) < 3 or _norm(q) not in said or _HEDGE.search(q):
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
```

### `x_evidenced__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
             continue
         q = u.get("quote") or ""
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
-            continue
+            break
         if fid in TIME_WINDOW and fid not in targets:
             continue
         if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
```

### `x_evidenced__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
         q = u.get("quote") or ""
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
             continue
-        if fid in TIME_WINDOW and fid not in targets:
+        if fid in TIME_WINDOW and fid in targets:
             continue
         if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
```

### `x_evidenced__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
         if len(_norm(q)) < 2 or _norm(q) not in said or _HEDGE.search(q):
             continue
         if fid in TIME_WINDOW and fid not in targets:
-            continue
+            break
         if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
```

### `x_evidenced__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is True or (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") or u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get(None) and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("XXred_flagXX") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("RED_FLAG") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get(None) is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("XXvalueXX") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("VALUE") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is not True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is False and (_OTHER_PERSON.search(q) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) and _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(None) or _PAST.search(q)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     quoted about someone else or the past is not taken."""
     if not isinstance(updates, dict):
         return {}
-    said = _norm(" ".join(m["text"] for m in messages if m["role"] == "patient")[-3000:])
+    said = _norm("XX XX".join(m["text"] for m in messages if m["role"] == "patient")[-3000:])
     out = {}
     for fid, u in updates.items():
         if not isinstance(u, dict) or fid not in BY_ID:
```

### `x_evidenced__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -14,7 +14,7 @@
             continue
         if fid in TIME_WINDOW and fid not in targets:
             continue
-        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
+        if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(None)):
             continue
         out[fid] = u.get("value")
     return out
```

### `x_evidenced__mutmut_51` (survived)

```diff
# app.modules.booking.intake_engine.x_evidenced__mutmut_51: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,6 +15,6 @@
         if fid in TIME_WINDOW and fid not in targets:
             continue
         if BY_ID[fid].get("red_flag") and u.get("value") is True and (_OTHER_PERSON.search(q) or _PAST.search(q)):
-            continue
+            break
         out[fid] = u.get("value")
     return out
```

### `x_family_rows__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x_family_rows__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """'my mother has thyroid and my father has high BP' -> [{relation: mother, condition: Thyroid problem}, ...]."""
     rows = []
     for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, flags=re.I):
-        rel = re.search(_RELATIVE, part, re.I)
+        rel = re.search(_RELATIVE, part, )
         if not rel or _negated(part[:rel.start()]):
             continue
         for name, pat in _FAMILY_CONDITIONS:
```

### `x_family_rows__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x_family_rows__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, flags=re.I):
         rel = re.search(_RELATIVE, part, re.I)
         if not rel or _negated(part[:rel.start()]):
-            continue
+            break
         for name, pat in _FAMILY_CONDITIONS:
             hit = re.search(pat, part, re.I)
             if hit and not _negated(part[:hit.start()]):
```

### `x_family_rows__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_family_rows__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def family_rows(text: str) -> list[dict]:
     """'my mother has thyroid and my father has high BP' -> [{relation: mother, condition: Thyroid problem}, ...]."""
     rows = []
-    for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, flags=re.I):
+    for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, ):
         rel = re.search(_RELATIVE, part, re.I)
         if not rel or _negated(part[:rel.start()]):
             continue
```

### `x_family_rows__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x_family_rows__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def family_rows(text: str) -> list[dict]:
     """'my mother has thyroid and my father has high BP' -> [{relation: mother, condition: Thyroid problem}, ...]."""
     rows = []
-    for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, flags=re.I):
+    for part in re.split(r"XX[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)XX", text, flags=re.I):
         rel = re.search(_RELATIVE, part, re.I)
         if not rel or _negated(part[:rel.start()]):
             continue
```

### `x_family_rows__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x_family_rows__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def family_rows(text: str) -> list[dict]:
     """'my mother has thyroid and my father has high BP' -> [{relation: mother, condition: Thyroid problem}, ...]."""
     rows = []
-    for part in re.split(r"[.;]|,?\s*\band\s+(?=(?:my|his|her|our|both)\b)|,\s*(?=my\b)", text, flags=re.I):
+    for part in re.split(r"[.;]|,?\s*\bAND\s+(?=(?:MY|HIS|HER|OUR|BOTH)\b)|,\s*(?=MY\b)", text, flags=re.I):
         rel = re.search(_RELATIVE, part, re.I)
         if not rel or _negated(part[:rel.start()]):
             continue
```

### `x_fixed_question__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(None) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if (f.get("symptom")) and False
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if (f.get("symptom")) or True
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].upper() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][1].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def fixed_question(target: str, ctx: dict) -> str:
     if target.startswith(DEVICE):
-        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
+        return DEVICE_QUESTION.format(what=None)
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
```

### `x_fixed_question__mutmut_22` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_22: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][2:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get(None)
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("XXsymptomXX")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_25` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_25: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,6 +2,6 @@
     if target.startswith(DEVICE):
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
-    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
+    text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("SYMPTOM")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,5 +3,5 @@
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
-                                     else f"Could you tell me about this: {f['label'].lower()}?")
+                                     else f"Could you tell me about this: {f['label'].upper()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,5 +3,5 @@
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
-                                     else f"Could you tell me about this: {f['label'].lower()}?")
+                                     else f"Could you tell me about this: {f['XXlabelXX'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_28` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_28: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,5 +3,5 @@
         return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
-                                     else f"Could you tell me about this: {f['label'].lower()}?")
+                                     else f"Could you tell me about this: {f['LABEL'].lower()}?")
     return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=None, medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=None)
```

### `x_fixed_question__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions="XX, XX".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") and []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get(None) or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("XXconditionsXX") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("CONDITIONS") or []), medicines=", ".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def fixed_question(target: str, ctx: dict) -> str:
     if target.startswith(DEVICE):
-        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
+        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].upper() + " reading")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
```

### `x_fixed_question__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines="XX, XX".join(ctx.get("medicines") or []))
```

### `x_fixed_question__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") and []))
```

### `x_fixed_question__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get(None) or []))
```

### `x_fixed_question__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("XXmedicinesXX") or []))
```

### `x_fixed_question__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,4 +4,4 @@
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
-    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("medicines") or []))
+    return text.format(conditions=", ".join(ctx.get("conditions") or []), medicines=", ".join(ctx.get("MEDICINES") or []))
```

### `x_fixed_question__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def fixed_question(target: str, ctx: dict) -> str:
     if target.startswith(DEVICE):
-        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
+        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + "XX readingXX")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
```

### `x_fixed_question__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x_fixed_question__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def fixed_question(target: str, ctx: dict) -> str:
     if target.startswith(DEVICE):
-        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " reading")
+        return DEVICE_QUESTION.format(what=VITALS[target[len(DEVICE):]]["label"].lower() + " READING")
     f = BY_ID[target]
     text = QUESTIONS.get(target) or (f"Have you also noticed any {f['label'][0].lower() + f['label'][1:]}?" if f.get("symptom")
                                      else f"Could you tell me about this: {f['label'].lower()}?")
```

### `x_guard__mutmut_1` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_1: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,4 +1,4 @@
-def guard(text, *, target: str | None = None, max_len=300) -> str | None:
+def guard(text, *, target: str | None = None, max_len=301) -> str | None:
     """AI text that is safe to show: one question at most, no cause or likelihood language, no advice, no checklist,
     and no condition names unless the question is about family or already-known conditions."""
     if not isinstance(text, str):
```

### `x_guard__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 3 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 < len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_15` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_15: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) < max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_20` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_20: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "XXhttpXX" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_21` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_21: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "HTTP" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "XX{XX" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"XX(^|\s)[-•*]\s|\d\)XX", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     and no condition names unless the question is about family or already-known conditions."""
     if not isinstance(text, str):
         return None
-    t = " ".join(text.split()).strip().strip('"')
+    t = " ".join(text.split()).strip().strip(None)
     if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
```

### `x_guard__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     and no condition names unless the question is about family or already-known conditions."""
     if not isinstance(text, str):
         return None
-    t = " ".join(text.split()).strip().strip('"')
+    t = " ".join(text.split()).strip().strip('XX"XX')
     if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
```

### `x_guard__mutmut_8` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_8: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t and re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_guard__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x_guard__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     if not isinstance(text, str):
         return None
     t = " ".join(text.split()).strip().strip('"')
-    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t or "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
+    if not 2 <= len(t) <= max_len or t.count("?") > 1 or "http" in t and "{" in t or re.search(r"(^|\s)[-•*]\s|\d\)", t):
         return None
     if _HYPOTHESIS.search(t) or (target not in HISTORY_TARGETS and _DISEASE.search(t)):
         return None
```

### `x_latest_record__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
     return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
-                     .order_by(IntakeRecord.created_at.desc()).limit(1))
+                     .order_by(IntakeRecord.created_at.desc()).limit(None))
```

### `x_latest_record__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
     return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
-                     .order_by(IntakeRecord.created_at.desc()).limit(1))
+                     .order_by(None).limit(1))
```

### `x_latest_record__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
-    return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
+    return db.scalar(select(IntakeRecord).where(None)
                      .order_by(IntakeRecord.created_at.desc()).limit(1))
```

### `x_latest_record__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
-    return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
+    return db.scalar(select(None).where(IntakeRecord.patient_id == patient_id)
                      .order_by(IntakeRecord.created_at.desc()).limit(1))
```

### `x_latest_record__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
-    return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
+    return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id != patient_id)
                      .order_by(IntakeRecord.created_at.desc()).limit(1))
```

### `x_latest_record__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_latest_record__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,3 +1,3 @@
 def latest_record(db: Session, patient_id: str) -> IntakeRecord | None:
     return db.scalar(select(IntakeRecord).where(IntakeRecord.patient_id == patient_id)
-                     .order_by(IntakeRecord.created_at.desc()).limit(1))
+                     .order_by(IntakeRecord.created_at.desc()).limit(2))
```

### `x_missing_fields__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     clusters = active_clusters(form)
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
-        order += CLUSTER_RED_FLAGS.get(c, [])
+        order += CLUSTER_RED_FLAGS.get(c, )
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
```

### `x_missing_fields__mutmut_16` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_16: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
         order += CLUSTER_RED_FLAGS.get(c, [])
-    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
+    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get(None)
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
```

### `x_missing_fields__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
         order += CLUSTER_RED_FLAGS.get(c, [])
-    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
+    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("XXsource_deviceXX")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
```

### `x_missing_fields__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
         order += CLUSTER_RED_FLAGS.get(c, [])
-    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
+    devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("SOURCE_DEVICE")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
```

### `x_missing_fields__mutmut_21` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_21: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     for c in clusters:
         order += CLUSTER_RED_FLAGS.get(c, [])
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
-               and not _asked(asked, f"{DEVICE}{fid}")]
+               and not _asked(asked, None)]
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
```

### `x_missing_fields__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "female" or (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get(None) == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("XXgenderXX") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("GENDER") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") != "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "XXfemaleXX" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "FEMALE" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "female" and (form.get("age") is None and 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "female" and (form.get(None) is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "female" and (form.get("age") is None or 13 <= form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
-    if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
+    if form.get("gender") == "female" and (form.get("age") is None or 12 < form["age"] <= 55):
         order.append("pregnancy_possible")
     if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
```

### `x_missing_fields__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
-    if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
+    if any(form.get(t) for t in ("muscle_aches", "XXjoint_painXX", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
     for c in clusters:
         order += CLUSTERS[c]
```

### `x_missing_fields__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
-    if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
+    if any(form.get(t) for t in ("muscle_aches", "JOINT_PAIN", "headache", "abdominal_pain", "chest_discomfort")):
         order.append("pain_severity_0_10")
     for c in clusters:
         order += CLUSTERS[c]
```

### `x_missing_fields__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     clusters = active_clusters(form)
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
-        order += CLUSTER_RED_FLAGS.get(c, [])
+        order = CLUSTER_RED_FLAGS.get(c, [])
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
```

### `x_missing_fields__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     order += ["onset_date", "trend"]
     if form.get("gender") == "female" and (form.get("age") is None or 12 <= form["age"] <= 55):
         order.append("pregnancy_possible")
-    if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "chest_discomfort")):
+    if any(form.get(t) for t in ("muscle_aches", "joint_pain", "headache", "abdominal_pain", "XXchest_discomfortXX")):
         order.append("pain_severity_0_10")
     for c in clusters:
         order += CLUSTERS[c]
```

### `x_missing_fields__mutmut_9` (survived)

```diff
# app.modules.booking.intake_engine.x_missing_fields__mutmut_9: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     clusters = active_clusters(form)
     order: list[str] = ["main_symptoms_narrative"]
     for c in clusters:
-        order += CLUSTER_RED_FLAGS.get(c, [])
+        order += CLUSTER_RED_FLAGS.get(c, None)
     devices = [f"{DEVICE}{fid}" for fid in VITALS if isinstance(form.get(fid), dict) and not form[fid].get("source_device")
                and not _asked(asked, f"{DEVICE}{fid}")]
     order += ["onset_date", "trend"]
```

### `x_probe_pool__mutmut_1` (survived)

```diff
# app.modules.booking.intake_engine.x_probe_pool__mutmut_1: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def probe_pool(form: dict, asked: dict, probes_used: int) -> list[str]:
     """Unmentioned symptoms the AI may ask about to tell possible causes apart (a limited number per conversation)."""
-    if probes_used >= MAX_PROBES or not form.get("main_symptoms_narrative"):
+    if probes_used >= MAX_PROBES and not form.get("main_symptoms_narrative"):
         return []
     return [t for t in SYMPTOM_TOGGLES if t not in form and not _asked(asked, t)]
```

### `x_probe_pool__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x_probe_pool__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,4 +2,4 @@
     """Unmentioned symptoms the AI may ask about to tell possible causes apart (a limited number per conversation)."""
     if probes_used >= MAX_PROBES or not form.get("main_symptoms_narrative"):
         return []
-    return [t for t in SYMPTOM_TOGGLES if t not in form and not _asked(asked, t)]
+    return [t for t in SYMPTOM_TOGGLES if t not in form and not _asked(asked, None)]
```

### `x_probe_pool__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_probe_pool__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,5 +1,5 @@
 def probe_pool(form: dict, asked: dict, probes_used: int) -> list[str]:
     """Unmentioned symptoms the AI may ask about to tell possible causes apart (a limited number per conversation)."""
-    if probes_used >= MAX_PROBES or not form.get("main_symptoms_narrative"):
+    if probes_used > MAX_PROBES or not form.get("main_symptoms_narrative"):
         return []
     return [t for t in SYMPTOM_TOGGLES if t not in form and not _asked(asked, t)]
```

### `x_probe_pool__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_probe_pool__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,4 +2,4 @@
     """Unmentioned symptoms the AI may ask about to tell possible causes apart (a limited number per conversation)."""
     if probes_used >= MAX_PROBES or not form.get("main_symptoms_narrative"):
         return []
-    return [t for t in SYMPTOM_TOGGLES if t not in form and not _asked(asked, t)]
+    return [t for t in SYMPTOM_TOGGLES if t not in form or not _asked(asked, t)]
```

### `x_rule_patch__mutmut_104` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_104: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
-        text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
+        text = text[:trip.start()] + "XX XX" + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
     days = None
     if m:
```

### `x_rule_patch__mutmut_107` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_107: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
-        text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
+        text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if (ago) or True else trip.end() - trip.start()):]
     m = _DUR.search(text)
     days = None
     if m:
```

### `x_rule_patch__mutmut_108` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_108: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -21,7 +21,7 @@
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
-        text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
+        text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() + trip.start()):]
     m = _DUR.search(text)
     days = None
     if m:
```

### `x_rule_patch__mutmut_114` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_114: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
     m = _DUR.search(text)
     days = None
     if m:
-        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
+        n = int(m.group(1)) if (m.group(1).isdigit()) or True else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
```

### `x_rule_patch__mutmut_120` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_120: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
     m = _DUR.search(text)
     days = None
     if m:
-        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
+        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).upper()]
         unit = m.group(2).lower()
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
```

### `x_rule_patch__mutmut_121` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_121: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
     m = _DUR.search(text)
     days = None
     if m:
-        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
+        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(None).lower()]
         unit = m.group(2).lower()
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
```

### `x_rule_patch__mutmut_122` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_122: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -25,7 +25,7 @@
     m = _DUR.search(text)
     days = None
     if m:
-        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
+        n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(2).lower()]
         unit = m.group(2).lower()
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
```

### `x_rule_patch__mutmut_123` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_123: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     days = None
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
-        unit = m.group(2).lower()
+        unit = None
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
```

### `x_rule_patch__mutmut_124` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_124: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -26,7 +26,7 @@
     days = None
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
-        unit = m.group(2).lower()
+        unit = m.group(2).upper()
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
```

### `x_rule_patch__mutmut_128` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_128: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n / (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_129` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_129: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if (unit in ("week", "hafta")) and False else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_131` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_131: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (8 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_134` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_134: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("WEEK", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_135` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_135: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("week", "XXhaftaXX") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_137` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_137: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("week", "hafta") else 30 if (unit in ("month", "mahin")) and False else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_141` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_141: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("XXmonthXX", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_143` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_143: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "XXmahinXX") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_144` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_144: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -27,7 +27,7 @@
     if m:
         n = int(m.group(1)) if m.group(1).isdigit() else _NUM[m.group(1).lower()]
         unit = m.group(2).lower()
-        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
+        days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "MAHIN") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
```

### `x_rule_patch__mutmut_161` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_161: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
-    elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
+    elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, ):
         days = 0
     if days is not None and days <= 3650:
         patch["onset_date"] = (date.today() - timedelta(days=days)).isoformat()
```

### `x_rule_patch__mutmut_162` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_162: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -30,7 +30,7 @@
         days = n * (7 if unit in ("week", "hafta") else 30 if unit in ("month", "mahin") else 1)
     elif re.search(r"\b(since |from )?(yesterday|last night|kal se)\b", text, re.I):
         days = 1
-    elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
+    elif re.search(r"XX\b(today|this morning|since morning|aaj)\bXX", text, re.I):
         days = 0
     if days is not None and days <= 3650:
         patch["onset_date"] = (date.today() - timedelta(days=days)).isoformat()
```

### `x_rule_patch__mutmut_168` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_168: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -32,7 +32,7 @@
         days = 1
     elif re.search(r"\b(today|this morning|since morning|aaj)\b", text, re.I):
         days = 0
-    if days is not None and days <= 3650:
+    if days is not None and days < 3650:
         patch["onset_date"] = (date.today() - timedelta(days=days)).isoformat()
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
```

### `x_rule_patch__mutmut_208` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_208: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 94 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_209` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_209: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 < val <= 110 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_210` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_210: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val < 110 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_211` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_211: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 111 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_212` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_212: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if (34 <= val <= 43.5) and False else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_213` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_213: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if (34 <= val <= 43.5) or True else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_214` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_214: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "XX°CXX" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_215` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_215: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°c" if 34 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_216` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_216: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 35 <= val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_217` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_217: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 < val <= 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_218` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_218: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val < 43.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_219` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_219: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 44.5 else "")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_220` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_220: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
     if re.search(r"fever|temp|bukhar", text, re.I):
         for t in _TEMP.finditer(text):
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
-            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
+            unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "XXXX")
             if unit:
                 patch["highest_temp"] = {"value": val, "unit": unit}
                 break
```

### `x_rule_patch__mutmut_226` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_226: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -39,7 +39,7 @@
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
             unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
-                patch["highest_temp"] = {"value": val, "unit": unit}
+                patch["highest_temp"] = {"value": val, "XXunitXX": unit}
                 break
     for fid, pat in _VITAL_WORDS.items():
         if (vm := pat.search(full)):
```

### `x_rule_patch__mutmut_227` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_227: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -39,7 +39,7 @@
             val, unit = float(t.group(1)), (t.group(2) or "").upper()
             unit = {"F": "°F", "C": "°C"}.get(unit) or ("°F" if 93 <= val <= 110 else "°C" if 34 <= val <= 43.5 else "")
             if unit:
-                patch["highest_temp"] = {"value": val, "unit": unit}
+                patch["highest_temp"] = {"value": val, "UNIT": unit}
                 break
     for fid, pat in _VITAL_WORDS.items():
         if (vm := pat.search(full)):
```

### `x_rule_patch__mutmut_236` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_236: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -45,7 +45,7 @@
         if (vm := pat.search(full)):
             patch[fid] = {"value": vm.group(1)}
     if (fam := family_rows(full)):
-        patch["parental_and_family_history"] = fam
+        patch["parental_and_family_history"] = None
     if (device := _DEVICE_WORDS.search(full)):
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
```

### `x_rule_patch__mutmut_237` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_237: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -45,7 +45,7 @@
         if (vm := pat.search(full)):
             patch[fid] = {"value": vm.group(1)}
     if (fam := family_rows(full)):
-        patch["parental_and_family_history"] = fam
+        patch["XXparental_and_family_historyXX"] = fam
     if (device := _DEVICE_WORDS.search(full)):
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
```

### `x_rule_patch__mutmut_238` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_238: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -45,7 +45,7 @@
         if (vm := pat.search(full)):
             patch[fid] = {"value": vm.group(1)}
     if (fam := family_rows(full)):
-        patch["parental_and_family_history"] = fam
+        patch["PARENTAL_AND_FAMILY_HISTORY"] = fam
     if (device := _DEVICE_WORDS.search(full)):
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
```

### `x_rule_patch__mutmut_245` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_245: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) or not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_251` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_251: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, ) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_252` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_252: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"XXgetting worse|worse(ning)?\b|getting stronger|more and moreXX", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_253` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_253: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"GETTING WORSE|WORSE(NING)?\b|GETTING STRONGER|MORE AND MORE", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_254` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_254: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_260` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_260: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, ):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_261` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_261: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"XXworse (at|in|when|after)XX", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_262` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_262: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -50,7 +50,7 @@
         for fid in VITALS:
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
-    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
+    if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"WORSE (AT|IN|WHEN|AFTER)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
```

### `x_rule_patch__mutmut_263` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_263: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -51,7 +51,7 @@
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
-        patch["trend"] = "worse"
+        patch["trend"] = None
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
     now, check = [], []
```

### `x_rule_patch__mutmut_266` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_266: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -51,7 +51,7 @@
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
-        patch["trend"] = "worse"
+        patch["trend"] = "XXworseXX"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
     now, check = [], []
```

### `x_rule_patch__mutmut_267` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_267: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -51,7 +51,7 @@
             if isinstance(patch.get(fid), dict):
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
-        patch["trend"] = "worse"
+        patch["trend"] = "WORSE"
     elif re.search(r"getting better|improving|less than before", text, re.I):
         patch["trend"] = "getting_better"
     now, check = [], []
```

### `x_rule_patch__mutmut_273` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_273: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
-    elif re.search(r"getting better|improving|less than before", text, re.I):
+    elif re.search(r"getting better|improving|less than before", text, ):
         patch["trend"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
```

### `x_rule_patch__mutmut_274` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_274: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
-    elif re.search(r"getting better|improving|less than before", text, re.I):
+    elif re.search(r"XXgetting better|improving|less than beforeXX", text, re.I):
         patch["trend"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
```

### `x_rule_patch__mutmut_275` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_275: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
                 patch[fid]["source_device"] = device.group(1).strip()
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
-    elif re.search(r"getting better|improving|less than before", text, re.I):
+    elif re.search(r"GETTING BETTER|IMPROVING|LESS THAN BEFORE", text, re.I):
         patch["trend"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
```

### `x_rule_patch__mutmut_276` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_276: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
-        patch["trend"] = "getting_better"
+        patch["trend"] = None
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
```

### `x_rule_patch__mutmut_277` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_277: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
-        patch["trend"] = "getting_better"
+        patch["XXtrendXX"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
```

### `x_rule_patch__mutmut_278` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_278: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
-        patch["trend"] = "getting_better"
+        patch["TREND"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
```

### `x_rule_patch__mutmut_279` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_279: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
-        patch["trend"] = "getting_better"
+        patch["trend"] = "XXgetting_betterXX"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
```

### `x_rule_patch__mutmut_280` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_280: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
     if re.search(r"getting worse|worse(ning)?\b|getting stronger|more and more", text, re.I) and not re.search(r"worse (at|in|when|after)", text, re.I):
         patch["trend"] = "worse"
     elif re.search(r"getting better|improving|less than before", text, re.I):
-        patch["trend"] = "getting_better"
+        patch["trend"] = "GETTING_BETTER"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
```

### `x_rule_patch__mutmut_287` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_287: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -56,7 +56,7 @@
         patch["trend"] = "getting_better"
     now, check = [], []
     for fid, pat in RED_FLAG_WORDS.items():
-        for hit in re.finditer(pat, full, re.I):
+        for hit in re.finditer(pat, full, ):
             if _negated(full[:hit.start()]):
                 continue
             (check if _about_others(full, hit.start()) else now).append(fid)
```

### `x_rule_patch__mutmut_289` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_289: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -58,7 +58,7 @@
     for fid, pat in RED_FLAG_WORDS.items():
         for hit in re.finditer(pat, full, re.I):
             if _negated(full[:hit.start()]):
-                continue
+                break
             (check if _about_others(full, hit.start()) else now).append(fid)
             break
     return patch, list(dict.fromkeys(now)), [c for c in dict.fromkeys(check) if c not in now]
```

### `x_rule_patch__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
     trip = re.search(r"\b(?:came back|returned|back|travel+ed|trip|went|visited|been)\b[\w ]{0,20}?\b(?:from|to|in)\s+"
                      r"([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)?)", text)
     if trip and not _negated(text[:trip.start()]):
-        ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
+        ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], )
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
```

### `x_rule_patch__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
     trip = re.search(r"\b(?:came back|returned|back|travel+ed|trip|went|visited|been)\b[\w ]{0,20}?\b(?:from|to|in)\s+"
                      r"([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)?)", text)
     if trip and not _negated(text[:trip.start()]):
-        ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
+        ago = re.search(r"(\d{1,3}|A|ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|TEN)\s*(DAY|WEEK|MONTH)S?\s*AGO", text[trip.start():], re.I)
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
```

### `x_rule_patch__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,7 +13,7 @@
                      r"([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)?)", text)
     if trip and not _negated(text[:trip.start()]):
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
-        days = None
+        days = ""
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
```

### `x_rule_patch__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if (ago.group(1).isdigit()) or True else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(None, 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), None)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), )
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_59` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_59: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).upper(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_60` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_60: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(None).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(2).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_62` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_62: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
         ago = re.search(r"(\d{1,3}|a|one|two|three|four|five|six|seven|ten)\s*(day|week|month)s?\s*ago", text[trip.start():], re.I)
         days = None
         if ago:
-            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
+            n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 2)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_63` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_63: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = None
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_64` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_64: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n / {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_67` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_67: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 2, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "XXweekXX": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_69` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_69: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "WEEK": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "week": 8, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_71` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_71: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "week": 7, "XXmonthXX": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "week": 7, "MONTH": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,7 +16,7 @@
         days = None
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
-            days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
+            days = n * {"day": 1, "week": 7, "month": 31}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
```

### `x_rule_patch__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
-        if days is not None and days <= 3:
+        if days is None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
-        if days is not None and days <= 3:
+        if days is not None and days < 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_80` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_80: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
         if ago:
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
-        if days is not None and days <= 3:
+        if days is not None and days <= 4:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
```

### `x_rule_patch__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["travel_3d_destination"] = None
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["XXtravel_3dXX"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["TRAVEL_3D"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["XXtravel_3d_destinationXX"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_85` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_85: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["TRAVEL_3D_DESTINATION"] = True, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_86` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_86: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["travel_3d_destination"] = False, trip.group(1)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_87` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_87: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(None)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_88` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_88: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
             n = int(ago.group(1)) if ago.group(1).isdigit() else _NUM.get(ago.group(1).lower(), 1)
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
-            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
+            patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(2)
         if days is None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
```

### `x_rule_patch__mutmut_90` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_90: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
-        if days is None or days <= 90:
+        if days is not None or days <= 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
```

### `x_rule_patch__mutmut_91` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_91: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
-        if days is None or days <= 90:
+        if days is None or days < 90:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
```

### `x_rule_patch__mutmut_92` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_92: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -19,7 +19,7 @@
             days = n * {"day": 1, "week": 7, "month": 30}[ago.group(2).lower()]
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
-        if days is None or days <= 90:
+        if days is None or days <= 91:
             patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
```

### `x_rule_patch__mutmut_94` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_94: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
-            patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
+            patch["XXtravel_30d_3mXX"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
     days = None
```

### `x_rule_patch__mutmut_95` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_95: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
-            patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
+            patch["TRAVEL_30D_3M"], patch["travel_30d_3m_destination"] = True, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
     days = None
```

### `x_rule_patch__mutmut_98` (survived)

```diff
# app.modules.booking.intake_engine.x_rule_patch__mutmut_98: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -20,7 +20,7 @@
         if days is not None and days <= 3:
             patch["travel_3d"], patch["travel_3d_destination"] = True, trip.group(1)
         if days is None or days <= 90:
-            patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = True, trip.group(1)
+            patch["travel_30d_3m"], patch["travel_30d_3m_destination"] = False, trip.group(1)
         text = text[:trip.start()] + " " + text[trip.start() + (ago.end() if ago else trip.end() - trip.start()):]
     m = _DUR.search(text)
     days = None
```

### `x_save__mutmut_27` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_27: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     flag, _ = red_flag_state(form)
     rec = IntakeRecord(patient_id=p.id, appointment_id=appointment_id, data=form, codes=codes(form), red_flag=flag)
     db.add(rec)
-    base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
+    base = db.get(PatientBaseline, None) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
         if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
```

### `x_save__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     flag, _ = red_flag_state(form)
     rec = IntakeRecord(patient_id=p.id, appointment_id=appointment_id, data=form, codes=codes(form), red_flag=flag)
     db.add(rec)
-    base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
+    base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data=None)
     merged = dict(base.data or {})
     for f in FIELDS:
         if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
```

### `x_save__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     flag, _ = red_flag_state(form)
     rec = IntakeRecord(patient_id=p.id, appointment_id=appointment_id, data=form, codes=codes(form), red_flag=flag)
     db.add(rec)
-    base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
+    base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, )
     merged = dict(base.data or {})
     for f in FIELDS:
         if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
```

### `x_save__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     rec = IntakeRecord(patient_id=p.id, appointment_id=appointment_id, data=form, codes=codes(form), red_flag=flag)
     db.add(rec)
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
-    merged = dict(base.data or {})
+    merged = dict(base.data and {})
     for f in FIELDS:
         if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
```

### `x_save__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("baseline") and f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get(None) or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("XXbaselineXX") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("BASELINE") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("baseline") or f["section"] != "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("baseline") or f["section"] == "XXphase5XX") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("baseline") or f["section"] == "PHASE5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,7 +11,7 @@
     base = db.get(PatientBaseline, p.id) or PatientBaseline(patient_id=p.id, data={})
     merged = dict(base.data or {})
     for f in FIELDS:
-        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
+        if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] in PROFILE_SKIP:
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
```

### `x_save__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,7 +12,7 @@
     merged = dict(base.data or {})
     for f in FIELDS:
         if (f.get("baseline") or f["section"] == "phase5") and f["id"] in form and f["id"] not in PROFILE_SKIP:
-            merged[f["id"]] = form[f["id"]]
+            merged[f["id"]] = None
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
```

### `x_save__mutmut_61` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_61: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,7 +15,7 @@
             merged[f["id"]] = form[f["id"]]
     base.data, base.updated_at = merged, now_utc()
     db.add(base)
-    if not p.date_of_birth and form.get("dob"):
+    if not p.date_of_birth or form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
     if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
```

### `x_save__mutmut_70` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_70: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() or form.get("gender") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_71` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_71: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "XXXX").strip() and form.get("gender") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get(None) in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("XXgenderXX") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("GENDER") in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_77` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_77: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") not in ("male", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_78` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_78: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("XXmaleXX", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_79` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_79: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("MALE", "female", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_80` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_80: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("male", "XXfemaleXX", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("male", "FEMALE", "other"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "XXotherXX"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -17,7 +17,7 @@
     db.add(base)
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
-    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
+    if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "OTHER"):
         p.gender = form["gender"].capitalize()
     db.commit()
     db.refresh(rec)
```

### `x_save__mutmut_84` (survived)

```diff
# app.modules.booking.intake_engine.x_save__mutmut_84: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -18,7 +18,7 @@
     if not p.date_of_birth and form.get("dob"):
         p.date_of_birth = date.fromisoformat(form["dob"])
     if not (p.gender or "").strip() and form.get("gender") in ("male", "female", "other"):
-        p.gender = form["gender"].capitalize()
+        p.gender = None
     db.commit()
     db.refresh(rec)
     _sync_history(db, user, form)
```

### `x_score_device__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     d = (device or "").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
-    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
+    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) and re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
```

### `x_score_device__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     d = (device or "").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
-    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
+    watch = bool(_VALIDATED_WEARABLE.search(d) and _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
```

### `x_score_device__mutmut_21` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_21: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     d = (device or "").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
-    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
+    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, ))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
```

### `x_score_device__mutmut_22` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_22: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     d = (device or "").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
-    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
+    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"XXwatchXX", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
```

### `x_score_device__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -5,7 +5,7 @@
     d = (device or "").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
-    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
+    watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"WATCH", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
```

### `x_score_device__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) or not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_3` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_3: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """(reliability_score, tier) for a reading taken with `device`, by the rubric:
     medical-grade 0.85-1.0, validated wearable 0.70-0.84, budget band or wrist-based BP estimate 0.20-0.45,
     unknown device 0.10. A watch or wrist cuff measuring blood pressure is a wrist-based estimate (low)."""
-    d = (device or "").strip()
+    d = (device or "XXXX").strip()
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
```

### `x_score_device__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, ) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"XXwristXX", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"WRIST", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(None, d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     medical-grade 0.85-1.0, validated wearable 0.70-0.84, budget band or wrist-based BP estimate 0.20-0.45,
     unknown device 0.10. A watch or wrist cuff measuring blood pressure is a wrist-based estimate (low)."""
     d = (device or "").strip()
-    if not d or _UNKNOWN_DEVICE.search(d):
+    if not d and _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
```

### `x_score_device__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", None, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, None))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_42` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_42: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_43` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_43: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, ))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_45` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_45: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"XXupper.?armXX", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_46` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_46: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     if not d or _UNKNOWN_DEVICE.search(d):
         return 0.10, "unverified"
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
-    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
+    if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"UPPER.?ARM", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
```

### `x_score_device__mutmut_52` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_52: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
-    if vital in ("highest_temp", "home_temp") and watch:
+    if vital in ("XXhighest_tempXX", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
```

### `x_score_device__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
-    if vital in ("highest_temp", "home_temp") and watch:
+    if vital in ("HIGHEST_TEMP", "home_temp") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
```

### `x_score_device__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
-    if vital in ("highest_temp", "home_temp") and watch:
+    if vital in ("highest_temp", "XXhome_tempXX") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
```

### `x_score_device__mutmut_55` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_55: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     watch = bool(_VALIDATED_WEARABLE.search(d) or _BUDGET.search(d) or re.search(r"watch", d, re.I))
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
-    if vital in ("highest_temp", "home_temp") and watch:
+    if vital in ("highest_temp", "HOME_TEMP") and watch:
         return 0.30, "low"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
```

### `x_score_device__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
-        return 0.30, "low"  # skin temperature from a wrist device
+        return 1.3, "low"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
     if _BUDGET.search(d):
```

### `x_score_device__mutmut_57` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_57: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
-        return 0.30, "low"  # skin temperature from a wrist device
+        return 0.30, "XXlowXX"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
     if _BUDGET.search(d):
```

### `x_score_device__mutmut_58` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_58: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
     if vital == "home_bp" and (watch or (re.search(r"wrist", d, re.I) and not re.search(r"upper.?arm", d, re.I))):
         return 0.40, "low"
     if vital in ("highest_temp", "home_temp") and watch:
-        return 0.30, "low"  # skin temperature from a wrist device
+        return 0.30, "LOW"  # skin temperature from a wrist device
     if _VALIDATED_WEARABLE.search(d):
         return 0.78, "moderate_high"
     if _BUDGET.search(d):
```

### `x_score_device__mutmut_68` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_68: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if (vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d)) and False else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_71` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_71: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital in ("highest_temp", "home_temp") or _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_72` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_72: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital not in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_73` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_73: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital in ("XXhighest_tempXX", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_74` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_74: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital in ("HIGHEST_TEMP", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_75` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_75: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital in ("highest_temp", "XXhome_tempXX") and _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_76` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_76: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -15,5 +15,5 @@
     if _BUDGET.search(d):
         return 0.30, "low"
     if _MEDICAL.search(d):
-        return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
+        return (0.85 if vital in ("highest_temp", "HOME_TEMP") and _NON_CONTACT.search(d) else 0.92), "high"
     return 0.10, "unverified"
```

### `x_score_device__mutmut_81` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_81: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,4 +16,4 @@
         return 0.30, "low"
     if _MEDICAL.search(d):
         return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
-    return 0.10, "unverified"
+    return 1.1, "unverified"
```

### `x_score_device__mutmut_82` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_82: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,4 +16,4 @@
         return 0.30, "low"
     if _MEDICAL.search(d):
         return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
-    return 0.10, "unverified"
+    return 0.10, "XXunverifiedXX"
```

### `x_score_device__mutmut_83` (survived)

```diff
# app.modules.booking.intake_engine.x_score_device__mutmut_83: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -16,4 +16,4 @@
         return 0.30, "low"
     if _MEDICAL.search(d):
         return (0.85 if vital in ("highest_temp", "home_temp") and _NON_CONTACT.search(d) else 0.92), "high"
-    return 0.10, "unverified"
+    return 0.10, "UNVERIFIED"
```

### `x_serialize_record__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -4,7 +4,7 @@
     sections = []
     for s in SECTIONS:
         items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
-                 for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
+                 for f in FIELDS if f["section"] != s["id"] and f["id"] in data]
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
```

### `x_serialize_record__mutmut_31` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_31: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
-            sections.append({"id": s["id"], "title": s["title"], "items": items})
+            sections.append({"XXidXX": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
     return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
-            sections.append({"id": s["id"], "title": s["title"], "items": items})
+            sections.append({"ID": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
     return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
-            sections.append({"id": s["id"], "title": s["title"], "items": items})
+            sections.append({"id": s["id"], "XXtitleXX": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
     return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
         items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
-            sections.append({"id": s["id"], "title": s["title"], "items": items})
+            sections.append({"id": s["id"], "TITLE": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
     return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_47` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_47: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"XXidXX": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_48` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_48: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"ID": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_49` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_49: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"id": r.id, "XXappointment_idXX": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     data = r.data or {}
     sections = []
     for s in SECTIONS:
-        items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
+        items = [{"XXfieldXX": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
```

### `x_serialize_record__mutmut_50` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_50: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"id": r.id, "APPOINTMENT_ID": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_51` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_51: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"id": r.id, "appointment_id": r.appointment_id, "XXcreated_atXX": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_52` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_52: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,5 +8,5 @@
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
     on = [BY_ID[f]["label"] for f in RED_FLAG_FIELDS if data.get(f) is True]
-    return {"id": r.id, "appointment_id": r.appointment_id, "created_at": r.created_at.isoformat(), "sections": sections,
+    return {"id": r.id, "appointment_id": r.appointment_id, "CREATED_AT": r.created_at.isoformat(), "sections": sections,
             "codes": r.codes or [], "red_flag": r.red_flag, "red_flags": on}
```

### `x_serialize_record__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_serialize_record__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     data = r.data or {}
     sections = []
     for s in SECTIONS:
-        items = [{"field": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
+        items = [{"FIELD": f["id"], "label": f["label"], "value": _display(f, data[f["id"]])}
                  for f in FIELDS if f["section"] == s["id"] and f["id"] in data]
         if items:
             sections.append({"id": s["id"], "title": s["title"], "items": items})
```

### `x_summary_line__mutmut_10` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_10: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
-    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
+    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(None) is True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
```

### `x_summary_line__mutmut_11` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_11: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
-    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
+    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is not True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
```

### `x_summary_line__mutmut_12` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_12: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
-    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
+    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
```

### `x_summary_line__mutmut_13` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_13: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
-    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
+    no = None
     bits = []
     if yes:
         bits.append("has: " + ", ".join(yes))
```

### `x_summary_line__mutmut_14` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_14: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
-    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
+    no = [BY_ID[f]["label"].upper() for f in keys if d.get(f) is False]
     bits = []
     if yes:
         bits.append("has: " + ", ".join(yes))
```

### `x_summary_line__mutmut_17` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_17: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
-    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
+    no = [BY_ID[f]["label"].lower() for f in keys if d.get(None) is False]
     bits = []
     if yes:
         bits.append("has: " + ", ".join(yes))
```

### `x_summary_line__mutmut_18` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_18: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
-    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
+    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is not False]
     bits = []
     if yes:
         bits.append("has: " + ", ".join(yes))
```

### `x_summary_line__mutmut_19` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_19: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -3,7 +3,7 @@
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
-    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
+    no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
     bits = []
     if yes:
         bits.append("has: " + ", ".join(yes))
```

### `x_summary_line__mutmut_2` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_2: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,6 +1,6 @@
 def summary_line(r: IntakeRecord) -> str:
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
-    d = r.data or {}
+    d = r.data and {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
```

### `x_summary_line__mutmut_23` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_23: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
-        bits.append("has: " + ", ".join(yes))
+        bits.append("XXhas: XX" + ", ".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
```

### `x_summary_line__mutmut_24` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_24: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
-        bits.append("has: " + ", ".join(yes))
+        bits.append("HAS: " + ", ".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
```

### `x_summary_line__mutmut_26` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_26: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -6,7 +6,7 @@
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
-        bits.append("has: " + ", ".join(yes))
+        bits.append("has: " + "XX, XX".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
```

### `x_summary_line__mutmut_29` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_29: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     if yes:
         bits.append("has: " + ", ".join(yes))
     if no:
-        bits.append("does not have: " + ", ".join(no))
+        bits.append("XXdoes not have: XX" + ", ".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
```

### `x_summary_line__mutmut_30` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_30: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     if yes:
         bits.append("has: " + ", ".join(yes))
     if no:
-        bits.append("does not have: " + ", ".join(no))
+        bits.append("DOES NOT HAVE: " + ", ".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
```

### `x_summary_line__mutmut_32` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_32: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -8,7 +8,7 @@
     if yes:
         bits.append("has: " + ", ".join(yes))
     if no:
-        bits.append("does not have: " + ", ".join(no))
+        bits.append("does not have: " + "XX, XX".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
```

### `x_summary_line__mutmut_33` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_33: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
         bits.append("has: " + ", ".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
-    if d.get("onset_date"):
+    if d.get(None):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
```

### `x_summary_line__mutmut_34` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_34: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
         bits.append("has: " + ", ".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
-    if d.get("onset_date"):
+    if d.get("XXonset_dateXX"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
```

### `x_summary_line__mutmut_35` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_35: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -9,7 +9,7 @@
         bits.append("has: " + ", ".join(yes))
     if no:
         bits.append("does not have: " + ", ".join(no))
-    if d.get("onset_date"):
+    if d.get("ONSET_DATE"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
```

### `x_summary_line__mutmut_36` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_36: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
-        bits.append(f"started {d['onset_date']}")
+        bits.append(None)
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_37` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_37: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
-        bits.append(f"started {d['onset_date']}")
+        bits.append(f"started {d['XXonset_dateXX']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_38` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_38: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -10,7 +10,7 @@
     if no:
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
-        bits.append(f"started {d['onset_date']}")
+        bits.append(f"started {d['ONSET_DATE']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_39` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_39: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,6 +11,6 @@
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
-    if d.get("trend"):
+    if d.get(None):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_4` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_4: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def summary_line(r: IntakeRecord) -> str:
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
-    keys = ["fever_present", *SYMPTOM_TOGGLES]
+    keys = ["XXfever_presentXX", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
```

### `x_summary_line__mutmut_40` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_40: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,6 +11,6 @@
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
-    if d.get("trend"):
+    if d.get("XXtrendXX"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_41` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_41: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -11,6 +11,6 @@
         bits.append("does not have: " + ", ".join(no))
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
-    if d.get("trend"):
+    if d.get("TREND"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_44` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_44: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -12,5 +12,5 @@
     if d.get("onset_date"):
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
-        bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
+        bits.append(f"trend: {_display(BY_ID['trend'], None)}")
     return "Patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_5` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_5: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -1,7 +1,7 @@
 def summary_line(r: IntakeRecord) -> str:
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
-    keys = ["fever_present", *SYMPTOM_TOGGLES]
+    keys = ["FEVER_PRESENT", *SYMPTOM_TOGGLES]
     yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
```

### `x_summary_line__mutmut_52` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_52: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,4 +13,4 @@
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
-    return "Patient's intake answers: " + "; ".join(bits)
+    return "XXPatient's intake answers: XX" + "; ".join(bits)
```

### `x_summary_line__mutmut_53` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_53: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,4 +13,4 @@
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
-    return "Patient's intake answers: " + "; ".join(bits)
+    return "patient's intake answers: " + "; ".join(bits)
```

### `x_summary_line__mutmut_54` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_54: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,4 +13,4 @@
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
-    return "Patient's intake answers: " + "; ".join(bits)
+    return "PATIENT'S INTAKE ANSWERS: " + "; ".join(bits)
```

### `x_summary_line__mutmut_56` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_56: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -13,4 +13,4 @@
         bits.append(f"started {d['onset_date']}")
     if d.get("trend"):
         bits.append(f"trend: {_display(BY_ID['trend'], d['trend'])}")
-    return "Patient's intake answers: " + "; ".join(bits)
+    return "Patient's intake answers: " + "XX; XX".join(bits)
```

### `x_summary_line__mutmut_6` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_6: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
-    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
+    yes = None
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
```

### `x_summary_line__mutmut_7` (survived)

```diff
# app.modules.booking.intake_engine.x_summary_line__mutmut_7: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -2,7 +2,7 @@
     """One line for the doctor's AI facts list: yes/no symptoms and timing from the intake."""
     d = r.data or {}
     keys = ["fever_present", *SYMPTOM_TOGGLES]
-    yes = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is True]
+    yes = [BY_ID[f]["label"].upper() for f in keys if d.get(f) is True]
     no = [BY_ID[f]["label"].lower() for f in keys if d.get(f) is False]
     bits = []
     if yes:
```

### `x_turn__mutmut_186` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_186: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
                 state["check"].remove(t)
                 state["form"].setdefault(t, False)
             if not _resolved(state, t):
-                state["asked"][t] = state["asked"].get(t, 0) + 1
+                state["asked"][t] = state["asked"].get(None, 0) + 1
         compute(state["form"])
 
     halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_192` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_192: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
                 state["check"].remove(t)
                 state["form"].setdefault(t, False)
             if not _resolved(state, t):
-                state["asked"][t] = state["asked"].get(t, 0) + 1
+                state["asked"][t] = state["asked"].get(t, 1) + 1
         compute(state["form"])
 
     halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_193` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_193: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -37,7 +37,7 @@
                 state["check"].remove(t)
                 state["form"].setdefault(t, False)
             if not _resolved(state, t):
-                state["asked"][t] = state["asked"].get(t, 0) + 1
+                state["asked"][t] = state["asked"].get(t, 0) + 2
         compute(state["form"])
 
     halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_206` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_206: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -42,7 +42,7 @@
 
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
-    must = state["check"][0] if state["check"] else None
+    must = None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
```

### `x_turn__mutmut_207` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_207: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -42,7 +42,7 @@
 
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
-    must = state["check"][0] if state["check"] else None
+    must = state["check"][0] if (state["check"]) and False else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
```

### `x_turn__mutmut_216` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_216: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -43,7 +43,7 @@
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
-    if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
+    if must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_217` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_217: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -43,8 +43,7 @@
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
-    if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+    if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE) and missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_218` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_218: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -43,7 +43,7 @@
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
-    if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
+    if not must and missing and (missing[0] in RED_FLAG_FIELDS and missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_220` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_220: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -43,7 +43,7 @@
     halted, flags_on = red_flag_state(state["form"])
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
-    if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
+    if not must and missing and (missing[0] not in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_224` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_224: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] not in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_225` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_225: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("XXmain_symptoms_narrativeXX", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_226` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_226: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("MAIN_SYMPTOMS_NARRATIVE", "onset_date", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_227` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_227: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("main_symptoms_narrative", "XXonset_dateXX", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_228` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_228: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("main_symptoms_narrative", "ONSET_DATE", "trend")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_229` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_229: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "XXtrendXX")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_230` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_230: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -44,7 +44,7 @@
     missing = _todo(state, ctx)
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
-                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
+                                 or missing[0] in ("main_symptoms_narrative", "onset_date", "TREND")):
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
```

### `x_turn__mutmut_231` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_231: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -45,7 +45,7 @@
     must = state["check"][0] if state["check"] else None
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
-        must = missing[0]
+        must = None
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
```

### `x_turn__mutmut_234` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_234: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -46,7 +46,7 @@
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
-    probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
+    probes = [] if (must or state["n"] >= MAX_QUESTIONS) and False else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
```

### `x_turn__mutmut_236` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_236: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -46,7 +46,7 @@
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
-    probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
+    probes = [] if must and state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
```

### `x_turn__mutmut_239` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_239: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -46,7 +46,7 @@
     if not must and missing and (missing[0] in RED_FLAG_FIELDS or missing[0].startswith(DEVICE)
                                  or missing[0] in ("main_symptoms_narrative", "onset_date", "trend")):
         must = missing[0]
-    probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
+    probes = [] if must or state["n"] > MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
```

### `x_turn__mutmut_252` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_252: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -48,7 +48,7 @@
         must = missing[0]
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
-    if message and not halted:
+    if message or not halted:
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
```

### `x_turn__mutmut_259` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_259: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -49,7 +49,7 @@
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
-        ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
+        ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], None, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
```

### `x_turn__mutmut_261` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_261: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -49,7 +49,7 @@
     probes = [] if must or state["n"] >= MAX_QUESTIONS else probe_pool(state["form"], state["asked"], state["probes"])
 
     if message and not halted:
-        ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
+        ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, None)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
```

### `x_turn__mutmut_276` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_276: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -51,7 +51,7 @@
     if message and not halted:
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
-            ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
+            ups = evidenced(ai_out.get("form_updates"), state["messages"], None)
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
```

### `x_turn__mutmut_288` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_288: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), key=None):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_290` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_290: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), ):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_292` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_292: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), key=lambda kv: bool(None)):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_293` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_293: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get(None))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_295` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_295: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("XXonly_ifXX"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_296` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_296: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -52,7 +52,7 @@
         ai_out = _ai_turn(llm_factory, state["form"], ctx, state["messages"], must, missing, probes)
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
-            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
+            for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("ONLY_IF"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
```

### `x_turn__mutmut_297` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_297: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,8 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" and BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_298` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_298: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid in state["targets"] and state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_303` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_303: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid not in state["targets"] or state["sources"].get(fid) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_306` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_306: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(None) == "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_309` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_309: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) != "chat" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_310` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_310: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "XXchatXX" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_311` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_311: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -53,7 +53,7 @@
         if ai_out:
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
-                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
+                if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "CHAT" \
                         or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
```

### `x_turn__mutmut_312` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_312: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["XXkindXX"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_313` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_313: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["KIND"] in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_314` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_314: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] not in ("vital", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_315` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_315: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("XXvitalXX", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_316` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_316: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("VITAL", "list", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_317` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_317: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("vital", "XXlistXX", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_318` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_318: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("vital", "LIST", "tags"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_319` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_319: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("vital", "list", "XXtagsXX"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_320` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_320: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -54,7 +54,7 @@
             ups = evidenced(ai_out.get("form_updates"), state["messages"], state["targets"])
             for fid, v in sorted(ups.items(), key=lambda kv: bool(BY_ID[kv[0]].get("only_if"))):
                 if fid not in state["form"] or fid in state["targets"] or state["sources"].get(fid) == "chat" \
-                        or BY_ID[fid]["kind"] in ("vital", "list", "tags"):
+                        or BY_ID[fid]["kind"] in ("vital", "list", "TAGS"):
                     _set(state, fid, v)
             compute(state["form"])
             halted, flags_on = red_flag_state(state["form"])
```

### `x_turn__mutmut_344` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_344: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -60,7 +60,7 @@
             halted, flags_on = red_flag_state(state["form"])
             missing = _todo(state, ctx)
             if must and _resolved(state, must):
-                must = None
+                must = ""
 
     # the next question
     chips: list[str] = []
```

### `x_turn__mutmut_346` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_346: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -64,7 +64,7 @@
 
     # the next question
     chips: list[str] = []
-    target = None
+    target = ""
     if halted:
         text = URGENT_TEXT
     elif state["check"]:
```

### `x_turn__mutmut_355` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_355: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["XXYesXX", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_356` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_356: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["yes", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_357` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_357: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["YES", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_358` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_358: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["Yes", "XXNoXX"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_359` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_359: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["Yes", "no"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_360` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_360: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -69,7 +69,7 @@
         text = URGENT_TEXT
     elif state["check"]:
         target = state["check"][0]
-        text, chips = CHECK_TEXT[target], ["Yes", "No"]
+        text, chips = CHECK_TEXT[target], ["Yes", "NO"]
     elif "main_symptoms_narrative" not in state["form"]:
         target = "main_symptoms_narrative"
         name = ctx["name"]
```

### `x_turn__mutmut_366` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_366: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -71,7 +71,7 @@
         target = state["check"][0]
         text, chips = CHECK_TEXT[target], ["Yes", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
-        target = "main_symptoms_narrative"
+        target = None
         name = ctx["name"]
         text = (f"Hello {name}, welcome back. I have your records, so I'll only ask what's new. What's been bothering you?"
                 if ctx["returning"] else f"Hello {name}! I'm here to help your doctor prepare for your visit. What's been bothering you?")
```

### `x_turn__mutmut_367` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_367: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -71,7 +71,7 @@
         target = state["check"][0]
         text, chips = CHECK_TEXT[target], ["Yes", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
-        target = "main_symptoms_narrative"
+        target = "XXmain_symptoms_narrativeXX"
         name = ctx["name"]
         text = (f"Hello {name}, welcome back. I have your records, so I'll only ask what's new. What's been bothering you?"
                 if ctx["returning"] else f"Hello {name}! I'm here to help your doctor prepare for your visit. What's been bothering you?")
```

### `x_turn__mutmut_368` (survived)

```diff
# app.modules.booking.intake_engine.x_turn__mutmut_368: survived
--- app/modules/booking/intake_engine.py
+++ app/modules/booking/intake_engine.py
@@ -71,7 +71,7 @@
         target = state["check"][0]
         text, chips = CHECK_TEXT[target], ["Yes", "No"]
     elif "main_symptoms_narrative" not in state["form"]:
-        target = "main_symptoms_narrative"
+        target = "MAIN_SYMPTOMS_NARRATIVE"
         name = ctx["name"]
         text = (f"Hello {name}, welcome back. I have your records, so I'll only ask what's new. What's been bothering you?"
                 if ctx["returning"] else f"Hello {name}! I'm here to help your doctor prepare for your visit. What's been bothering you?")
```
