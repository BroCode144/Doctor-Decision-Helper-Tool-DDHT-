# GUI test report: appointments and doctor sign-up

**Tester:** Nena (Group 3) · **Tool:** Playwright 1.65.2, Chrome, 1440×900 · **Date run:** 2 Dec 2026
**Test file:** `full-system/frontend/e2e/appointments_doctor_signup.spec.js` · **Result: 6 / 6 passed**

## Test cases
| # | What we checked | Expected | Result |
|---|---|---|---|
| AP1 | Patient "My appointments" | Upcoming tab loads; "Past & cancelled" tab switches; Book appointment button opens booking | Pass |
| AP2 | Doctor "Appointments" | List loads; Set availability opens the Availability page | Pass |
| DS1 | Doctor sign-up form (`/doctor/apply`) | All required fields and the certificate uploads are shown | Pass |
| DS2 | Submit an empty application | Browser blocks it, Full name marked as missing | Pass |
| DS3 | Fill the details but attach no documents | Message "Please attach every required document" | Pass |
| DS4 | Application status page | Opens without an error | Pass |

The application is never sent (the documents are missing on purpose), so no doctor account is created.

## Problems found while testing
- None in the app. Test fix only: "Medical council" is also part of the certificate upload's name, so the test
  picks the dropdown by its role.

## Screenshots
`screenshots/appointments/` (4) and `screenshots/doctor_signup/` (3).

## How to run
```bash
cd full-system/frontend && npx playwright test e2e/appointments_doctor_signup.spec.js
```
