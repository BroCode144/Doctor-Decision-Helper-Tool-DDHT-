# GUI test report: login, booking, reception and admin screens

**Tester:** Anmol (GUI team) · **Tool:** Playwright 1.65.2, Chrome, 1440×900 and phone size 375×812 · **Date run:** 2 Dec 2026
**Test file:** `full-system/frontend/e2e/login_booking_staff.spec.js` · **Result: 22 / 22 passed**

## Test cases
| # | What we checked | Expected | Result |
|---|---|---|---|
| L1–L4 | Patient, doctor, admin and reception sign in with the right password | Each lands on their own home page with the right portal name | Pass |
| L5 | Wrong password (made-up email, so no demo account gets locked) | Error message, stays on the login page | Pass |
| L6 | Sign in with an empty form | Browser blocks it, Email marked as missing | Pass |
| L7 | Register tab | Patient sign-up form with Full name and Create account | Pass |
| L8 | Forgot password | Reset form opens | Pass |
| B1 (one test, two parts) | Booking: choose a doctor who has times → Step 2 | No sideways scroll, Continue visible without scrolling, day arrows work | Pass |
| B1 (cont.) | Pick a time | Time highlighted, "Your booking" filled in, Continue enabled → Step 3 opens | Pass |
| R1 | Reception "Today's check-in" | Page loads, no error | Pass |
| A1–A8 | Each admin page (Dashboard, Users, Doctors & Visits, Doctor Verification, Doctor applications, Uploads, Access History, Local diseases) | Right title, no error box, no console errors | Pass |
| A9 | Users: search and role filter | On one line; "ADMIN" shows only admins; "Meera" leaves one row | Pass |
| A10 | Access history filters | Search, All actions and All results on one line | Pass |
| M1 | Phone width (375 px) | Menu hidden until ☰ is tapped, closes after choosing a page, no sideways scroll | Pass |
| M2 | Dark mode button | Page colours change; switched back after | Pass |

Booking stops at Step 3 and never presses "Request appointment", so no appointment is created.

## Problems found while testing
- None in the app. Test fixes only: the first doctor in the list has no availability (its "See times" is
  disabled, which is correct), so the test picks the first doctor that has times.

## Screenshots
`screenshots/login/` (7), `screenshots/booking/` (3), `screenshots/staff/` (9), `screenshots/mobile/` (3).

## How to run
```bash
cd full-system/frontend && npx playwright test e2e/login_booking_staff.spec.js
```
