# DDHT GUI testing: screenshots

These screenshots were taken automatically by the Playwright GUI tests while they clicked through the app
(fictional demo data). Every screen below passed its test. Full results: [GUI_TEST_RESULTS.md](GUI_TEST_RESULTS.md).

## Contents

- [Login](#login) (Anmol)
- [Patient pages](#patient-pages) (Sahil)
- [Doctor patient workspace (patient P001)](#doctor-patient-workspace-patient-p001) (Sahil)
- [Booking an appointment](#booking-an-appointment) (Anmol)
- [Appointments](#appointments) (Nena)
- [Doctor sign-up](#doctor-sign-up) (Nena)
- [Reception and admin](#reception-and-admin) (Anmol)
- [Phone width (375 px) and dark mode](#phone-width-375-px-and-dark-mode) (Anmol)

## Login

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


## Patient pages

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


## Doctor patient workspace (patient P001)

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


## Booking an appointment

Tested by Anmol.

**34. Step 1: choose a doctor**

![Step 1: choose a doctor](screenshots/booking/step1_choose_doctor.png)

**35. Step 2: pick a day and time (fits on one screen)**

![Step 2: pick a day and time (fits on one screen)](screenshots/booking/step2_pick_time.png)

**36. Step 3: tell the doctor about the problem (the test stops here, nothing is booked)**

![Step 3: tell the doctor about the problem (the test stops here, nothing is booked)](screenshots/booking/step3_details.png)


## Appointments

Tested by Nena.

**37. Patient: upcoming appointments**

![Patient: upcoming appointments](screenshots/appointments/patient_upcoming.png)

**38. Patient: past & cancelled**

![Patient: past & cancelled](screenshots/appointments/patient_past.png)

**39. Doctor: appointments list**

![Doctor: appointments list](screenshots/appointments/doctor_appointments.png)

**40. Doctor: availability**

![Doctor: availability](screenshots/appointments/doctor_availability.png)


## Doctor sign-up

Tested by Nena.

**41. Application form with every required field**

![Application form with every required field](screenshots/doctor_signup/apply_form.png)

**42. Details filled but no documents: asks for the documents**

![Details filled but no documents: asks for the documents](screenshots/doctor_signup/missing_documents.png)

**43. Application status page**

![Application status page](screenshots/doctor_signup/application_status.png)


## Reception and admin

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


## Phone width (375 px) and dark mode

Tested by Anmol.

**53. Phone: menu opened with ☰**

![Phone: menu opened with ☰](screenshots/mobile/patient_menu_open.png)

**54. Phone: Test reports, no sideways scroll**

![Phone: Test reports, no sideways scroll](screenshots/mobile/patient_test_reports.png)

**55. Dark mode**

![Dark mode](screenshots/mobile/dark_mode.png)
