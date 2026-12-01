# DDHT Full System — Architecture

## 1. System overview

```text
FRONTEND  (React 19 + Vite + Tailwind v4, port 5174)
    ↓   fetch / XHR with "Authorization: Bearer <JWT>"  (Vite proxy /api → :8000)
FASTAPI   (app/main.py, one router per feature in app/modules/<feature>/)
    ↓   SQLAlchemy 2 + psycopg 3
POSTGRESQL  (15 tables)
```

```text
DOCUMENT
    ↓  validate (extension, MIME, magic bytes, size, filename)   app/shared/document_processing.py
PYMUPDF
    ↓
TEXT EXTRACTION  → clean_text()
    ↓
CHUNKING  (LangChain RecursiveCharacterTextSplitter, 800 / 120 overlap)
    ↓
EMBEDDINGS  (HF_EMBEDDING_MODEL via HF Inference API, or local "hash")   app/modules/ai/embeddings.py
    ↓
CHROMA  (metadata: patient_id, record_id, document_id, record_type, date, title)   app/modules/ai/vector_store.py
    ↓
AUTHORIZED RETRIEVAL  (AuthorizedPatientContext + where patient_id + PostgreSQL re-check)   app/modules/ai/tools.py
    ↓
SINGLE DDHT AI AGENT  (DDHTAgent)   app/modules/ai/agent.py
    ↓
LLAMA 3.3 70B  (meta-llama/Llama-3.3-70B-Instruct, HF Inference Providers)   app/modules/ai/llm.py
    ↓
ANSWER + SOURCES
```

```text
Doctor
 ↓  JWT authentication (get_current_user: signature, expiry, token_version, active)
Consent Check             (patient_doctor_consent.status = GRANTED; a previous visit is shown but not required)
 ↓  (+ doctor exists, patient exists, role DOCTOR, account active, VERIFIED)
Authorized Patient Context   (AuthorizedPatientContext — cannot be constructed elsewhere)
 ↓
Medical Records / Documents / Timeline / Uploads / RAG / AI
```

## 2. Backend layout

```text
backend/app
├── main.py                 FastAPI app, CORS, exception handlers, /health; includes each module's router
├── core/                   config (env/.env), security (bcrypt, JWT), errors, deps (current user, roles)
├── db/                     engine/session, init_db (schema + fictional seed data)
├── models/                 ORM tables (shared by all modules)
├── schemas/                Pydantic request models
├── shared/                 used by several modules
│   ├── access_control.py   ★ centralized authorization
│   ├── audit.py            audit log writer (independent transaction)
│   ├── storage.py          StorageBackend interface + LocalStorage
│   └── document_processing.py  validation, PyMuPDF extraction, cleaning, chunking
└── modules/                one folder per feature: router.py (API) + its logic
    ├── auth/               sign-in, patient sign-up with emailed code, forgot/reset password
    ├── records/            records, documents + uploads, history, consent, patient data
    ├── appointments/       availability, booking, reschedule (patients up to 6 h before), reception check-in
    ├── booking/            booking chat (intake engine), questionnaire, "Latest from the patient"
    ├── doctors/            doctor applications, council checks, registration documents, emails
    ├── admin/              user management, doctor verification (no clinical access)
    ├── ai/                 LLM providers, embeddings, vector store (RAG), the DDHT agent
    └── decision_support/   risk scores, heart model (logistic regression), labs, medicine safety (optional module)
```

Modules may import `core`, `db`, `models`, `schemas` and `shared`, and each other's service files.

## 3. Database schema (PostgreSQL)

| Table | Key columns / constraints |
|---|---|
| `users` | `id` PK, `email` UNIQUE, `password_hash` (bcrypt), `role` (PATIENT/DOCTOR/ADMIN), `is_active`, `token_version`, timestamps |
| `patients` | `id` PK (P001…), `user_id` FK UNIQUE → users, demographics |
| `doctors` | `id` PK (D001…), `user_id` FK UNIQUE, `license_number` UNIQUE, `hospital_id` FK, `verification_status` |
| `admins` | `id` PK, `user_id` FK UNIQUE, `can_manage_patient_documents` |
| `hospitals` | `id` PK, `name` UNIQUE |
| `doctor_verification` | history of verification decisions, FK doctor, FK reviewer |
| `doctor_patient_relationships` | UNIQUE(doctor_id, patient_id), `first/last_visit_date`, `visit_count` CHECK ≥ 0 — **previous visit** (information) |
| `patient_doctor_consent` | UNIQUE(patient_id, doctor_id), `status` GRANTED/REVOKED, `granted_at`, `revoked_at` — **consent** (decides access) |
| `consent_requests` | FK patient/doctor, `status` PENDING/APPROVED/DECLINED, optional `reason` (≤300), `responded_at`; unique PENDING per pair |
| `record_status` | lookup: ACTIVE, RESTRICTED, ARCHIVED |
| `medical_records` | FK patient/doctor/hospital, `record_type`, `record_date`, `status` FK → record_status, index (patient_id, record_date) |
| `documents` | FK patient/record/uploader, `uploader_role`, `category`, safe `filename`, `storage_path` (key), `mime_type`, `size_bytes`, `sha256`, `document_type`, `processing/extraction/index_status`, `extracted_text`; CHECK medical docs have a patient |
| `diagnoses`, `prescriptions`, `consultations` | FK patient (+doctor, record, hospital) |
| `access_logs` | user, role, email, action, result, patient FK, resource, reason, ip, timestamp (indexed) |

There is **no DELETE endpoint** for medical records; the only lifecycle
operation is a status change (patients: restrict/archive/re-activate;
doctors: archive/re-activate). `RESTRICTED` records are hidden from doctors and
from every AI tool.

## 4. Authentication

- `POST /auth/login` → bcrypt verify (constant-ish time for unknown emails) →
  JWT (HS256, `sub`, `role`, `tv`, `iat`, `exp`) signed with `JWT_SECRET` from env.
- `get_current_user` rejects missing/invalid/expired tokens (401), tokens whose
  `tv` ≠ `users.token_version` (logout / deactivation), and inactive users (403).
- `POST /auth/logout` increments `token_version` → all prior tokens invalid.
- `POST /auth/register` supports PATIENT and DOCTOR (doctor starts PENDING). Admins cannot self-register.

## 5. Authorization

`resolve_patient_context(db, user, patient_id, purpose, request)`:

| Actor | Rule |
|---|---|
| PATIENT | `patient_id` must equal the caller's own patient id (the id in the URL/body is never trusted). |
| DOCTOR | `check_doctor_patient_access`: doctor exists, patient exists, role DOCTOR, active, consent, verified (previous visit reported only). Denial → 403 `{"message": "ACCESS DENIED", "reason": …, "access": {...}}` + `ACCESS_DENIED` log. |
| ADMIN | Not allowed for medical-data purposes (403 + log). Only callers that explicitly pass `allowed_roles=(ADMIN,)` (admin patient-document upload) accept admins. |

### Admin authorization model

Admins are authenticated and role-checked like everyone else; there is no
"if admin then bypass". Admin capabilities:

- user activation/deactivation, doctor verification, visit register, stats, audit log, upload metadata;
- upload **administrative** documents (no patient; never put in the patient vector index);
- upload a **patient** document only with `admins.can_manage_patient_documents = true`
  **and** a justification ≥ 10 characters → logged as `DOCUMENT_UPLOADED` + `ADMIN_OPERATION`;
- **cannot** read patient records, timelines, document contents/files, or use AI (403 + `ACCESS_DENIED`).

## 6. Single-agent AI design

`DDHTAgent(db, ctx, llm_factory)` — refuses to construct without an
authorized **doctor** context. Tools (`Toolbox`) are bound to that context:

| Tool | What it returns |
|---|---|
| `record_retrieval` | consultations, diagnoses, prescriptions, records as numbered context blocks `[S#]` |
| `timeline_retrieval` | chronological events (ordering hints for the summary) |
| `document_retrieval` | Chroma top-k for `patient_id`, re-verified against PostgreSQL |
| `report_comparison` | both documents' extracted text (must belong to the same authorized patient) |
| `source_lookup` | maps `[S#]` citations in the answer to record/document ids, dates, types |

Operations: `summary()`, `ask(question)`, `compare(doc_a, doc_b)`. The LLM
factory is only invoked **after** authorization, so an unauthorized call
returns 403 even when the AI is down, and nothing is sent to the model.

Endpoint order: authenticate → doctor role → patient exists →
consent → authorized context → retrieval → LLM → sources → audit
(`AI_SUMMARY` / `AI_QUERY` / `REPORT_COMPARISON`).

Error mapping: missing token / HF errors → 503 `AI_UNAVAILABLE`; timeout →
`AI_TIMEOUT`; HTTP 429 → `AI_RATE_LIMITED`; embedding failure →
`EMBEDDING_UNAVAILABLE`; Chroma failure → `VECTOR_DB_UNAVAILABLE`.

## 7. Storage

`StorageBackend` (save / read / exists) with `LocalStorage`. Keys look like
`patients/P001/<uuid>.pdf`; keys are regex-validated and resolved paths must
stay inside the base directory. To use S3 / Azure Blob / GCS, implement the
interface and select it via `STORAGE_BACKEND`.

## 8. Audit logging

`shared/audit.audit()` writes in its own session so denied/failed requests are
still recorded. Actions: `LOGIN_SUCCESS`, `LOGIN_FAILURE`, `LOGOUT`,
`USER_REGISTERED`, `ACCESS_GRANTED`, `ACCESS_DENIED`, `CONSENT_GRANTED`,
`CONSENT_REVOKED`, `CONSENT_REQUESTED`, `CONSENT_REQUEST_DECLINED`, `RECORD_VIEWED`, `RECORD_CREATED`, `RECORD_STATUS_CHANGED`,
`DOCUMENT_UPLOADED`, `DOCUMENT_UPLOAD_REJECTED`, `DOCUMENT_VIEWED`, `AI_QUERY`,
`AI_SUMMARY`, `REPORT_COMPARISON`, `DOCTOR_VERIFIED`, `ADMIN_OPERATION`.
Document contents are never logged (AI questions are truncated to 200 chars).
`GET /access-logs`: admins see all; doctors see their own; patients see every
entry about their own data.

## 9. Frontend

```text
frontend/src
├── lib/                 api.js (fetch wrapper, JWT, uploads), format, time, markdown
├── context/             AuthContext, ToastContext
├── hooks/               useApi, useDocumentViewer, useFileUrl, useAIModel
├── components/ui        shared UI: Button, Card, Modal, Table, Tabs, states...
├── components/layout    DashboardLayout, navigation, notification bell
├── features/            one folder per feature (matches backend/app/modules)
│   ├── auth/  records/  appointments/  booking/  ai/
│   ├── doctor-onboarding/
│   └── decision-support/
└── pages/{patient,doctor,admin,reception,appointments}, LoginPage, AccessLogPage   (screens built from features)
```

Routes: `/login`; `/patient/{dashboard,profile,records,timeline,documents,upload,consent,access-log}`;
`/doctor/{dashboard,patients,patients/:id[/history|timeline|records|documents|diagnoses|prescriptions|consultations|upload|ai|compare],access-history}`;
`/admin/{dashboard,users,doctors,doctors/verification,uploads,access-history}`.

The doctor workspace (`PatientWorkspace`) asks the server for the access
decision first and renders **only** the ACCESS DENIED panel (no child routes,
no medical requests) when denied. Each tab's request is independently
authorized by the backend, so a consent revoked mid-session shows ACCESS DENIED
on the next action. Frontend route guards are UX only.
