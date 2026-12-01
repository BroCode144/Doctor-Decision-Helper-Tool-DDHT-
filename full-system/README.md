# DDHT — Full System

The complete DDHT (Doctor Decision Helper Tool) patient-record system: a
**FastAPI + PostgreSQL** backend, a **React + Vite + Tailwind** frontend,
a **PyMuPDF → chunking → embeddings → Chroma** document pipeline, and a
**single DDHT AI agent** backed by **GPT-OSS 120B** (Groq, free tier), with **MedGemma** (Google's medical model)
running locally through Ollama as the automatic backup.

The original frontend-only prototype in the repository root (`../src`) is
untouched in behavior and still runs on its own (`npm run dev` in the repo root,
port 5173). This full system lives entirely under `full-system/`.

All data is **fictional**. This is an academic project, not a clinical system.

---

## Project overview

| Role | Can do |
|---|---|
| **Patient** | Manage profile; view own records, timeline, diagnoses, prescriptions, consultations, documents; upload own documents; grant / revoke doctor consent, allow or decline doctors' access requests; restrict a record to hide it from doctors and the AI (never delete); see who accessed their data. |
| **Doctor** | Search patients (identity only); open a patient only with the **patient's consent** (a previous visit is not required), or ask for it with *Request access*; view history, timeline, records, documents, diagnoses, prescriptions, consultations; upload documents for authorized patients; AI history summary, Q&A with sources, report comparison; own access history. |
| **Admin** | Dashboard statistics; user management (activate/deactivate); doctor verification; record doctor–patient visits; upload administrative documents (and patient documents only with explicit permission + justification); full audit log. **No bypass to patient medical data.** |

### The core rule (enforced in the backend)

```text
PATIENT_AUTHORIZATION = TRUE  (doctor verified and active)   →  ACCESS GRANTED
anything else                                                →  ACCESS DENIED (403 + reason)
```

Changed on 12 Nov 2026: a previous visit is no longer required, so a patient can share their records with a new
doctor (e.g. a referral or second opinion). The previous visit is still recorded and shown for information.
A doctor without access can **request access**: the patient gets a notification (no medical details, not even the
doctor's note) and allows or declines it on their *Doctor access* page. One open request per doctor and patient;
after a decline the doctor can ask again after 7 days. Every step is audit-logged (`CONSENT_REQUESTED`,
`CONSENT_GRANTED`, `CONSENT_REQUEST_DECLINED`). Code: `backend/app/modules/records/consent.py`, migration `0005`.

Implemented once in `backend/app/shared/access_control.py`
(`check_doctor_patient_access`, `resolve_patient_context`) and reused for
profile, records, documents, diagnoses, prescriptions, consultations,
timeline, uploads, AI summary, AI Q&A, report comparison and RAG retrieval.
The doctor must also be **verified** by an admin (stricter, never looser).

## Architecture

```text
React (Vite, Tailwind)  ──/api proxy──▶  FastAPI  ──▶  PostgreSQL
                                           │
                                           ├──▶ Local file storage (pluggable)
                                           ├──▶ PyMuPDF → chunks → embeddings → Chroma
                                           └──▶ Single DDHT AI agent → Llama 3.3 70B (HF)
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full design, and
[IMPLEMENTATION_CHECKLIST.md](IMPLEMENTATION_CHECKLIST.md) for the verified
requirements list.

## Prerequisites

- Python **3.12** (chromadb is not yet reliable on 3.13+)
- Node.js **20+** and npm
- PostgreSQL **14+** (tested with PostgreSQL 18)

## PostgreSQL setup

```bash
# macOS (Homebrew)
brew install postgresql@18
brew services start postgresql@18

createdb ddht        # application database
createdb ddht_test   # used only by pytest (dropped/recreated per test)
```

## Environment variables

Copy `backend/.env.example` to `backend/.env` and fill it in. **Never commit
`.env`** (it is git-ignored).

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | e.g. `postgresql+psycopg://USER@localhost:5432/ddht` |
| `JWT_SECRET` | ≥ 32 random chars — `python -c "import secrets; print(secrets.token_urlsafe(48))"` |
| `JWT_EXPIRE_MINUTES` | Token lifetime (default 120) |
| `CORS_ORIGINS` | Allowed frontend origins (default `http://localhost:5174`) |
| `STORAGE_BACKEND`, `UPLOAD_DIR`, `MAX_UPLOAD_MB` | Document storage |
| `HF_TOKEN` | Hugging Face token — **backend only**, never exposed to the frontend |
| `LLM_PROVIDER`, `LLM_FALLBACKS` | `groq` (GPT-OSS 120B, needs a free `GROQ_API_KEY`) then `ollama` (MedGemma on this computer) |
| `OLLAMA_MODEL`, `OLLAMA_BASE_URL` | `medgemma1.5:4b`, `http://localhost:11434/v1` |
| `HF_MODEL` | `google/medgemma-27b-text-it` (hosted, not free; optional) |
| `EMBEDDING_PROVIDER` | `ollama` (default: all-MiniLM-L6-v2 on this computer), `huggingface` (needs `HF_TOKEN` and credit) or `hash` (offline lexical embeddings) |
| `OLLAMA_EMBEDDING_MODEL`, `OLLAMA_NUM_CTX` | `all-minilm`; context window per AI request (default 16384 tokens) |
| `HF_EMBEDDING_MODEL` | Embedding model for the `huggingface` provider, default `sentence-transformers/all-MiniLM-L6-v2` |
| `CHROMA_DIR`, `RAG_TOP_K`, `RAG_MAX_DISTANCE` | Vector store / retrieval tuning |

The frontend has no secrets. `frontend/.env.example` only sets the dev-proxy
target (`VITE_BACKEND_URL`).

## Backend installation & database setup

```bash
cd full-system/backend
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env            # then edit DATABASE_URL / JWT_SECRET / HF_TOKEN
.venv/bin/python -m app.db.init_db --reset   # create 15 tables + seed fictional data
```

`init_db --reset` drops and recreates all tables, wipes stored uploads and the
Chroma collection, then seeds users, the access matrix, records, and seven
generated PDFs that go through the **real** upload pipeline (so RAG has data).
Without `--reset` it only creates missing tables and seeds an empty database.

> If you switch `EMBEDDING_PROVIDER`, rebuild document search so stored documents are embedded with the new
> model: `.venv/bin/python -m app.modules.ai.reindex` (keeps all data), or `init_db --reset` (wipes and re-seeds).

## Running the backend

```bash
cd full-system/backend
.venv/bin/uvicorn app.main:app --port 8000
# health: curl http://localhost:8000/health    API docs: http://localhost:8000/docs
```

## Frontend installation & running

```bash
cd full-system/frontend
npm install
npm run dev        # http://localhost:5174 (proxies /api → http://localhost:8000)
npm run build      # production build
npm run lint       # oxlint, zero warnings allowed
```

## Sharing it: public link or same Wi-Fi

```bash
cd full-system
./start.sh               # starts everything and prints a PUBLIC https link (free Cloudflare quick tunnel)
./start.sh --no-tunnel   # same, but only for this Wi-Fi / this laptop
./stop.sh                # stops the API, web server, tunnel and keep-awake helper (data is kept)
```

- **Public link** (`https://<random-words>.trycloudflare.com`): works from any network, including mobile data.
  It is also saved in `logs/public-url.txt`. It changes every time you run `./start.sh`.
- **Same Wi-Fi link** (`http://10.x.x.x:5174`): only if the network allows device-to-device traffic
  (many college networks block this; use the public link instead).
- Everything (PostgreSQL, vector store, uploaded files, API) stays on this laptop. Only the web app is
  exposed; the API (port 8000) and PostgreSQL are private.
- Keep the laptop on, plugged in, lid open (locking the screen is fine). The script keeps it awake.
  After a shutdown/restart just run `./start.sh` again; no data is lost.
- Anyone with the public link can open the app, and the demo logins are shown on the login page.
  Use fictional data only. Repeated wrong passwords for an account are blocked for 15 minutes.
- `start-lan.sh` / `stop-lan.sh` are kept as aliases. Logs: `full-system/logs/`.

## Choosing the AI provider

Set in `backend/.env`, then restart the backend. Check any change with
`cd backend && .venv/bin/python -m app.modules.ai.check` (lists the models your key can use and runs a test question).

The AI uses **GPT-OSS 120B on Groq** (free API key from https://console.groq.com/keys). When a model is busy, out
of quota or offline, the next one answers automatically (all free, all tested on 12 Nov 2026):

1. Groq GPT-OSS 120B (main): most accurate in every test
2. Groq GPT-OSS 20B: also perfect on both tests; its own Groq limit
3. Google Gemini 2.5 Flash (`GEMINI_API_KEY`): a different company, so it works when Groq is down
4. **MedGemma 1.5 4B on this computer**: free, private, works offline; slower and less accurate. Chosen over
   Med42 8B, which scored lower on symptoms (14/16 vs 16/16) and added medical advice.

`LLM_FALLBACKS=groq:openai/gpt-oss-20b,gemini,ollama`. Entries without a key are skipped.
Groq Qwen 3.8 27B was accurate but hit its free limit on most requests, OpenRouter's free models answered only
0-6 of 10 cases (shared pool, rate limits), and Hugging Face needs paid credit, so none of them is in the chain. Each answer shows which model wrote it.

Setting up the MedGemma backup ([Ollama](https://ollama.com/download)):

1. Install Ollama (https://ollama.com/download, or `brew install ollama && brew services start ollama`).
2. `ollama pull medgemma1.5:4b` (about 3.3 GB; MedGemma 4B fits in 16 GB of RAM, 27B does not).
3. `ollama pull all-minilm` (46 MB; the embedding model for document search, always local).
4. In `backend/.env`: `LLM_PROVIDER=groq`, `LLM_FALLBACKS=ollama`, `EMBEDDING_PROVIDER=ollama`; run
   `.venv/bin/python -m app.modules.ai.reindex` once, and restart the backend.

With Groq the question and the selected records go to Groq, so use fictional data only. Set `LLM_PROVIDER=ollama`
and `LLM_FALLBACKS=` to keep everything on this computer. If no model is reachable, the AI endpoints answer
"AI service is currently unavailable" and the rest of the app keeps working.

Why this order: tests on 12 Nov 2026 (Apple M5, 16 GB) with the same questions on the demo patient:
- MedGemma 1.5 writes hidden reasoning before each answer; the app removes it and shows only the answer.
  Answers take about 10-60 s, a full history summary about 100 s.
- Ollama's OpenAI-style API is limited to a 4096-token window and silently cut off longer prompts, so the
  app uses Ollama's own chat API with `OLLAMA_NUM_CTX` (16384) tokens.
- Accuracy is below a large hosted model: on the same questions GPT-OSS 120B (Groq) was right every time,
  while MedGemma 4B sometimes misread a trend (blood pressure falling reported as rising), added "HIGH"
  flags the report did not have, repeated sections, and left out `[S#]` citations. Answers keep their source
  list, but always check them against the records.
- The original `medgemma:4b` (no reasoning step) is faster but answered "not enough information" to most
  questions once report text was included, so `medgemma1.5:4b` is the backup.

Other providers stay available as options or fallbacks (`LLM_FALLBACKS`):

| `LLM_PROVIDER` | Key | Default model | Free usage (check the provider's site; limits change) |
|---|---|---|---|
| `groq` (current) | `GROQ_API_KEY` | `openai/gpt-oss-120b` | Free tier; ~8K tokens/minute, i.e. about 2-3 AI requests per minute |
| `ollama` (current backup) | none | `medgemma1.5:4b` | Free, local, private; speed depends on the computer |
| `cerebras` | `CEREBRAS_API_KEY` | `gpt-oss-120b` | Free tier, about 1M tokens/day (the most generous) |
| `huggingface` | `HF_TOKEN` | `google/medgemma-27b-text-it` | Not free: enable the `featherless-ai` provider in Hugging Face settings; small monthly credit, then paid |
| `deepseek` | `DEEPSEEK_API_KEY` | `deepseek-chat` | Sign-up credit for 30 days, then paid (cheap) |
| `openrouter` | `OPENROUTER_API_KEY` | set `OPENROUTER_MODEL` to a `:free` model | ~50 requests/day free |
| `gemini` | `GEMINI_API_KEY` (https://aistudio.google.com/apikey) | `gemini-2.5-flash` | Free tier with per-minute and per-day limits; Google may use free-tier data to improve its products, so fictional data only |

- `LLM_FALLBACKS` lists backups used automatically when the main model is rate-limited, out of credit or down.
  Entries are `provider` or `provider:model`, e.g. `LLM_FALLBACKS=ollama,openrouter`. Default: `ollama`.
  Cloud providers receive the question and its context.
- On a short per-minute limit the app waits (up to `LLM_MAX_RATE_LIMIT_WAIT` = 30 s) and retries instead of
  showing an error.
- Document embeddings are set separately (`EMBEDDING_PROVIDER`, local `all-minilm` by default). If document search is
  unavailable, the AI still answers from the structured records and shows a notice.

## Demo accounts (local demo only — passwords are bcrypt-hashed in the DB)

| Role | Email | Password | Identity |
|---|---|---|---|
| Doctor | `doctor@ddht.demo` | `doctor123` | D001 Dr. Raj Mehta (verified) |
| Patient | `patient@ddht.demo` | `patient123` | P001 Rahul Sharma |
| Admin | `admin@ddht.demo` | `admin123` | A001 Meera Joshi (may manage patient documents) |
| Reception | `reception@ddht.demo` | `reception123` | Pooja Nair (check-in only; no medical records) |

Additional fictional accounts: `anjali@ddht.demo` / `doctor123` (D002 Dr. Anjali Shah),
`vikram@ddht.demo` / `doctor123` (D003 Dr. Vikram Patel — **pending verification**),
`priya@ddht.demo` / `patient123` (P002 Priya Shah), `aman@ddht.demo` / `patient123`
(P003 Aman Patel), `records.admin@ddht.demo` / `admin123` (A002 — **no** patient-document permission).

Seeded access matrix for Dr. Raj Mehta (D001):

| Patient | Previous visit | Consent | Result |
|---|---|---|---|
| P001 Rahul Sharma | YES | YES | **ACCESS GRANTED** |
| P002 Priya Shah | YES | NO (revoked) | ACCESS DENIED — "Patient has not authorized this doctor." |
| P003 Aman Patel | NO | YES | **ACCESS GRANTED** (consent alone is enough) |

Dr. Anjali Shah (D002) has no consent from P003, so she sees ACCESS DENIED and a *Request access* button there.

## Upload workflow

1. **Patient** → *Upload Document*: file is always attached to the patient's own record.
2. **Doctor** → patient workspace → *Upload*: server re-checks the patient's consent; otherwise 403 + `DOCUMENT_UPLOAD_REJECTED` audit entry.
3. **Admin** → *Uploads*: *Administrative* documents (no patient), or *Patient medical* documents only with the `can_manage_patient_documents` permission **and** a written justification (logged as `ADMIN_OPERATION`).

Server-side: extension + MIME + magic-byte validation, 10 MB limit, safe
server-generated filenames (`uuid.pdf`), no user-controlled paths, storage via a
pluggable backend. PDFs: PyMuPDF text extraction → cleaning → chunking
(LangChain `RecursiveCharacterTextSplitter`) → embeddings → Chroma with
`patient_id / record_id / document_id / record_type / date` metadata.
Corrupt or encrypted PDFs are rejected with a clear message; empty and
scanned (image-only) PDFs are stored with a warning; PNG/JPEG are stored but
not text-indexed (no OCR).

## Online consultations — phase 1: booking, availability, notifications

- **Patients:** Appointments → Book appointment → choose a verified doctor → choose a free time (shown in your own
  time zone) → optional reason → *Request appointment*. Bookable up to `BOOKING_WINDOW_DAYS` (30) ahead.
  Patients can cancel or reschedule any time before the start.
- **Doctors:** *Availability* — weekly hours in your time zone, split into appointments of the length you choose,
  plus days off. *Appointments* — confirm, reschedule or decline requests; cancel or move confirmed ones.
- Status flow: `REQUESTED` → `CONFIRMED` (or `CANCELLED`); rescheduling marks the old one `RESCHEDULED` and creates a
  linked new one (`REQUESTED` if the patient moved it, `CONFIRMED` if the doctor did). `IN_PROGRESS`, `COMPLETED`,
  `NO_SHOW` arrive with video calls (phase 2).
- **Double booking** is impossible: PostgreSQL exclusion constraints (extension `btree_gist`) reject overlapping
  active appointments for the same doctor or the same patient, even under simultaneous requests.
- **Booking is not a visit** and gives the doctor **no** access to existing records; the doctor sees only the
  patient's name, ID, gender and the reason they typed. Admins see appointments without the reason.
- **In-app notifications** (bell in the header) for requests, confirmations, reschedules and cancellations. They
  contain no clinical details, only a title and a link into the portal.
- All times are stored and returned in UTC and displayed in each viewer's time zone.
- API: `GET /doctors`, `GET /doctors/{id}/availability`, `GET|PUT /doctors/me/availability`,
  `POST|DELETE /doctors/me/time-off`, `POST|GET /appointments`, `GET|PATCH /appointments/{id}`,
  `POST /appointments/{id}/cancel`, `GET /notifications`, `POST /notifications/{id}/read`, `POST /notifications/read-all`.

## After an appointment: completed or missed

Video calls (LiveKit) were removed on 1 Nov 2026 (migration `0004` drops the `video_sessions` table; a database backup was
taken first in `backend/storage/backups/`). Appointments are booked and confirmed as before. After the start time the
assigned doctor marks each one **Completed** (records a previous visit, audited as `CONSULTATION_COMPLETED` and
`VISIT_RECORDED`) or **No-show** (no visit). Record access still needs the patient's own consent.
Endpoints: `POST /appointments/{id}/complete`, `POST /appointments/{id}/no-show`.

## Check-in, symptoms, allergies and local diseases (added 13 Nov 2026)

Who enters what:

| Who | Where | What |
|---|---|---|
| Patient | *Book an appointment* | The problem in their own words; optional "Allow this doctor to see my health records" (grants consent; unticked by default) |
| Patient | *Allergies & history* | Allergies (with reaction), past surgeries, long-term conditions, family history; an explicit "No known allergies" button, because an empty list is not the same as none |
| Reception / nurse (new role `RECEPTION`) | *Today's check-in* | The patient's words, duration, severity, a warning-sign checklist and measured vitals (BP, pulse, temperature, SpO2, weight, height) |
| Doctor | Appointment card and Decision support | Sees the visit's symptoms and vitals (each labelled with who wrote it and when) and adds **Additional symptoms**; never edits someone else's entry |
| Admin | *Local diseases* | Which diseases are common in a city in certain months, with the source (e.g. IDSP outbreak reports). Demo entries for Mumbai/Ahmedabad are examples, not real data |

Rules:
- Reception sees only today's appointments (name, time, doctor) and its own entries: never records, earlier visits, the
  booking reason or AI. This is enforced for every request in `get_current_user` (an allow-list of reception paths).
- A warning sign or a dangerous vital (SpO2 < 90, systolic < 90 or ≥ 180, pulse > 130 or < 40, temperature ≥ 40 °C)
  tells reception to get the doctor now and notifies the doctor (no clinical details in the notification).
- The appointment's doctor always sees that visit's symptoms and vitals, even without record consent (the patient
  booked them). Everything else, including health history, still needs consent.
- The doctor's patient page shows allergies (red), "no known allergies" (green) or "allergies not recorded: ask the
  patient" (amber), and past surgeries, on every tab.
- With Decision Support, vitals up to 90 days old pre-fill blood pressure, labelled with their source.

With the optional Decision Support module (probability-pipeline branch), its tab runs top to bottom: 1. symptoms (+ Additional symptoms), 2. values still needed (only what the
record does not hold), 3. **Check possible conditions**: measured results from the tested models/formulas, then
"Other conditions to consider" from the AI, built only from short numbered facts (symptoms, vitals, history, model
results, report passages, diseases common in the doctor's city this month). Each suggestion is ranked "fits better" or
"possible" (never a percentage) and lists the facts it used. Answers are checked automatically (valid citations, no
percentages, no treatment or test advice, no invented numbers); a failing answer is not shown.

Code: `app/modules/booking/intake.py`, `app/modules/records/history.py`, `app/modules/booking/router.py`, migration `0006` (Decision Support module: `app/modules/decision_support/conditions.py`); frontend `pages/reception/`, `features/booking/IntakeParts.jsx`, `features/records/HealthBackground.jsx`,
`features/appointments/VisitIntake.jsx`, `pages/admin/AdminLocalDiseases.jsx` (Decision Support module: `features/decision-support/SymptomsPanel.jsx`
and `ConditionsPanel.jsx`). Tests: `tests/test_intake.py` and the conditions tests in `tests/test_decision_support.py`.

## Decision support (optional module)

A "Decision support" tab inside each patient's workspace, for doctors who already pass the consent check. It
gathers what the record already holds and adds published formulas. It is **not** a diagnosis or treatment tool, and the
LLM never produces a number.

| Section | Where the numbers come from |
|---|---|
| **Key findings and trends** | Lab values read from each report's text by regular expressions (two layouts supported). "High/low" is only what the report itself flags or what its own printed reference range says; no range is ever invented. Each value links to its document. Records the patient restricted are excluded. |
| **10-year heart attack / stroke risk** | 2013 ACC/AHA Pooled Cohort Equations (Goff et al., Circulation 2014), ages 40-79. Checked against the guideline's reference cases (2.1%, 3.0%, 5.4%, 6.1%; the published constants are rounded, tolerance +/-0.15). |
| **Kidney function (eGFR)** | CKD-EPI 2021 creatinine equation (Inker et al., NEJM 2021), constants as published by the National Kidney Foundation. |
| **Liver fibrosis index (FIB-4)** | Sterling 2006; age-65+ cut-off from McPherson 2017. |
| **Anaemia check** | WHO 2011 haemoglobin thresholds (adults, sea level). |
| **Blood sugar status** | ADA diagnostic ranges for HbA1c and fasting glucose (a range, not a diagnosis). |
| **Medication safety** | Duplicate therapy plus a short curated list of well-established interactions from drug labels (26 rules, each cited). Unknown medicines are listed as "not checked"; allergies and renal/hepatic dosing are not covered. Doctors can also check a *proposed* medicine. |
| **Short written summary** | Optional LLM paragraph written only from the numbered facts above. It is checked afterwards: any number not in the facts, missing/unknown citation or advice wording replaces it with the plain list of facts (one corrective retry first). |

**Inputs the record does not hold** (smoking, risk-equation group, creatinine when no report has one, blood pressure when no
note has it) are asked for on the page. Nothing is guessed, and what the doctor types is not stored. A score that cannot be
calculated says exactly what is missing.

**Switching it off or removing it**
- Off: set `DECISION_SUPPORT_ENABLED=false` in `backend/.env` and restart. The API routes are not mounted and the tab disappears.
- Remove completely: delete `backend/app/modules/decision_support/`, `backend/tests/test_decision_support.py`, `frontend/src/features/decision-support/`,
  the `DECISION_SUPPORT_ENABLED` setting in `app/core/config.py`, the 4-line block in `app/main.py`, and the import, `<Route path="decision" ...>` in
  `frontend/src/App.jsx` and the 3 lines mentioning `decision-support` in `frontend/src/pages/doctor/PatientWorkspace.jsx`. A test
  (`test_nothing_outside_the_module_depends_on_it`) guards that nothing else depends on it. No database migration is involved.
- Audit: `DECISION_SUPPORT_VIEWED` and `DECISION_SUPPORT_EXPLAINED`.

Not included on purpose: the NIH drug-interaction API (reportedly discontinued), DDInter (licence unverified), KFRE (needs a urine albumin result the
app does not store and no clean primary source for its constants was available), the ADA questionnaire score (inputs are not recorded), image or ECG models,
and PREVENT risk equations (the Pooled Cohort Equations are known to overestimate risk in some populations; a clinic should choose).

## Database migrations (Alembic)

The schema is managed with Alembic (`backend/alembic/`). `python -m app.db.init_db` applies all migrations before
seeding, so it is still the one command to set up a database.

```bash
cd full-system/backend
.venv/bin/alembic upgrade head                       # apply new migrations to your database
.venv/bin/alembic current                            # show the database's version
.venv/bin/alembic revision --autogenerate -m "..."   # after changing app/models
```

Migration `0001` is a baseline of the original 15 tables; databases created before Alembic was added were marked as
already at `0001` (`alembic stamp 0001`). Migration `0002` adds the phase-1 tables. A test builds a fresh database from
the migrations and checks it matches the models exactly.

## Deleting a mistaken upload

Medical records are never deleted in normal use (patients can Restrict them). The only exception is
undoing an upload:

- **The uploader** (patient or doctor) can delete their **own** upload within `UPLOAD_UNDO_DAYS` (default 7 days),
  e.g. a wrong file or someone else's report. A doctor must still have access to the patient (consent).
- **An administrator** can delete any upload at any time, with a written reason.
- Deleting removes the stored file, its extracted text and its AI search vectors, plus the record if that record
  only existed because of the upload. The audit log keeps a `DOCUMENT_DELETED` entry (title, file name, who, when,
  reason), never the content.
- API: `DELETE /documents/{id}` (admins add `?reason=...`). In the UI: the **Delete** button on Medical Records,
  Documents, the doctor's Documents tab and the admin Uploads page. It only appears when you are allowed to use it.

## AI configuration

- One agent: `backend/app/modules/ai/agent.py` (`DDHTAgent`) with tools in `app/modules/ai/tools.py`:
  record retrieval, document retrieval (RAG), timeline retrieval, report comparison, source lookup.
- Model: GPT-OSS 120B on Groq, with MedGemma 1.5 4B (`OLLAMA_MODEL=medgemma1.5:4b`, Ollama's local chat API) as
  the automatic backup (see "Choosing the AI provider"). Hosted MedGemma 27B (`HF_MODEL`) is optional.
- If the model is not reachable the AI endpoints return **503 "AI service is currently unavailable."**;
  everything else (records, timeline, uploads, RAG indexing with `hash` embeddings) works.
- Safety: the system prompt forbids diagnosis/treatment/prescribing, requires `[S#]`
  citations, and `DOCUMENTED` vs `INFERRED / NOT AVAILABLE` labels. Treatment /
  prescribing questions are refused before the model is called. Missing information →
  "The available patient records do not contain sufficient information to answer this question."

## RAG configuration

- `EMBEDDING_PROVIDER=ollama` (default): semantic all-MiniLM-L6-v2 embeddings on this computer (`ollama pull all-minilm`).
- `EMBEDDING_PROVIDER=huggingface` + `HF_EMBEDDING_MODEL`: the same model through Hugging Face (needs credit).
- `EMBEDDING_PROVIDER=hash`: fully offline, deterministic lexical embeddings (used by the tests).
- After changing the provider, run `.venv/bin/python -m app.modules.ai.reindex` (each provider has its own collection).
- Retrieval requires an `AuthorizedPatientContext` (only created after the access check),
  filters Chroma by `patient_id`, and re-verifies every hit against PostgreSQL
  (ownership + record not `RESTRICTED`) before it can enter the prompt.

## Testing

```bash
cd full-system/backend
.venv/bin/pytest            # uses the ddht_test database, temp storage and a temp Chroma dir
```

174 tests (172 offline + 2 live Hugging Face) cover authentication, JWT, roles, every access-control case, consent
grant/revoke, isolation, all upload paths, PDF extraction / corrupt / empty /
scanned / spoofed / oversized / path traversal, record preservation, admin
authorization, verification, audit logs, AI authorization, RAG isolation,
source attribution, insufficient-information handling, safety refusals,
report comparison, appointments, the AI providers (including local MedGemma) and database constraints.
Two live Hugging Face tests run
only when `HF_TOKEN` is exported in the shell.

The LLM is replaced by a recording fake in tests so the suite can assert that
**no unauthorized patient data ever reaches the model context**.

## Limitations

- When Groq is unavailable the backup is a 4B model on a laptop: slower and less accurate (see
  "Choosing the AI provider"). Every answer lists its sources and the model that wrote it.
- The 2 live Hugging Face tests are skipped automatically when `HF_TOKEN` is not exported.
- No OCR: scanned PDFs and images are stored but not searchable by the AI.
- Login has no rate limiting / lockout; JWTs are stored in `sessionStorage`.
- Document processing is synchronous within the upload request (fine for ≤10 MB demo files).
- The `hash` embedding provider is lexical, not semantic; use `ollama` (default) for real semantic search.

### Doctors apply and are approved by the admin (added 14 Nov 2026, migration 0011)
Doctors can no longer create an account themselves (`/auth/register` with role DOCTOR returns `DOCTORS_MUST_APPLY`;
the Register tab shows "Doctor? Apply here"). Existing doctors stay verified. The flow:
1. **Apply** at `/doctor/apply` (public): name, email, specialization, qualification, medical council (NMC or a state
   council), registration number and year, optional hospital, plus documents: council **registration certificate**,
   **MBBS degree**, **photo ID** (masked Aadhaar, PAN or passport), **PG degree** if they tick "specialist", optional
   **hospital letter**. PDF/PNG/JPEG, 10 MB each. They get a reference (DR-XXXXXXXX) and a "received" email.
2. **Automatic check** (background, `app/modules/doctors/doctor_documents.py`): text PDFs are read on the server; photos and
   scans of *certificates* are *read* by **Groq** (`DOCTOR_DOC_READER=qwen/qwen3.8-27b`, with its own key
   `DOCTOR_DOC_GROQ_API_KEY` from a separate Groq account, never `GROQ_API_KEY`), ~1 s a
   page, free tier ~8,000 tokens/min so a big application may wait up to a minute). **Photo IDs are never sent to
   Groq**; if they aren't a text PDF the admin checks them by eye. (A local Qwen2.5-VL 7B was tried first and dropped:
   too much RAM.) Rules then decide: right kind of document, name matches, registration number / council / year on the
   certificate match what was typed, degree year before registration year, number not already used by another doctor
   or application. A wrong kind of file or a full 12-digit Aadhaar sends it straight back to the doctor (NEEDS_INFO,
   email with a 7-day upload link at `/doctor/reupload`). Otherwise it waits for the admin (UNDER_REVIEW).
3. **Admin** > *Doctor applications*: the checklist (ok / to look at / failed / not read), each file, an
   **Open NMC register** button with the number to copy (the real check; the automatic one cannot catch a good forgery),
   then **Approve**, **Ask for more** (pick documents + message) or **Reject** (reason is emailed).
4. **Approve** creates the User + verified Doctor, deletes the photo ID file, and emails a one-time **set-password
   link** (`/set-password`, valid 48 hours, works once; only a hash is stored and the token sits after `#` so it never
   reaches server logs). Expired → "Send a new link" on that page. Then the doctor signs in normally.
Status page for doctors: `/doctor/application-status` (reference + email). Emails carry no documents or passwords.
**Email:** same Gmail settings as above (`SMTP_USER`, `SMTP_PASSWORD`). Without them each email is saved as a text file
in `backend/storage/outbox/` so the demo still works. Links in emails use the address the admin is using; otherwise
`PUBLIC_APP_URL` (default `http://localhost:5174`; set it to the Cloudflare link for demos).
Code: `app/models/doctor_onboarding.py`, `app/modules/doctors/{doctor_onboarding,doctor_documents,doctor_mail,councils}.py`,
`app/modules/doctors/router.py`, `frontend/src/features/doctor-onboarding/`. Tests: `tests/test_doctor_applications.py`.
`DOCTOR_DOC_READER=` (empty) or no `DOCTOR_DOC_GROQ_API_KEY` turns the reader off (images then show "not read" and the admin
checks them by eye). Tests: `tests/test_doctor_doc_reader.py` (photo IDs never sent, retry on rate limit).

### Patients confirm their email at sign-up (added 14 Nov 2026, migration 0010)
A new patient account gets a 6-digit code by email and cannot sign in until it is typed in (doctors are checked by
the admin instead; accounts that existed before 0010, including the demo ones, count as confirmed). Codes last 10
minutes, 5 wrong tries cancel a code, a new one can be sent after 60 seconds (at most 5 an hour), and only a keyed
hash is stored. The email contains the code only. Nothing tells an outsider whether an email has an account.
Code: `app/modules/auth/email_verification.py`, endpoints `POST /auth/verify-email` and `POST /auth/resend-code`.
**Email setup (Gmail, free):** put `SMTP_USER` (the Gmail address) and `SMTP_PASSWORD` (a Google *app password*) in
`backend/.env` and restart the backend. Without them the code is written to the backend log instead.

### Where the patient lives and recent travel (added 14 Nov 2026, migration 0009)
Booking step 3 has a "Where you live" card: the patient's city (required, from a list in `app/modules/booking/cities.py`,
55 Indian cities with approximate coordinates typed in by hand, no API), "travelled in the last 3 weeks?" and, if yes,
where. **"Use my location"** is optional: the phone's GPS position is compared with the list *in the browser* and only
the nearest city name (within 75 km) is filled in; coordinates are never sent or stored. It needs a secure page (the
https Cloudflare link or localhost; not the plain `http://<wifi-ip>` address). Decision Support's seasonal-disease facts
now come from the patient's city, the travel city (bookings under 30 days old) and the hospital's city, each labelled
with why, and the badge names the city ("Seasonal in Pune"). The disease patterns themselves are still the example
rows in Admin > Local diseases; real data has to be entered there (e.g. from IDSP reports). Names must match the list.

### Booking questions (added 13 Nov 2026, migration 0007)
Booking now has 3 steps: doctor → time → **"Tell the doctor about your problem"** (`/patient/appointments/book/details`).
Every question is required (server-checked, `app/modules/booking/questionnaire.py`): symptoms in the patient's words, how long,
how bad (not asked for a check-up), warning signs (or "None of these"; any ticked shows "call 108" and alerts the doctor
without details), smoking, diabetes they were told about, BP medicine, chest pain in the last month (+ 3 plain follow-ups),
pregnancy (female profile only), sex (only if the profile has none). "Not sure" is allowed where a patient may not know.
**Never asked to the patient:** chest-pain type, ECG, creatinine, cholesterol, fasting sugar, exercise-test results, BP
number, risk-equation group. These come from reports, check-in or the doctor. Chest-pain type is *worked out* from the
three follow-ups (Diamond-Forrester rule) and marked "check with the patient"; the doctor's entry always wins.
The answers show with the visit, in Decision Support step 1, fill the risk models, and go to the AI as a P fact.

### Patients can upload medical files only (added 13 Nov 2026, migration 0008)
`app/modules/records/medical_check.py`, for PATIENT uploads (doctors/admins are trusted). After the existing type checks
(PDF/PNG/JPEG, real file signature, size): **rules decide, no LLM** (test names, lab units, Rx, diagnosis, doctor/hospital
headers vs CV, bank statement, ticket, restaurant bill...). For photos and scanned PDFs the **local** MedGemma 1.5 only
*reads* the text (2-20 s, nothing leaves the computer); asked to decide by itself it called a train ticket medical, so it
doesn't decide. Its reading is not stored (a small model can misread numbers). Clearly non-medical → refused with the
reason. Unsure (X-ray image with no text, blurry photo, Ollama not running) → accepted with an amber
"Not confirmed as medical" label. Turn the reader off with `MEDICAL_CHECK_READER=` (empty).
