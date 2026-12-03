# DDHT unit testing and white-box testing report

**Run on:** 3 Dec 2026 · **Code:** `full-system/backend` (FastAPI, Python 3.12) · **Tools:** pytest 8, pytest-cov (coverage.py), FastAPI TestClient

## Result

| | |
|---|---|
| Test cases run | **639** (pytest counts each parametrised case separately) |
| Passed | **637** |
| Failed / errors | **0 / 0** |
| Skipped | 2 (`test_llm_live.py`: they call the real Hugging Face model and only run when a real `HF_TOKEN` is set) |
| Time | 297 s |
| **Line coverage** | **98%** (6,196 statements, 124 not run) |
| Files at 100% | **42 of 52** source files |

Evidence in this folder:

- `pytest_output.txt`: the full console output with the coverage table and the missing line numbers.
- `coverage_html/index.html`: open in a browser. Every file is shown line by line; green lines ran, red lines did not.
- `coverage.xml`: machine-readable coverage (Cobertura format).
- `junit_results.xml`: every test case with its result and time (JUnit format).

## How we did the unit testing

1. **Framework.** All backend tests are written with **pytest** (the Python equivalent of JUnit). Tests live in
   `full-system/backend/tests/`, one file per area. Each sub-group wrote tests for the module it built in each sprint.
2. **Isolation.** `tests/conftest.py` gives every test a clean environment:
   - a separate PostgreSQL database (`ddht_test`), wiped and re-filled with fictional demo data before each test;
   - a temporary folder for uploads, the Chroma vector store and outgoing e-mails;
   - local hashing embeddings (no network) and fast bcrypt (4 rounds);
   - all real API keys blanked, so no test can call Groq, Gemini or send e-mail. The LLM is replaced by a recording
     **fake** so tests can check exactly what text would reach the AI.
3. **Black-box style unit tests** call the real API through FastAPI's `TestClient` (for example "a doctor without
   consent gets 403 and nothing is logged as granted").
4. **White-box tests.** After the first coverage run we opened the HTML report, looked at the red (not run) lines
   and wrote tests aimed at those branches: error paths, boundary values and rare cases. The files named
   `*_more.py` and the files whose description starts with "Unit tests (white box)" were written this way. Examples:
   - every branch of `check_doctor_patient_access` (no consent, revoked, unverified doctor, inactive account);
   - eGFR, FIB-4, ASCVD and anaemia formulas checked against published example values, including the cut-offs;
   - upload rules: wrong magic bytes, empty file, 10 MB limit, non-medical file, delete after the 7-day window;
   - JWT: expired, edited, unsigned and old-version tokens; login lock after 10 failures;
   - appointment rules: reschedule cut-off of 6 hours, confirm only from REQUESTED, complete only from CONFIRMED.
5. **Coverage** is measured with pytest-cov over the whole `app` package (`.coveragerc`). Two helper scripts that
   are run by hand and are not part of the running app (`ai/check.py`, `ai/reindex.py`) are left out.

## What is not covered (why 98% and not 100%)

The guideline asks for 100% coverage. We reached 100% in 42 of 52 files; the remaining 2% (124 lines) is:

| File | Not run | Reason |
|---|---|---|
| `booking/intake_engine.py` | 70 lines (91%) | Rare branches of the booking-chat engine: unusual answer combinations, fallback wording when the LLM returns something unexpected. Each needs a hand-built chat state; not finished before the deadline. |
| `decision_support/service.py` | 24 lines (93%) | Branches for missing or out-of-range inputs (for example no cholesterol report, age outside the formula's range) in some scores. |
| `auth/router.py` | 14 lines (92%) | Old doctor self-registration branch. Doctors now join only through the doctor application, so this code can no longer be reached from the API (candidate for removal), plus the database race-condition handler (two sign-ups with the same e-mail at the same instant). |
| `db/init_db.py` | 6 lines | Demo-data seeding branches used only on a fresh empty database. |
| others (5 files) | 1–3 lines each | Single defensive checks (for example a schema validator's error line). |

These are listed honestly as future work; none of them is in the access-control, upload or AI-authorization code,
which are all at 100%.

## Coverage per file

| File | Statements | Not run | Coverage | Missing lines |
|---|---|---|---|---|
| `app/core/config.py` | 114 | 0 | **100%** |  |
| `app/core/deps.py` | 37 | 0 | **100%** |  |
| `app/core/errors.py` | 49 | 0 | **100%** |  |
| `app/core/security.py` | 19 | 0 | **100%** |  |
| `app/db/init_db.py` | 174 | 6 | **97%** | 300-305, 392 |
| `app/db/session.py` | 13 | 0 | **100%** |  |
| `app/main.py` | 35 | 0 | **100%** |  |
| `app/models/__init__.py` | 411 | 0 | **100%** |  |
| `app/models/doctor_onboarding.py` | 67 | 0 | **100%** |  |
| `app/modules/admin/router.py` | 133 | 0 | **100%** |  |
| `app/modules/ai/agent.py` | 77 | 0 | **100%** |  |
| `app/modules/ai/embeddings.py` | 84 | 0 | **100%** |  |
| `app/modules/ai/llm.py` | 224 | 0 | **100%** |  |
| `app/modules/ai/router.py` | 46 | 0 | **100%** |  |
| `app/modules/ai/tools.py` | 95 | 0 | **100%** |  |
| `app/modules/ai/vector_store.py` | 88 | 0 | **100%** |  |
| `app/modules/appointments/router.py` | 116 | 0 | **100%** |  |
| `app/modules/appointments/service.py` | 271 | 3 | **99%** | 236-238 |
| `app/modules/auth/email_verification.py` | 85 | 0 | **100%** |  |
| `app/modules/auth/router.py` | 170 | 14 | **92%** | 124-129, 137-141, 143-146, 154 |
| `app/modules/booking/chat_router.py` | 22 | 0 | **100%** |  |
| `app/modules/booking/cities.py` | 5 | 0 | **100%** |  |
| `app/modules/booking/intake.py` | 130 | 1 | **99%** | 254 |
| `app/modules/booking/intake_engine.py` | 783 | 70 | **91%** | 77, 84, 98, 103-104, 109, 113, 149, 151, 157, 172-174, 196, 206, 221-223, 280, 295, 301-302, 422, 426, 449, 462, 484, 489, 537, 539, 568, 665, 719, 743, 748, 753, 755, 793, 830-832, 836-837, 864, 870, 872-873, 875, 902, 909, 912, 914, 916, 918, 920-921, 923, 935, 995, 1072, 1074, 1078, 1080, 1086, 1098, 1139, 1197, 1203, 1210, 1227 |
| `app/modules/booking/intake_schema.py` | 24 | 0 | **100%** |  |
| `app/modules/booking/questionnaire.py` | 111 | 0 | **100%** |  |
| `app/modules/booking/router.py` | 94 | 0 | **100%** |  |
| `app/modules/decision_support/conditions.py` | 128 | 3 | **98%** | 78, 129-130 |
| `app/modules/decision_support/explain.py` | 72 | 0 | **100%** |  |
| `app/modules/decision_support/heart_model.py` | 40 | 0 | **100%** |  |
| `app/modules/decision_support/labs.py` | 158 | 1 | **99%** | 149 |
| `app/modules/decision_support/medsafety.py` | 59 | 1 | **98%** | 141 |
| `app/modules/decision_support/router.py` | 71 | 0 | **100%** |  |
| `app/modules/decision_support/scores.py` | 81 | 0 | **100%** |  |
| `app/modules/decision_support/service.py` | 353 | 24 | **93%** | 78, 99-100, 132, 134, 143, 146, 148, 214, 228-230, 246, 261-263, 291-293, 318, 325-327, 393 |
| `app/modules/doctors/councils.py` | 6 | 0 | **100%** |  |
| `app/modules/doctors/doctor_documents.py` | 155 | 0 | **100%** |  |
| `app/modules/doctors/doctor_mail.py` | 46 | 0 | **100%** |  |
| `app/modules/doctors/doctor_onboarding.py` | 258 | 0 | **100%** |  |
| `app/modules/doctors/router.py` | 116 | 0 | **100%** |  |
| `app/modules/records/consent.py` | 74 | 0 | **100%** |  |
| `app/modules/records/documents.py` | 208 | 0 | **100%** |  |
| `app/modules/records/documents_router.py` | 87 | 0 | **100%** |  |
| `app/modules/records/history.py` | 49 | 0 | **100%** |  |
| `app/modules/records/medical_check.py` | 62 | 0 | **100%** |  |
| `app/modules/records/patient_data.py` | 112 | 0 | **100%** |  |
| `app/modules/records/router.py` | 175 | 0 | **100%** |  |
| `app/schemas/__init__.py` | 122 | 1 | **99%** | 53 |
| `app/shared/access_control.py` | 95 | 0 | **100%** |  |
| `app/shared/audit.py` | 58 | 0 | **100%** |  |
| `app/shared/document_processing.py` | 80 | 0 | **100%** |  |
| `app/shared/storage.py` | 54 | 0 | **100%** |  |

## Test files

| File | Test functions | What it tests |
|---|---|---|
| `test_access_control.py` | 19 | Mandatory security tests 1-4, 10, 11 and suite items 5-12, 19, 22. |
| `test_admin_and_database.py` | 16 | 20-22 admin authorization / verification / logging + database validation. |
| `test_ai.py` | 20 | Security tests 5, 12, 13 and suite items 23-28 (AI authorization, RAG isolation, sources, insufficient info, comparison, endpoint security). |
| `test_appointment_completion.py` | 5 | After an appointment: the assigned doctor marks it completed (records a previous visit) or a no-show. |
| `test_appointments.py` | 19 | Online consultations, phase 1: availability, booking, notifications. |
| `test_auth_and_roles.py` | 11 | 1-4: login success/failure, JWT, role authorization (+ logout, registration). |
| `test_booking_chat_flow.py` | 2 | The booking chat asks a limited number of questions, never asks for consent in the chat (that's a checkbox), and the doctor gets a short "latest from  |
| `test_booking_questions.py` | 8 | Booking questions: required, validated per patient, stored, shown to the doctor and used by the risk models. |
| `test_consent_requests.py` | 4 | Doctors asking patients for access: request, approve, decline, cool-down, and who may do what. |
| `test_decision_support.py` | 53 | Decision Support module: formulas against published values, report parsing, medication safety, the symptom model, access control, audit and removabili |
| `test_decision_support_more.py` | 19 | Unit tests (white box) for decision support: lab reading, scores, the heart model, medicine safety, the facts given to the AI, and the analysis when p |
| `test_doctor_applications.py` | 7 | Doctor applications: apply with documents -> automatic check -> admin decision -> email link -> set password. |
| `test_doctor_doc_reader.py` | 5 | The doctor-document reader: certificate scans go to Groq, photo IDs never leave the server. |
| `test_doctor_mail.py` | 15 | Unit tests (white box) for doctor application emails, the councils list and the document checks. |
| `test_doctor_onboarding_more.py` | 26 | Unit tests (white box) for doctor onboarding, the doctors API and the appointment rules. |
| `test_documents_more.py` | 19 | Unit tests (white box) for the document pipeline: upload rules, PDF reading, indexing and deleting. |
| `test_documents_router_more.py` | 20 | Unit tests (white box) for the document API, the medical-content check, file storage and booking intake. |
| `test_email_verification.py` | 5 | Patients confirm their email with a 6-digit code at sign-up; they cannot sign in before that. |
| `test_email_verification_more.py` | 15 | Unit tests (white box) for email codes, sign-in, passwords, the audit log, appointments and the admin API. |
| `test_embeddings_llm.py` | 19 | Unit tests (white box) for embeddings, the AI providers, the AI agent and the booking questions. |
| `test_errors_and_init_db.py` | 16 | Unit tests (white box) for error handling, login checks, demo data setup and consent. |
| `test_intake.py` | 9 | Check-in by reception, a visit's symptoms and vitals, health background, local patterns, consent at booking. |
| `test_intake_chat.py` | 16 | Intake chat (chat only): fills the intake record silently, asks one natural question at a time (warning signs only when they fit the problem, never a  |
| `test_llm_live.py` | 2 | Live checks against Hugging Face. Skipped unless a real HF_TOKEN is present in the environment when pytest starts (never runs in offline CI). |
| `test_local_medgemma.py` | 7 | Local MedGemma through Ollama: request shape, reasoning removal, errors, and local embeddings. |
| `test_new_accounts_and_providers.py` | 19 | New self-registered accounts end to end, the Groq LLM provider, and the document-search fallback. |
| `test_nonfunctional.py` | 16 | Non-functional requirement tests (security, error handling, data integrity, record accuracy, response time). |
| `test_password_reset.py` | 4 | Forgot password: a 6-digit code goes to the account's email; with it the user chooses a new password. |
| `test_patient_data_history.py` | 14 | Unit tests (white box) for access control, patient data and health history. |
| `test_records_router_more.py` | 19 | Unit tests (white box) for the records API and app settings. |
| `test_reschedule_cutoff.py` | 2 | Patients can move a booking to another free time only until 6 hours before it starts; doctors any time before the start. The booking answers and the i |
| `test_upload_medical_check.py` | 6 | Patients can upload medical documents only. Rules decide (no LLM); the local model only reads photos. |
| `test_uploads_and_documents.py` | 19 | Security tests 6-9 and suite items 13-18 (uploads + PDF pipeline). |
| `test_vector_store.py` | 14 | Unit tests (white box) for patient-filtered vector search and the AI endpoints' error handling. |

(One test function can run several cases through `@pytest.mark.parametrize`, which is why 639 cases come from fewer functions.)

## How to run it again

```bash
cd full-system/backend
createdb ddht_test        # once
.venv/bin/pytest --cov=app --cov-report=term-missing --cov-report=html
```

The frontend (React) is tested separately through GUI tests (`testing/3_gui_testing`), not unit tests.
