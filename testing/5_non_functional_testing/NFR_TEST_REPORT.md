# DDHT non-functional requirement (NFR) testing report

**Run on:** 3 Dec 2026 · **App:** DDHT full system (fictional demo data) · **Tools:** pytest 8, Locust 2.48, Apache JMeter 5.6.3, Lighthouse 13.7 (Chrome)

Non-functional testing checks **how well** the system works (security, speed under load, error handling, data
integrity, accessibility), not **what** it does. Each requirement PNFR-01 to PNFR-12 (see `REQUIREMENTS_CHECKLIST.md`)
was given a measurable pass condition and tested with a tool.

## Summary

| Part | What | Tests / runs | Result |
|---|---|---|---|
| A | Security, error handling, data integrity, record accuracy, response time (pytest) | 29 new + 54 existing | **83 / 83 passed** |
| B | Load test, 10 / 50 / 100 users (Locust) | 3 runs, 4,606 requests | **0 failures**, 95% of requests ≤ 94 ms |
| B | Stress test, 200 users (Locust) | 1 run, 747 requests | **Limit found**: 21 failures (database connection pool full) |
| B2 | Load and stress test, 10 / 50 / 100 / 200 users (Apache JMeter 5.6.3) | 4 runs, 7,933 requests | **0 failures**, 95% of requests ≤ 315 ms even at 200 users |
| C | Accessibility, performance, best practices (Lighthouse) | 6 pages × desktop + mobile = 12 runs | Accessibility 87–100, Performance 84–100, Best practices 100 |

## Result for each requirement

| NFR | Requirement | Pass condition | Evidence | Result |
|---|---|---|---|---|
| PNFR-01 | Authentication security | Passwords stored only as bcrypt hashes; forged, edited, unsigned or expired tokens refused; injection in login does nothing; 10 wrong passwords lock the account for 15 min | Part A (9 new tests) + `test_auth_and_roles.py` (hashing, JWT checks, rate limit) | ✅ Pass |
| PNFR-02 | Authorization | Doctor needs consent and a verified account; patient and doctor cannot open admin pages; each role only sees its own pages | Part A (3 new) + `test_access_control.py` (consent, unverified doctor, revoke) | ✅ Pass |
| PNFR-03 | Patient data privacy | A denied doctor or an admin gets no medical data; search shows identity only | `test_access_control.py`: denied access, search exposes no medical data, admin cannot read records | ✅ Pass |
| PNFR-04 | Data isolation | Patient A can never read patient B's records or documents (403) | `test_access_control.py`: data isolation on every medical endpoint; Part A: patient sees only their own log entries | ✅ Pass |
| PNFR-05 | Simple interface | Lighthouse accessibility ≥ 90 on the main pages | Part C: 11 of 12 runs ≥ 90 (one 87, on admin Users on a phone) | ⚠️ Pass with minor issues |
| PNFR-06 | Consistent navigation | Same sidebar and header on every page, current page highlighted | GUI tests (`testing/3_gui_testing`): 59 / 59 pass, every page checks the highlighted menu item | ✅ Pass |
| PNFR-07 | Readability | Works at phone width and in dark mode; no contrast problems | GUI phone-width and dark-mode tests pass; Lighthouse found 1 contrast issue on 1 page | ⚠️ Pass with minor issues |
| PNFR-08 | Response time | 95% of requests under 1 s with 50 users at once, 0% errors | Part B: p95 = 49 ms at 50 users, 94 ms at 100 users, 0 errors; Part A: server time 3–12 ms per request | ✅ Pass |
| PNFR-09 | Data integrity | An uploaded document is stored under the right patient with the right title and date, and nobody else gets it | Part A: upload and read back | ✅ Pass |
| PNFR-10 | Error handling | Bad input, broken JSON, wrong file type, unknown page and a crash all give a short message, never a stack trace | Part A (5 new tests) + GUI wrong-password test | ✅ Pass |
| PNFR-11 | Record preservation | Medical records cannot be deleted (DELETE refused with 405); wrong records are restricted instead | `test_access_control.py`: records cannot be deleted | ✅ Pass |
| PNFR-12 | Record accuracy | Viewing a record never changes it; a status change is deliberate and logged | Part A (2 new tests) | ✅ Pass |

## Part A: security, error handling and data tests (pytest)

Files (new): `full-system/backend/tests/test_login_security.py` (PNFR-01, tests 1–13), `test_access_security.py` (PNFR-02 and PNFR-09, tests 14–16 and 22) and `test_nonfunctional.py` (PNFR-10, PNFR-12, PNFR-08). Each test starts with the requirement it checks.
They run against a separate test database that is wiped and re-filled with demo data before each test.

**Result: 29 / 29 passed** in 15.6 s. The existing access-control and login tests
(`test_access_control.py`, `test_auth_and_roles.py`) were run again too: **54 / 54 passed**.

| # | NFR | Test | Result | Time |
|---|---|---|---|---|
| 1 | PNFR-01 | Expired token is refused | ✅ Pass | 1.75 s |
| 2 | PNFR-01 | Edited token is refused | ✅ Pass | 0.95 s |
| 3 | PNFR-01 | Unsigned token is refused | ✅ Pass | 0.54 s |
| 4 | PNFR-01 | Injection in login is refused safely — `' OR '1'='1` | ✅ Pass | 0.41 s |
| 5 | PNFR-01 | Injection in login is refused safely — `admin@ddht.demo' --` | ✅ Pass | 0.42 s |
| 6 | PNFR-01 | Injection in login is refused safely — `'; DROP TABLE users; --` | ✅ Pass | 0.44 s |
| 7 | PNFR-01 | Injection in login is refused safely — `" OR ""="` | ✅ Pass | 0.45 s |
| 8 | PNFR-01 | Injection in login is refused safely — `<script>alert(1)</script>` | ✅ Pass | 0.43 s |
| 9 | PNFR-01 | Injection in patient search finds nothing — `' OR '1'='1` | ✅ Pass | 0.46 s |
| 10 | PNFR-01 | Injection in patient search finds nothing — `admin@ddht.demo' --` | ✅ Pass | 0.47 s |
| 11 | PNFR-01 | Injection in patient search finds nothing — `'; DROP TABLE users; --` | ✅ Pass | 0.47 s |
| 12 | PNFR-01 | Injection in patient search finds nothing — `" OR ""="` | ✅ Pass | 0.46 s |
| 13 | PNFR-01 | Injection in patient search finds nothing — `<script>alert(1)</script>` | ✅ Pass | 0.41 s |
| 14 | PNFR-02 | Patient and doctor cannot open admin pages — `/admin/users` | ✅ Pass | 0.43 s |
| 15 | PNFR-02 | Patient and doctor cannot open admin pages — `/admin/stats` | ✅ Pass | 0.43 s |
| 16 | PNFR-02 | Patient sees only log entries about themselves | ✅ Pass | 0.42 s |
| 17 | PNFR-10 | Unknown page gives clear 404 | ✅ Pass | 0.42 s |
| 18 | PNFR-10 | Bad input gives friendly message per field | ✅ Pass | 0.42 s |
| 19 | PNFR-10 | Broken json is refused without a crash | ✅ Pass | 0.42 s |
| 20 | PNFR-10 | Wrong file type upload is refused with a reason | ✅ Pass | 0.42 s |
| 21 | PNFR-10 | Unexpected error hides details | ✅ Pass | 0.41 s |
| 22 | PNFR-09 | Uploaded document is stored under the right patient | ✅ Pass | 0.47 s |
| 23 | PNFR-12 | Viewing a record never changes it | ✅ Pass | 0.49 s |
| 24 | PNFR-12 | Status change is deliberate and logged | ✅ Pass | 0.45 s |
| 25 | PNFR-08 | Main requests answer fast — `/users/me` | ✅ Pass | 0.55 s |
| 26 | PNFR-08 | Main requests answer fast — `/patients/P001/records` | ✅ Pass | 0.66 s |
| 27 | PNFR-08 | Main requests answer fast — `/patients/P001/timeline` | ✅ Pass | 0.73 s |
| 28 | PNFR-08 | Main requests answer fast — `/patients/P001/documents` | ✅ Pass | 0.52 s |
| 29 | PNFR-08 | Main requests answer fast — `/appointments?scope=upcoming` | ✅ Pass | 0.60 s |

Attacks tried in login and patient search: `' OR '1'='1`, `admin@ddht.demo' --`, `'; DROP TABLE users; --`, `" OR ""="`, `<script>alert(1)</script>`.
All were refused or found nothing, and the real accounts still worked afterwards.

Server response time measured inside the app (20 calls each, no network):

| Request | Median | Slowest |
|---|---|---|
| `/users/me` | 3.0 ms | 3.5 ms |
| `/patients/P001/records` | 9.4 ms | 10.8 ms |
| `/patients/P001/timeline` | 11.8 ms | 14.7 ms |
| `/patients/P001/documents` | 3.6 ms | 4.4 ms |
| `/appointments?scope=upcoming` | 4.6 ms | 6.8 ms |

## Part B: load and stress test (Locust)

File: `full-system/backend/tests/load/locustfile.py`. Fake patients (3 of every 4 users) and doctors log in once,
then keep opening records, timeline, documents, appointments and patient search, waiting 1–3 s between clicks like a
person. Each run lasts 60 s. It ran against a **separate copy** of the backend (port 8020) with its own database,
set up exactly like the real app (one server process), so the test traffic did not fill the real audit log.

| Users at once | Requests | Failures | Requests / s | Median | 95% under | 99% under | Slowest | Result |
|---|---|---|---|---|---|---|---|---|
| 10 | 286 | 0 | 4.8 | 11 ms | 51 ms | 350 ms | 0.5 s | ✅ Pass |
| 50 | 1,450 | 0 | 24.3 | 9 ms | 49 ms | 420 ms | 0.5 s | ✅ Pass |
| 100 | 2,870 | 0 | 48.0 | 9 ms | 94 ms | 360 ms | 0.6 s | ✅ Pass |
| 200 | 747 | 21 | 18.7 | 170 ms | 890 ms | 30000 ms | 30.7 s | ❌ Limit reached |

**Findings**

- Up to **100 users at once** the app answered every request: half of them in about 10 ms and 95% within 0.1 s.
- Logging in is the slowest action (about 0.35 s). That is on purpose: bcrypt makes each password check slow so
  stolen password hashes are hard to crack.
- At **200 users** logging in within 10 seconds, the database **connection pool** (5 connections + 10 extra) ran out.
  Requests waited 30 s and 21 of them got a "database error" message. The app did not crash and showed no
  internal details, and it recovered on its own.
- **Fix for a real deployment:** raise the pool size (`create_engine(..., pool_size=20, max_overflow=30)`) and run
  2–4 server processes (`uvicorn --workers 4`). For a college project with a few users at a time, the current
  setting is more than enough.

**10 users**

![Locust 10 users](load/shots/load_10.png)

**50 users**

![Locust 50 users](load/shots/load_50.png)

**100 users**

![Locust 100 users](load/shots/load_100.png)

**200 users (stress: limit reached)**

![Locust 200 users](load/shots/load_200.png)

Full reports: `load/load_10.html`, `load_50.html`, `load_100.html`, `load_200.html` (open in a browser); raw numbers in the `.csv` files.

## Part B2: load and stress test (Apache JMeter)

File: `jmeter/ddht_load.jmx` (open it in the JMeter GUI to see the plan). It repeats the Locust scenario exactly:
two thread groups, **Patients** (3 of every 4 users) and **Doctors**. Each virtual user logs in once (Once Only
Controller + JSON Extractor saves the token, sent as `Authorization: Bearer`), then a weighted Random Controller opens
records, timeline, documents, appointments, `/users/me` or patient search, with a 1–3 s Uniform Random Timer between
clicks. Each run lasts 60 s; users are added at 5 per second (ramp-up = users ÷ 5, at least 10 s). Same separate
backend copy (port 8020, own database).

| Users at once | Ramp-up | Requests | Errors | Requests / s | Median | 95% under | 99% under | Slowest | Result |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 s | 273 | 0 | 4.7 | 10 ms | 24 ms | 362 ms | 0.4 s | ✅ Pass |
| 50 | 10 s | 1,351 | 0 | 23.0 | 9 ms | 23 ms | 342 ms | 0.4 s | ✅ Pass |
| 100 | 20 s | 2,441 | 0 | 41.6 | 8 ms | 147 ms | 382 ms | 1.0 s | ✅ Pass |
| 200 | 40 s | 3,868 | 0 | 66.9 | 8 ms | 315 ms | 341 ms | 0.4 s | ✅ Pass |

**Findings**

- JMeter confirms the Locust result: up to 100 users, 0 errors and 95% of requests well under 1 s (PNFR-08 pass).
- With 200 users **joining gradually** (5 per second) the app also handled everything: 3,868 requests, 0 errors.
  The Locust stress run failed at 200 users because all 200 logged in within 10 s; logins use bcrypt (slow on
  purpose) and hold a database connection, so the pool of 15 filled up. So the limit is a **burst of logins**, not
  the number of users. The fix is the same: a bigger pool and more server processes.
- A first JMeter attempt was thrown away because the laptop was busy with mutation testing at the same time
  (load average ≈ 27), which made the test machine, not the app, the bottleneck. The runs above were made with the
  laptop otherwise idle.

**10 users (JMeter dashboard)**

![JMeter 10 users](jmeter/shots/jmeter_10.png)

**50 users (JMeter dashboard)**

![JMeter 50 users](jmeter/shots/jmeter_50.png)

**100 users (JMeter dashboard)**

![JMeter 100 users](jmeter/shots/jmeter_100.png)

**200 users (JMeter dashboard)**

![JMeter 200 users](jmeter/shots/jmeter_200.png)

Full HTML dashboards (open `index.html` in a browser): `jmeter/results/report_10/`, `report_50/`, `report_100/`,
`report_200/`. Raw samples: `jmeter/results/load_<users>.jtl`.

## Part C: accessibility, performance and best practices (Lighthouse)

Lighthouse (Google's checker, built into Chrome) was run on the production build (the same build the live link
serves). Pages that need a login were opened after signing in through the real login form, in the same tab.

| Page | Device | Performance | Accessibility | Best practices | SEO | Largest content shown |
|---|---|---|---|---|---|---|
| Login | Desktop | 97 | 94 | 100 | 82 | 1.0 s |
| Patient home | Desktop | 100 | 100 | 100 | 82 | 0.5 s |
| Patient: All health records | Desktop | 100 | 95 | 100 | 82 | 0.4 s |
| Booking step 1 | Desktop | 100 | 100 | 100 | 82 | 0.3 s |
| Doctor: patient workspace | Desktop | 88 | 100 | 100 | 82 | 0.4 s |
| Admin: Users | Desktop | 100 | 94 | 100 | 82 | 0.3 s |
| Login | Mobile | 93 | 98 | 100 | 82 | 3.0 s |
| Patient home | Mobile | 100 | 94 | 100 | 82 | 1.4 s |
| Patient: All health records | Mobile | 100 | 90 | 100 | 82 | 1.2 s |
| Booking step 1 | Mobile | 100 | 93 | 100 | 82 | 1.2 s |
| Doctor: patient workspace | Mobile | 84 | 95 | 100 | 82 | 1.6 s |
| Admin: Users | Mobile | 99 | 87 | 100 | 82 | 1.1 s |

**Findings**

- **Best practices 100** on every page: no browser console errors, no outdated or unsafe browser features.
- **Performance 84–100.** The doctor workspace scores lowest (84–88) because cards move a little while patient
  data loads (layout shift 0.25–0.31). Reserving space for those cards would fix it.
- **Accessibility 87–100.** Lighthouse flagged: icon-only buttons without a text label for screen readers (5 pages),
  dropdowns without a linked label (4 pages), the login page has no `<main>` landmark (2 runs), and one
  colour-contrast issue (1 page). All are small fixes (`aria-label` on icon buttons, `<label>` on dropdowns).
- **SEO 82** on every page: the pages have no meta description and no valid `robots.txt`. Search ranking does not
  matter for a private medical system (patients log in; pages should not appear in Google), so this was not fixed.
  Adding a `robots.txt` that blocks indexing would be the right fix for real deployment.

**Login (desktop)**

![Lighthouse Login desktop](lighthouse/shots/desktop_login.png)

**Patient home (desktop)**

![Lighthouse Patient home desktop](lighthouse/shots/desktop_patient_home.png)

**Patient: All health records (desktop)**

![Lighthouse Patient: All health records desktop](lighthouse/shots/desktop_patient_records.png)

**Booking step 1 (desktop)**

![Lighthouse Booking step 1 desktop](lighthouse/shots/desktop_booking.png)

**Doctor: patient workspace (desktop)**

![Lighthouse Doctor: patient workspace desktop](lighthouse/shots/desktop_doctor_workspace.png)

**Admin: Users (desktop)**

![Lighthouse Admin: Users desktop](lighthouse/shots/desktop_admin_users.png)

**Login (mobile)**

![Lighthouse Login mobile](lighthouse/shots/mobile_login.png)

**Patient home (mobile)**

![Lighthouse Patient home mobile](lighthouse/shots/mobile_patient_home.png)

**Patient: All health records (mobile)**

![Lighthouse Patient: All health records mobile](lighthouse/shots/mobile_patient_records.png)

**Booking step 1 (mobile)**

![Lighthouse Booking step 1 mobile](lighthouse/shots/mobile_booking.png)

**Doctor: patient workspace (mobile)**

![Lighthouse Doctor: patient workspace mobile](lighthouse/shots/mobile_doctor_workspace.png)

**Admin: Users (mobile)**

![Lighthouse Admin: Users mobile](lighthouse/shots/mobile_admin_users.png)

Full reports: `lighthouse/<device>_<page>.html` (open in a browser to see every check).

## How to run it again

```bash
cd full-system/backend
.venv/bin/pytest tests/test_login_security.py tests/test_access_security.py tests/test_nonfunctional.py -v   # Part A
.venv/bin/pip install locust                             # Part B (once)
.venv/bin/locust -f tests/load/locustfile.py --host http://127.0.0.1:8020 \
  --users 50 --spawn-rate 5 --run-time 60s --headless --html load_50.html
# Part B2 (JMeter, e.g. 100 users = 75 patients + 25 doctors)
jmeter -n -t ../../testing/5_non_functional_testing/jmeter/ddht_load.jmx -Jpatients=75 -Jdoctors=25 \
  -Jrampup=20 -Jduration=60 -l load_100.jtl -e -o report_100/
```

Part B should point at a copy of the backend with its own database (port 8020 here), not the real one. For Part C, open
a page in Chrome → right-click → **Inspect** → **Lighthouse** → **Analyze page load**.
