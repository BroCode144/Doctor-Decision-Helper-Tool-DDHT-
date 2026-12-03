# DDHT testing

All testing of the full system (`full-system/`). Each folder has its own report; this page gives the headline result and who did it.
Every member unit-tested and mutation-tested the modules they built in Sprints 2–5, and took one extra testing job.

| # | Folder | Type | Headline result | Done by |
|---|---|---|---|---|
| 1 | [`1_unit_testing/`](1_unit_testing/UNIT_TESTING_REPORT.md) | Unit / white box (pytest + coverage) | 639 test cases, 637 pass, 2 skipped (need a real AI key), 0 fail · **98% line coverage** | Everyone (own files) · final coverage run: Sriram |
| 2 | [`2_system_testing/`](2_system_testing/decision_support_blackbox/TEST_REPORT.md) | Black box: decision support | **171 / 172** cases pass (99.4%) against an answer key built from published formulas | Sriram |
| 3 | [`3_gui_testing/`](3_gui_testing/GUI_TESTING_REPORT.md) | GUI (Playwright, Chrome) | **59 / 59** pass, 55 screenshots | Sahil (patient pages, workspace), Anmol (login, booking, staff), Nena (appointments, doctor sign-up) |
| 4 | [`4_pipeline_e2e/`](4_pipeline_e2e/README.md) | Black box: whole pipeline test cases | **454** fictional cases from booking chat to the doctor's screen (clinical, fairness, red flags, guardrails, uploads, privacy) | Parth |
| 5 | [`5_non_functional_testing/`](5_non_functional_testing/NFR_TEST_REPORT.md) | Security, load (Locust, JMeter), Lighthouse | 29 pytest NFR tests pass · 0 errors at 10 / 50 / 100 users (p95 49 ms at 50 users) · Lighthouse 12 runs | Yash (load, Lighthouse), Ram (access security), Nena (login security) |
| 6 | [`6_mutation_testing/`](6_mutation_testing/SUMMARY.md) | Mutation (mutmut) | First run **60.5%** overall; added tests raised the low ones to 92–98% | Everyone (own module) · setup and summary: Harsh |
| 7 | [`7_acceptance_testing/`](7_acceptance_testing/ACCEPTANCE_TEST_REPORT.md) | Acceptance (user stories, Given/When/Then) | **15 / 15** pass, all 14 user stories accepted | Alvitha |

## Test files in the code

| Where | What |
|---|---|
| `full-system/backend/tests/` | Unit tests, `test_login_security.py`, `test_access_security.py`, `test_nonfunctional.py`, `test_acceptance_user_stories.py`, `blackbox_decision_support.py`, `load/locustfile.py` |
| `full-system/frontend/e2e/` | Playwright GUI tests and acceptance screenshots (`playwright.config.js` one folder up) |

## How to run

```bash
cd full-system/backend
.venv/bin/pytest --cov=app --cov-report=term-missing     # unit + security + NFR + acceptance (needs the ddht_test database)
cd ../frontend
npm run test:gui                                        # GUI tests (backend and frontend must be running)
```

All data used in testing is fictional demo data.
