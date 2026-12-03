# DDHT GUI testing: results and screenshots

**Tool:** Playwright 1.65.2 (Chrome, 1440×900; phone tests at 375×812)  
**Run on:** 02 Dec 2026, 05:00 PM  
**Total time:** 1.6 minutes  
**Result:** **59 / 59 passed**, 0 failed

Each test opens a real Chrome window, signs in through the login form with a demo account (fictional data),
clicks through the app like a user and checks what is on screen. Page tests also fail if the browser console
shows an error. The tests never submit a booking or a doctor application, so no data is changed.

## Summary

| Test file | Area | Tester | Tests | Passed | Failed |
|---|---|---|---|---|---|
| `patient_and_workspace.spec.js` | Patient pages and doctor workspace | Sahil (Group 1) | 31 | 31 | 0 |
| `login_booking_staff.spec.js` | Login, booking, reception and admin | Anmol (Group 1) | 22 | 22 | 0 |
| `appointments_doctor_signup.spec.js` | Appointments and doctor sign-up | Nena (Group 3) | 6 | 6 | 0 |
| **Total** | | | **59** | **59** | **0** |

## Patient pages and doctor workspace

Tester: Sahil (Group 1) · File: `full-system/frontend/e2e/patient_and_workspace.spec.js`

| # | Group | Test | Result | Time |
|---|---|---|---|---|
| 1 | Patient pages | "Home" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 2 | Patient pages | "My appointments" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 3 | Patient pages | "Book an appointment" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 4 | Patient pages | "Test reports" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 5 | Patient pages | "Medicines" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 6 | Patient pages | "All health records" opens from the menu and shows its page | ✅ Pass | 6.0 s |
| 7 | Patient pages | "Health timeline" opens from the menu and shows its page | ✅ Pass | 1.6 s |
| 8 | Patient pages | "My documents" opens from the menu and shows its page | ✅ Pass | 1.7 s |
| 9 | Patient pages | "Upload a document" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 10 | Patient pages | "Doctor access" opens from the menu and shows its page | ✅ Pass | 1.5 s |
| 11 | Patient pages | "Who viewed my records" opens from the menu and shows its page | ✅ Pass | 3.3 s |
| 12 | Patient pages | "My profile" opens from the menu and shows its page | ✅ Pass | 1.7 s |
| 13 | Patient pages | "Allergies & history" opens from the menu and shows its page | ✅ Pass | 1.4 s |
| 14 | Patient pages | My profile shows the patient's own details and a Save button | ✅ Pass | 1.3 s |
| 15 | Patient pages | Who viewed my records: search and filter sit on one line, and search narrows the list | ✅ Pass | 1.6 s |
| 16 | Patient pages | The left menu hides with the ☰ button and comes back | ✅ Pass | 2.2 s |
| 17 | Patient pages | Logging out returns to the login page and protected pages need a login again | ✅ Pass | 1.4 s |
| 18 | Doctor patient workspace | The doctor finds a patient by search and opens the workspace | ✅ Pass | 1.7 s |
| 19 | Doctor patient workspace | Workspace tab "Overview" opens | ✅ Pass | 1.6 s |
| 20 | Doctor patient workspace | Workspace tab "Decision support" opens | ✅ Pass | 2.0 s |
| 21 | Doctor patient workspace | Workspace tab "History" opens | ✅ Pass | 1.6 s |
| 22 | Doctor patient workspace | Workspace tab "Timeline" opens | ✅ Pass | 1.7 s |
| 23 | Doctor patient workspace | Workspace tab "Records" opens | ✅ Pass | 1.6 s |
| 24 | Doctor patient workspace | Workspace tab "Documents" opens | ✅ Pass | 1.6 s |
| 25 | Doctor patient workspace | Workspace tab "Diagnoses" opens | ✅ Pass | 1.5 s |
| 26 | Doctor patient workspace | Workspace tab "Prescriptions" opens | ✅ Pass | 1.6 s |
| 27 | Doctor patient workspace | Workspace tab "Consultations" opens | ✅ Pass | 1.5 s |
| 28 | Doctor patient workspace | Workspace tab "Upload" opens | ✅ Pass | 1.5 s |
| 29 | Doctor patient workspace | Workspace tab "AI Assistant" opens | ✅ Pass | 1.5 s |
| 30 | Doctor patient workspace | Workspace tab "Compare Reports" opens | ✅ Pass | 1.5 s |
| 31 | Doctor patient workspace | Decision support shows the symptoms first | ✅ Pass | 1.5 s |

## Login, booking, reception and admin

Tester: Anmol (Group 1) · File: `full-system/frontend/e2e/login_booking_staff.spec.js`

| # | Group | Test | Result | Time |
|---|---|---|---|---|
| 32 | Login | patient signs in with the right password and lands on their home page | ✅ Pass | 1.4 s |
| 33 | Login | doctor signs in with the right password and lands on their home page | ✅ Pass | 1.4 s |
| 34 | Login | admin signs in with the right password and lands on their home page | ✅ Pass | 1.4 s |
| 35 | Login | reception signs in with the right password and lands on their home page | ✅ Pass | 1.3 s |
| 36 | Login | A wrong password is refused with a message and stays on the login page | ✅ Pass | 2.5 s |
| 37 | Login | An empty form cannot be submitted | ✅ Pass | 0.6 s |
| 38 | Login | The Register tab shows the patient sign-up form | ✅ Pass | 0.5 s |
| 39 | Login | Forgot password opens the reset form | ✅ Pass | 0.6 s |
| 40 | Booking (patient) | Choose a doctor, see times, pick one and reach step 3 without side-scrolling | ✅ Pass | 1.9 s |
| 41 | Reception | Today's check-in page loads | ✅ Pass | 1.3 s |
| 42 | Admin | Admin "Dashboard" opens | ✅ Pass | 1.4 s |
| 43 | Admin | Admin "Users" opens | ✅ Pass | 1.5 s |
| 44 | Admin | Admin "Doctors & Visits" opens | ✅ Pass | 1.5 s |
| 45 | Admin | Admin "Doctor Verification" opens | ✅ Pass | 1.4 s |
| 46 | Admin | Admin "Doctor applications" opens | ✅ Pass | 1.4 s |
| 47 | Admin | Admin "Uploads" opens | ✅ Pass | 1.5 s |
| 48 | Admin | Admin "Access History" opens | ✅ Pass | 3.9 s |
| 49 | Admin | Admin "Local diseases" opens | ✅ Pass | 1.5 s |
| 50 | Admin | Users: search and role filter on one line; filtering by role works | ✅ Pass | 1.4 s |
| 51 | Admin | Access history: search, actions and results on one line | ✅ Pass | 1.4 s |
| 52 | Phone width and dark mode | On a phone the menu opens as a drawer and no page scrolls sideways | ✅ Pass | 5.0 s |
| 53 | Phone width and dark mode | Dark mode switches the page colours | ✅ Pass | 1.4 s |

## Appointments and doctor sign-up

Tester: Nena (Group 3) · File: `full-system/frontend/e2e/appointments_doctor_signup.spec.js`

| # | Group | Test | Result | Time |
|---|---|---|---|---|
| 54 | Appointments | Patient sees upcoming and past appointments and can start a booking | ✅ Pass | 1.9 s |
| 55 | Appointments | Doctor sees the appointments list with a link to availability | ✅ Pass | 1.6 s |
| 56 | Doctor sign-up | The application form opens from the login page area and shows every required field | ✅ Pass | 0.7 s |
| 57 | Doctor sign-up | Submitting an empty application is blocked | ✅ Pass | 0.6 s |
| 58 | Doctor sign-up | Filling the details but no documents asks for the documents | ✅ Pass | 1.5 s |
| 59 | Doctor sign-up | The application status page opens | ✅ Pass | 0.6 s |

## Screenshots

Taken automatically by the tests during the run above. Every screen shown passed its test.

### Login

Tested by Anmol.

**1. Login page**

![Login page](screenshots/login/login_page.png)

**2. Wrong password is refused with a message**

![Wrong password is refused with a message](screenshots/login/wrong_password.png)

**3. Forgot password form**

![Forgot password form](screenshots/login/forgot_password.png)

**4. Patient signed in: Patient Portal home**

![Patient signed in: Patient Portal home](screenshots/login/home_patient.png)

**5. Doctor signed in: Doctor Workspace dashboard**

![Doctor signed in: Doctor Workspace dashboard](screenshots/login/home_doctor.png)

**6. Admin signed in: Admin Console dashboard**

![Admin signed in: Admin Console dashboard](screenshots/login/home_admin.png)

**7. Reception signed in: Today's check-in**

![Reception signed in: Today's check-in](screenshots/login/home_reception.png)


### Patient pages

Tested by Sahil.

**8. Home**

![Home](screenshots/patient/home.png)

**9. My appointments**

![My appointments](screenshots/patient/my_appointments.png)

**10. Book an appointment**

![Book an appointment](screenshots/patient/book_an_appointment.png)

**11. Test reports**

![Test reports](screenshots/patient/test_reports.png)

**12. Medicines**

![Medicines](screenshots/patient/medicines.png)

**13. All health records**

![All health records](screenshots/patient/all_health_records.png)

**14. Health timeline**

![Health timeline](screenshots/patient/health_timeline.png)

**15. My documents**

![My documents](screenshots/patient/my_documents.png)

**16. Upload a document**

![Upload a document](screenshots/patient/upload_a_document.png)

**17. Doctor access**

![Doctor access](screenshots/patient/doctor_access.png)

**18. Who viewed my records (search and filter on one line)**

![Who viewed my records (search and filter on one line)](screenshots/patient/who_viewed_my_records.png)

**19. My profile**

![My profile](screenshots/patient/my_profile.png)

**20. Allergies & history**

![Allergies & history](screenshots/patient/allergies_history.png)

**21. Left menu hidden with the ☰ button**

![Left menu hidden with the ☰ button](screenshots/patient/menu_hidden.png)


### Doctor patient workspace (patient P001)

Tested by Sahil.

**22. Overview**

![Overview](screenshots/workspace/overview.png)

**23. Decision support (symptoms first)**

![Decision support (symptoms first)](screenshots/workspace/decision_support.png)

**24. History**

![History](screenshots/workspace/history.png)

**25. Timeline**

![Timeline](screenshots/workspace/timeline.png)

**26. Records**

![Records](screenshots/workspace/records.png)

**27. Documents**

![Documents](screenshots/workspace/documents.png)

**28. Diagnoses**

![Diagnoses](screenshots/workspace/diagnoses.png)

**29. Prescriptions**

![Prescriptions](screenshots/workspace/prescriptions.png)

**30. Consultations**

![Consultations](screenshots/workspace/consultations.png)

**31. Upload**

![Upload](screenshots/workspace/upload.png)

**32. AI Assistant**

![AI Assistant](screenshots/workspace/ai_assistant.png)

**33. Compare Reports**

![Compare Reports](screenshots/workspace/compare_reports.png)


### Booking an appointment

Tested by Anmol.

**34. Step 1: choose a doctor**

![Step 1: choose a doctor](screenshots/booking/step1_choose_doctor.png)

**35. Step 2: pick a day and time (fits on one screen)**

![Step 2: pick a day and time (fits on one screen)](screenshots/booking/step2_pick_time.png)

**36. Step 3: tell the doctor about the problem (the test stops here, nothing is booked)**

![Step 3: tell the doctor about the problem (the test stops here, nothing is booked)](screenshots/booking/step3_details.png)


### Appointments

Tested by Nena.

**37. Patient: upcoming appointments**

![Patient: upcoming appointments](screenshots/appointments/patient_upcoming.png)

**38. Patient: past & cancelled**

![Patient: past & cancelled](screenshots/appointments/patient_past.png)

**39. Doctor: appointments list**

![Doctor: appointments list](screenshots/appointments/doctor_appointments.png)

**40. Doctor: availability**

![Doctor: availability](screenshots/appointments/doctor_availability.png)


### Doctor sign-up

Tested by Nena.

**41. Application form with every required field**

![Application form with every required field](screenshots/doctor_signup/apply_form.png)

**42. Details filled but no documents: asks for the documents**

![Details filled but no documents: asks for the documents](screenshots/doctor_signup/missing_documents.png)

**43. Application status page**

![Application status page](screenshots/doctor_signup/application_status.png)


### Reception and admin

Tested by Anmol.

**44. Reception: Today's check-in**

![Reception: Today's check-in](screenshots/staff/reception_checkin.png)

**45. Admin: Dashboard**

![Admin: Dashboard](screenshots/staff/admin_dashboard.png)

**46. Admin: Users (search and role filter on one line)**

![Admin: Users (search and role filter on one line)](screenshots/staff/admin_users.png)

**47. Admin: Doctors & Visits**

![Admin: Doctors & Visits](screenshots/staff/admin_doctors_visits.png)

**48. Admin: Doctor Verification**

![Admin: Doctor Verification](screenshots/staff/admin_doctor_verification.png)

**49. Admin: Doctor applications**

![Admin: Doctor applications](screenshots/staff/admin_doctor_applications.png)

**50. Admin: Uploads**

![Admin: Uploads](screenshots/staff/admin_uploads.png)

**51. Admin: Access History (three filters on one line)**

![Admin: Access History (three filters on one line)](screenshots/staff/admin_access_history.png)

**52. Admin: Local diseases**

![Admin: Local diseases](screenshots/staff/admin_local_diseases.png)


### Phone width (375 px) and dark mode

Tested by Anmol.

**53. Phone: menu opened with ☰**

![Phone: menu opened with ☰](screenshots/mobile/patient_menu_open.png)

**54. Phone: Test reports, no sideways scroll**

![Phone: Test reports, no sideways scroll](screenshots/mobile/patient_test_reports.png)

**55. Dark mode**

![Dark mode](screenshots/mobile/dark_mode.png)

## How to run it again

```bash
cd full-system && ./start.sh --no-tunnel   # start the app
cd frontend
npm run test:gui                        # all tests, in the background
npm run test:gui:demo                   # same tests in a visible, slowed-down Chrome window
npx playwright show-report e2e/.report  # clickable results page
```

Screenshots taken during the run: `screenshots/` (55 images, one folder per area).
