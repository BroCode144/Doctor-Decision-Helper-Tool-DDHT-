<div align="center">

# DDHT · Doctor Decision Helper Tool

**Patient-controlled medical records, a record-grounded AI assistant, and measured decision support for doctors.**

IT314 Software Engineering · Autumn 2026 · Group project led by **Sriram Abbaraju**

![React](https://img.shields.io/badge/React_19-20232a?logo=react&logoColor=61DAFB)
![Vite](https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_4-0F172A?logo=tailwindcss&logoColor=38BDF8)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Tests](https://img.shields.io/badge/tests-610_passing-c81e2e)
![Coverage](https://img.shields.io/badge/coverage-98%25-c81e2e)

<img src="docs/readme/sign-in.jpg" alt="DDHT sign-in page" width="900">

</div>

> [!NOTE]
> Academic project. Every patient, doctor and record in this repository is **fictional**. DDHT is not a medical device and must not be used for real clinical decisions.

---

## Contents

- [Why DDHT](#why-ddht)
- [What it does](#what-it-does)
- [Screenshots](#screenshots)
- [How it works](#how-it-works)
- [The access rule](#the-access-rule)
- [Tech stack](#tech-stack)
- [Run it locally](#run-it-locally)
- [Repository layout](#repository-layout)
- [How we built it: sprints](#how-we-built-it-sprints)
- [Team](#team)
- [Sprint 1 prototype](#sprint-1-prototype)

---

## Why DDHT

A patient's history is usually scattered across hospitals, paper reports and phone photos. A doctor seeing them for the
first time has minutes to understand it. DDHT puts the record in one place, **lets the patient decide who may see it**,
and gives the doctor tools that read the record for them, without ever making the decision for them.

## What it does

| For | Features |
|---|---|
| 🧑 **Patients** | Sign up with email verification · book a visit through a short chat with health questions · upload reports (checked automatically) · records, medicines, test reports and timeline · grant, revoke or answer doctors' consent requests · see who viewed their data |
| 🩺 **Doctors** | Apply online and get verified · patient workspace with the patient's latest answers shown first · **AI assistant**: history summary, questions and report comparison, every statement linked to its source · **Decision support**: lab trends, published risk scores, a measured heart model, medicine-safety checks · availability and appointments |
| 🛎️ **Reception** | Confirm or reschedule visits · check patients in and record vitals and symptoms |
| 🛡️ **Admins** | Review doctor applications · manage users · full audit log of every access, AI query and consent change · seasonal local diseases per city |

**Safety by design**

- The AI only sees the authorized patient's own records and cites them; it **refuses to diagnose or prescribe**.
- Numbers in decision support come from published formulas and a measured model, **never from the language model**.
- Admins run the system but **cannot read medical records**. Dark mode for every role.

## Screenshots

| Patient home | Doctor workspace |
|---|---|
| <img src="docs/readme/patient-home.jpg" alt="Patient home"> | <img src="docs/readme/doctor-workspace.jpg" alt="Doctor workspace"> |
| **AI history summary with sources** | **Decision support** |
| <img src="docs/readme/doctor-ai-summary.jpg" alt="AI summary"> | <img src="docs/readme/decision-support.jpg" alt="Decision support"> |
| **Patient controls doctor access** | **Admin console** |
| <img src="docs/readme/patient-consent.jpg" alt="Doctor access"> | <img src="docs/readme/admin-dashboard.jpg" alt="Admin console"> |
| **Dark mode: patient** | **Dark mode: doctor** |
| <img src="docs/readme/patient-home-dark.jpg" alt="Patient dark mode"> | <img src="docs/readme/decision-support-dark.jpg" alt="Doctor dark mode"> |

## How it works

<img src="docs/readme/architecture.png" alt="Architecture" width="850">

<details>
<summary><b>End-to-end workflow</b> (patient → reception → doctor → AI and decision support → audit)</summary>

<br>
<img src="docs/readme/workflow.png" alt="System workflow">
</details>

<details>
<summary><b>Use cases by role</b></summary>

<br>
<img src="docs/readme/use-cases.png" alt="Use cases">
</details>

**The AI pipeline.** Uploaded PDFs are checked, their text is extracted (PyMuPDF), split into chunks and embedded into a
Chroma index tagged with the patient's ID. When a doctor asks a question, the server first re-checks consent, then searches
**only that patient's** chunks and sends them to the model. The main model is GPT-OSS 120B on Groq; if it is busy or out of
quota, GPT-OSS 20B, Gemini 2.5 Flash and a local MedGemma take over automatically.

**Decision support.** Lab values are read from report text with regular expressions (every value traceable to its page).
On top of them run published formulas (eGFR, FIB-4, ASCVD risk, anaemia and diabetes ranges), a heart-disease logistic
regression model (AUROC 0.90 on the Cleveland data, chosen after benchmarking 7 algorithms) and cited medicine-interaction
rules. Missing inputs are asked for, never guessed.

## The access rule

> A doctor can open a patient's records **only while the patient's consent is granted**. Doctors can send a consent
> request; the patient approves or declines. Revoking consent blocks access immediately.

The rule is enforced in one place on the server (`access_control`) and used by every records, documents, upload and AI
endpoint. A refused request returns no medical data, and every attempt, granted or denied, is written to the audit log.

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React 19, Vite, Tailwind CSS 4, React Router 7, lucide-react |
| Backend | FastAPI, SQLAlchemy, Pydantic, Alembic (14 migrations), JWT + bcrypt |
| Database | PostgreSQL (31 tables) |
| AI | Groq GPT-OSS 120B with automatic fallbacks, Chroma vector store, all-MiniLM embeddings (Ollama), PyMuPDF |
| Decision support | NumPy inference of a scikit-learn model, published clinical formulas |
| Testing | pytest (610 tests, 98% coverage), oxlint |

## Run it locally

The full system lives in [`full-system/`](full-system). Setup, environment variables and demo accounts are in
**[full-system/README.md](full-system/README.md)**. In short:

```bash
cd full-system
./start.sh --no-tunnel   # PostgreSQL, API (port 8000) and web app (http://localhost:5174)
./start.sh               # same, plus a temporary public HTTPS link
./stop.sh                # stop everything
```

Demo accounts (fictional, local only): `patient@ddht.demo` / `patient123`, `doctor@ddht.demo` / `doctor123`,
`reception@ddht.demo` / `reception123`, `admin@ddht.demo` / `admin123`.

## Repository layout

```text
.
├── full-system/            The complete application
│   ├── backend/app/
│   │   ├── modules/        auth · records · appointments · booking · doctors · admin · ai · decision_support
│   │   └── shared/         access_control · audit · storage · document_processing
│   ├── backend/tests/      pytest suite
│   ├── frontend/src/       React app (features/, pages/, components/)
│   ├── ml/                 model training and benchmarks
│   ├── docs/               test report, pipeline review and diagrams
│   ├── ARCHITECTURE.md
│   └── IMPLEMENTATION_CHECKLIST.md
├── src/                    Sprint 1 prototype (React, mock data)
└── docs/readme/            images used in this README
```

## How we built it: sprints

Sprint 1 was the frontend prototype. The full system was built in Sprints 2 to 5: **each sprint, each group built one whole
module**, and every member committed their own files from their own GitHub account. Each sprint ended with one reviewed
pull request per group and a GitHub release.

| Group | Sprint 2 | Sprint 3 | Sprint 4 | Sprint 5 |
|---|---|---|---|---|
| **Group 1** | Database, core & consent | Project setup & shared UI | Patient records & doctor workspace | Documentation |
| **Group 2** | Documents & uploads | Booking chat | AI assistant | Decision support + ML |
| **Group 3** | Authentication | Doctor sign-up | Appointments & reception | Admin |

## Team

**Group leader: Sriram Abbaraju**

| Group 1 | Group 2 | Group 3 |
|---|---|---|
| Anmol | **Sriram Abbaraju** (leader) | Nena |
| Sahil | Parth | Alvitha |
| Ram | Yash | Harsh |

Course: IT314 Software Engineering, Autumn 2026 · Instructor: Prof. Saurabh Tiwari

---

## Sprint 1 prototype

The repository root still contains the original **frontend-only prototype** (Sprint 1): React pages with mock data, no
backend and no AI. It demonstrates the first version of the access rule (previous visit **and** consent), checked in
`src/utils/accessControl.js`.

```bash
npm install
npm run dev       # http://localhost:5173
```

Demo accounts are shown on its login page (`doctor@ddht.demo` / `doctor123`, `patient@ddht.demo` / `patient123`,
`admin@ddht.demo` / `admin123`). All prototype data lives in memory and resets on reload.

<div align="center">
<br>
<sub>DDHT · IT314 Software Engineering · Autumn 2026 · All data is fictional · Not for clinical use</sub>
</div>
