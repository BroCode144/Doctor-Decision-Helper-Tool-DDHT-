# DDHT – Acceptance Level Testing

**Project:** DDHT (Doctor Decision Helper Tool), full system  
**Test level:** Acceptance (black box, from the user's point of view)  
**Basis:** the 14 user stories US-01 … US-14 and their acceptance criteria in `01_Requirements`  
**Date run:** 3 Dec 2026  **Result:** **15 / 15 passed, all 14 user stories accepted**

---

## 1. What acceptance testing means here

Acceptance testing checks that the finished system does what each **user** (patient, doctor,
receptionist, admin, applicant doctor) asked for in their user story. Every acceptance criterion
written under a user story is turned into a test case with **Given / When / Then** steps. A story is
*accepted* only when every one of its criteria passes.

The tests are **black box**: they use the system only through what a user can reach (the web
pages and the same HTTP API the pages call), with the real role checks and a real PostgreSQL
database. They do not look inside the code.

## 2. How the tests were run

| Part | What | Where |
|---|---|---|
| Automated acceptance tests | 15 tests, one or more per user story, written in Given/When/Then form, run against the real API and a PostgreSQL test database (`pytest`) | `test_acceptance_user_stories.py` (also at `full-system/backend/tests/`) |
| Visual evidence | Screenshots of each story in the running web app (Playwright, Chrome). Nothing was submitted while taking them. | `screenshots/` and `acceptance_evidence.spec.js` |
| Raw result | Full pytest output | `acceptance_pytest_output.txt` |

**Test environment:** macOS, Python 3.12, FastAPI backend, PostgreSQL 16 + pgvector, React/Vite
frontend served locally, Chrome (Playwright). Fictional demo data only.

**Two things are replaced so the result is repeatable and private:**
- E-mail is not really sent. The 6-digit codes and set-password links are captured instead.
- The AI model is a recording stand-in, so tests do not depend on an internet AI service and we can
  check exactly what data reached it.

**Command:** `cd full-system/backend && pytest tests/test_acceptance_user_stories.py -v`

## 3. Acceptance test cases and results

| ID | User story | Given / When / Then (acceptance criteria) | Expected | Actual | Result | Evidence |
|---|---|---|---|---|---|---|
| AT-01 | **US-01** Patient registers with e-mail | **Given** a new patient **When** they sign up **Then** a 6-digit code is e-mailed; signing in before entering it is refused; a wrong code is refused; the correct code activates the account | Code sent; login blocked (EMAIL_NOT_VERIFIED) until the right code; then login works | As expected | ✅ Pass | `AT01_register_form.png` |
| AT-01b | US-01 (expired code) | **Given** a code older than 10 minutes **When** it is entered **Then** it is refused | HTTP 400 | HTTP 400 | ✅ Pass | test output |
| AT-02 | **US-02** Patient books a visit and describes the problem | **Given** the doctor has working hours **When** the patient picks a free slot and books with their own words **Then** only free slots within 30 days are shown, status is REQUESTED, the slot disappears, and the doctor sees the patient's words and chat answers | All met | As expected | ✅ Pass | `AT02_book_step1…3`, `AT02_requested_appointment.png` |
| AT-03 | **US-03** Warning about dangerous symptoms | **Given** the booking chat **When** the patient reports a warning sign (chest pain with sweating) **Then** the 108 / emergency message is shown at once, and the doctor gets an urgent alert | 108 message shown; appointment marked urgent | As expected | ✅ Pass | `AT03_warning_sign_108.png` |
| AT-04 | **US-04** Patient chooses which doctors see records | **Given** a doctor with access **When** the patient revokes consent **Then** the doctor is denied at once; **When** consent is granted again **Then** access works at once | 403 after revoke, 200 after grant | As expected | ✅ Pass | `AT04_patient_grant_revoke.png`, `AT04_doctor_without_consent_denied.png` |
| AT-05 | **US-05** Patient uploads old reports | **When** the patient uploads a medical PDF **Then** it is accepted and indexed for AI search; a non-medical PDF (CV) is rejected; a file over 10 MB is rejected; a file that only pretends to be a PDF is rejected | 201 + INDEXED; 422 NOT_A_MEDICAL_DOCUMENT; rejections | As expected | ✅ Pass | `AT05_upload_form.png`, `AT05_my_documents.png` |
| AT-06 | **US-06** Doctor sees all history in one place | **Given** an authorised doctor **When** they open the patient **Then** profile, records, timeline, history, documents and intake all load and include medicines and diagnoses; a doctor without consent gets nothing | 200 for all; 403 for the other doctor | As expected | ✅ Pass | `AT06_workspace_overview.png`, `AT06_workspace_timeline.png` |
| AT-07 | **US-07** AI summary with sources | **When** the doctor asks for a summary or asks a question **Then** every source has a date, a type and a record/document; every cited [S#] appears in the answer; no other patient's data reached the AI | All met | As expected | ✅ Pass | `AT07_ai_summary_with_sources.png` |
| AT-08 | **US-08** Risk scores from reports | **When** the doctor runs decision support **Then** eGFR, FIB-4, anaemia, glycaemia, ASCVD and heart-model results are shown; missing inputs are listed instead of guessed (FIB-4 asks for AST/ALT, eGFR for creatinine) | All scores present; missing inputs listed | As expected | ✅ Pass | `AT08_AT09_decision_support.png` |
| AT-09 | **US-09** Unsafe medicine combination warning | **Given** the patient takes amlodipine **When** the doctor proposes simvastatin 40 mg **Then** the interaction is shown with severity and a source | Interaction with severity + source | As expected | ✅ Pass | `AT08_AT09_decision_support.png` |
| AT-10 | **US-10** Doctor sets working hours | **When** the doctor sets 10:00–12:00 and a day off **Then** patients only see slots inside those hours and none on the day off | Slots follow hours and time off | As expected | ✅ Pass | `AT10_doctor_availability.png` |
| AT-11 | **US-11** Reception checks patients in | **Then** reception sees only today's visits (not tomorrow's); vitals are saved on check-in; reception cannot open medical records or the AI | Today only; vitals saved; 403 on records and AI | As expected | ✅ Pass | `AT11_reception_checkin.png` |
| AT-12 | **US-12** Doctor applies online | **When** a doctor applies with documents **Then** the application status can be looked up; after the admin approves, the e-mailed set-password link works and the doctor can sign in | Status visible; link works; role DOCTOR | As expected | ✅ Pass | `AT12_doctor_apply_form.png`, `AT12_application_status.png` |
| AT-13 | **US-13** Admin verifies doctors | **Given** an unverified doctor **Then** patient access is denied ("not verified"); **When** the admin verifies them **Then** access works | 403 then 200 | As expected | ✅ Pass | `AT13_admin_doctor_verification.png`, `AT04_doctor_without_consent_denied.png` |
| AT-14 | **US-14** Admin sees who accessed which patient | **Then** the audit log shows user role, patient, action, result, reason and time; filters by patient and by result work; a doctor sees only their own entries, not the whole log | All fields present; filters correct | As expected | ✅ Pass | `AT14_admin_access_history.png` |

## 4. Summary

| | |
|---|---|
| User stories tested | 14 / 14 |
| Acceptance test cases | 15 |
| Passed | **15** |
| Failed | 0 |
| Defects found | 0 in the system. While writing the tests, three of our own test assumptions were wrong and were corrected (the upload reply wraps the file in `document`; medicines are listed under history/timeline rather than records; doctors may read their *own* audit entries, as FR-26 says). These were mistakes in the test, not in the system. |

**Decision:** all 14 user stories meet their acceptance criteria. **The system is accepted** for
the course demo, with the limits below.

## 5. Limits (what these tests do not cover)

- E-mail delivery itself and the real online AI model were replaced during the tests (see section 2).
  Both were checked by hand on the running system separately.
- Tests ran on the local system, not the public deployment.
- Speed, load and security are covered by the non-functional and security testing, not here.

## 6. Files in this folder

```
ACCEPTANCE_TEST_REPORT.md          this report
test_acceptance_user_stories.py    the 15 acceptance tests (copy of full-system/backend/tests/…)
acceptance_evidence.spec.js        Playwright script that took the new screenshots (copy of full-system/frontend/e2e/…)
acceptance_pytest_output.txt       raw pytest result (15 passed)
screenshots/                       20 screenshots, named by test ID
```
