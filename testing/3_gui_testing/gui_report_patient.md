# GUI test report: patient pages and doctor workspace

**Tester:** Sahil (Group 1) · **Tool:** Playwright 1.65.2, Chrome, window 1440×900 · **Date run:** 2 Dec 2026
**Test file:** `full-system/frontend/e2e/patient_and_workspace.spec.js` · **Result: 31 / 31 passed**

## How it works
Playwright opens a real Chrome window, signs in through the login form with the demo patient
(`patient@ddht.demo`) or demo doctor (`doctor@ddht.demo`), clicks the menu like a user and checks what is on screen.
Every page check also fails if the browser console shows an error. Nothing is saved or changed.

## Test cases
| # | What we checked | Expected | Result |
|---|---|---|---|
| P1–P13 | Each of the 13 patient menu items (Home, My appointments, Book an appointment, Test reports, Medicines, All health records, Health timeline, My documents, Upload a document, Doctor access, Who viewed my records, My profile, Allergies & history) | Right page title, no error box, menu item highlighted, no console errors | Pass |
| P14 | My profile | Shows "Patient ID P001", name filled in, Save changes button | Pass |
| P15 | Who viewed my records: search | Search and filter on one line; nonsense name → empty list; "Raj Mehta" → his entries | Pass |
| P16 | ☰ button next to DDHT | Menu slides closed (width 0), ☰ appears in the top bar, opens again (256 px) | Pass |
| P17 | Log out | Back to the login page; opening a patient page afterwards asks to log in | Pass |
| W1 | Doctor searches "P001" and clicks Open patient | Workspace opens with the patient tabs | Pass |
| W2–W13 | Each workspace tab (Overview, Decision support, History, Timeline, Records, Documents, Diagnoses, Prescriptions, Consultations, Upload, AI Assistant, Compare Reports) | Tab highlighted, no error box, no console errors | Pass |
| W14 | Decision support order | First section is "Symptoms" | Pass |

## Problems found while testing
- None in the app. The first runs failed only because of mistakes in the test (for example two patients match
  the search "Rahul", so the test now opens P001's own card).
- One run showed `ERR_INTERNET_DISCONNECTED` when the Wi-Fi dropped: that is the Google Fonts file, not the app,
  so offline errors from outside files are ignored by the console check.

## Screenshots
`screenshots/patient/` (14) and `screenshots/workspace/` (12).

## How to run
```bash
cd full-system && ./start.sh --no-tunnel
cd frontend && npx playwright test e2e/patient_and_workspace.spec.js
```
