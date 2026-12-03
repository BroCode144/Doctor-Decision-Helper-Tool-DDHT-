"""Acceptance-level tests: one test per user story (US-01 .. US-14 in 01_Requirements).

Each test follows the story's acceptance criteria as written in the requirements document,
from the user's point of view (Given / When / Then), through the real HTTP API:
real routes, real role checks, real PostgreSQL test database. Only e-mail sending and the
AI model are replaced (codes are captured instead of e-mailed; the AI is a recording fake),
so no real e-mail is sent and the result does not depend on an internet AI service.

Run:  pytest tests/test_acceptance_user_stories.py -v
"""

from datetime import datetime, timedelta, timezone

from tests.conftest import SENT_CODES, login, logs, upload
from tests.test_appointments import book, set_hours, slots
from tests.test_decision_support import analyze, by_id
from tests.test_doctor_applications import FIELDS, apply, last_link
from tests.test_email_verification import NEW, _age_codes, _verify
from tests.test_intake import TZ, make_appt, reception
from tests.test_intake_chat import talk
from tests.test_upload_medical_check import _pdf, _upload


# US-01 -------------------------------------------------------------------------------------------
def test_AT01_patient_registers_with_email_code(client):
    """As a patient, I want to register with my e-mail so that my records are tied to me.
    Criteria: code e-mailed; account active only after the correct code; expired code refused."""
    email = NEW["email"].lower()
    # Given a new patient signs up
    assert client.post("/auth/register", json=NEW).status_code == 201
    # Then a 6-digit code is e-mailed
    code = SENT_CODES[email]
    assert len(code) == 6 and code.isdigit()
    # And the account is not active before the code is entered
    r = client.post("/auth/login", json={"email": email, "password": NEW["password"]})
    assert r.status_code == 403 and r.json()["detail"]["code"] == "EMAIL_NOT_VERIFIED"
    # And a wrong code is refused
    assert _verify(client, "000000" if code != "000000" else "111111").status_code == 400
    # When the correct code is entered, the account becomes active and the patient can sign in
    assert _verify(client, code).status_code == 200
    assert login(client, email, NEW["password"])


def test_AT01b_expired_code_is_refused(client):
    email = NEW["email"].lower()
    client.post("/auth/register", json=NEW)
    code = SENT_CODES[email]
    _age_codes(11 * 60)  # the code is older than its 10-minute life
    assert _verify(client, code).status_code == 400


# US-02 -------------------------------------------------------------------------------------------
def test_AT02_patient_books_and_describes_problem(client, doctor, patient):
    """As a patient, I want to book a visit and describe my problem in my own words.
    Criteria: only free slots within 30 days shown; chat answers saved with the appointment; status REQUESTED."""
    set_hours(client, doctor)
    free = slots(client, patient)
    assert free
    # Only slots within the next 30 days are offered
    now = datetime.now(timezone.utc)
    assert all(now < datetime.fromisoformat(s["start_at"]) <= now + timedelta(days=31) for s in free)
    # When the patient books with their own words and chat answers
    r = book(client, patient, free[0]["start_at"], reason="Headache and fever since Monday",
             answers={"severity": "moderate"})
    assert r.status_code == 201, r.text
    a = r.json()
    # Then the appointment is REQUESTED and the slot is no longer free
    assert a["status"] == "REQUESTED"
    assert free[0]["start_at"] not in {s["start_at"] for s in slots(client, patient)}
    # And the doctor sees the patient's words and answers with the appointment
    vi = client.get(f"/appointments/{a['id']}/intake", headers=doctor).json()
    assert "Headache and fever since Monday" in str(vi) and "moderate" in str(vi)


# US-03 -------------------------------------------------------------------------------------------
def test_AT03_dangerous_symptoms_show_emergency_message(client, patient, doctor):
    """As a patient, I want to be warned if my symptoms are dangerous.
    Criteria: any warning sign shows the 108 / emergency message before continuing."""
    out = talk(client, patient, "I have chest pain right now and I'm sweating")
    assert out["red_flag_triggered"] and "108" in out["assistant_message"]
    assert out["done"] and out["quick_replies"] == []  # the chat stops instead of continuing
    # A warning sign ticked at booking also alerts the doctor as urgent
    set_hours(client, doctor)
    a = book(client, patient, slots(client, patient)[0]["start_at"], reason="Chest pain",
             answers={"red_flags": ["CHEST_PAIN_SWEATING"]}).json()
    assert client.get(f"/appointments/{a['id']}/intake", headers=doctor).json()["urgent"]


# US-04 -------------------------------------------------------------------------------------------
def test_AT04_patient_controls_which_doctors_see_records(client, doctor, patient):
    """As a patient, I want to choose which doctors can see my records.
    Criteria: grant / revoke works at once; doctor without consent gets access denied."""
    assert client.get("/patients/P001/records", headers=doctor).status_code == 200
    # When the patient revokes consent, access is denied immediately
    assert client.delete("/patients/P001/consent/D001", headers=patient).status_code == 200
    r = client.get("/patients/P001/records", headers=doctor)
    assert r.status_code == 403 and r.json()["detail"]["access"]["consent"] is False
    # When the patient grants it again, access works immediately
    assert client.post("/patients/P001/consent/D001", headers=patient).status_code == 200
    assert client.get("/patients/P001/records", headers=doctor).status_code == 200


# US-05 -------------------------------------------------------------------------------------------
def test_AT05_patient_uploads_reports(client, patient):
    """As a patient, I want to upload old reports so my doctor can read them.
    Criteria: PDF/PNG/JPEG under 10 MB accepted; non-medical files rejected; PDF becomes searchable by the AI."""
    r = upload(client, patient)
    assert r.status_code == 201, r.text
    d = r.json()["document"]
    assert d["extraction_status"] == "EXTRACTED" and d["index_status"] == "INDEXED"  # searchable by the AI
    # A non-medical file is rejected
    r = _upload(client, patient, _pdf("CURRICULUM VITAE", "Rahul Sharma", "Software Engineer", "Skills: Python, React"))
    assert r.status_code == 422 and r.json()["detail"]["code"] == "NOT_A_MEDICAL_DOCUMENT"
    # A file over 10 MB is rejected
    big = b"%PDF-1.4\n" + b"0" * (10 * 1024 * 1024 + 10)
    assert upload(client, patient, data=big).status_code in (413, 422)
    # A file that only pretends to be a PDF (wrong first bytes) is rejected
    assert upload(client, patient, data=b"MZ\x90\x00 not really a pdf").status_code in (415, 422)


# US-06 -------------------------------------------------------------------------------------------
def test_AT06_doctor_sees_whole_history_in_one_place(client, doctor, doctor2):
    """As a doctor, I want to see all of a patient's history in one place.
    Criteria: workspace shows records, timeline, medicines, test reports, intake and documents after access check."""
    paths = ("/patients/P001", "/patients/P001/records", "/patients/P001/timeline", "/patients/P001/history",
             "/patients/P001/documents", "/patients/P001/intake")
    for path in paths:
        r = client.get(path, headers=doctor)
        assert r.status_code == 200, (path, r.text)
    text = " ".join(str(client.get(p, headers=doctor).json()) for p in paths)
    assert "Amlodipine" in text and "Essential hypertension" in text  # medicines and diagnoses
    # A doctor without access sees none of it
    assert client.get("/patients/P003/records", headers=doctor2).status_code == 403  # D002: no consent for P003


# US-07 -------------------------------------------------------------------------------------------
def test_AT07_ai_summary_has_sources(client, doctor, fake_llm):
    """As a doctor, I want a short AI summary with sources so I can trust it.
    Criteria: every claim has an [S#] citation linking to a record of this patient only."""
    r = client.post("/ai/patients/P001/summary", headers=doctor)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["sources"]
    for s in body["sources"]:
        assert s["date"] and s["record_type"] and (s["record_id"] or s["document_id"])
    q = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What previous consultations are recorded?"}).json()
    cited = {s["ref"] for s in q["sources"]}
    assert cited and all(f"[{ref}]" in q["answer"] for ref in cited)
    # Only this patient's data reached the AI
    assert "Priya Shah" not in fake_llm.all_prompts and "Aman Patel" not in fake_llm.all_prompts


# US-08 -------------------------------------------------------------------------------------------
def test_AT08_risk_scores_from_reports(client, doctor):
    """As a doctor, I want risk scores computed from the reports.
    Criteria: eGFR, FIB-4, anaemia, glycaemia, ASCVD and heart-model results shown with missing inputs listed."""
    r = analyze(client, doctor)
    assert r.status_code == 200, r.text
    sc = by_id(r.json())
    assert {"egfr", "fib4", "anaemia", "glycaemia"} <= set(sc)
    assert any(k.startswith("ascvd") or k == "pce" for k in sc) and any("cad" in k or "heart" in k for k in sc)
    assert sc["anaemia"]["status"] == "ok" and sc["glycaemia"]["status"] == "ok"
    # Missing inputs are listed instead of guessed
    assert sc["fib4"]["status"] == "needs_input" and {m["name"] for m in sc["fib4"]["missing"]} == {"ast", "alt"}
    assert sc["egfr"]["status"] == "needs_input" and sc["egfr"]["result"] is None


# US-09 -------------------------------------------------------------------------------------------
def test_AT09_unsafe_medicine_combination_warning(client, doctor):
    """As a doctor, I want to be warned about unsafe medicine combinations.
    Criteria: matching rules shown with severity and source citation."""
    a = analyze(client, doctor, proposed_medications=["Simvastatin 40 mg"]).json()
    inter = a["medication_safety"]["interactions"]
    assert inter and inter[0]["involves_proposed"]
    assert inter[0]["severity"] and (inter[0].get("source") or inter[0].get("citation") or inter[0].get("reference"))


# US-10 -------------------------------------------------------------------------------------------
def test_AT10_doctor_working_hours_and_time_off(client, doctor, patient):
    """As a doctor, I want to set my working hours so patients book only free slots.
    Criteria: weekly availability and time off respected by the slot list."""
    hours = [{"weekday": d, "start_time": "10:00", "end_time": "12:00", "slot_minutes": 30, "timezone": "Asia/Kolkata"}
             for d in range(7)]
    set_hours(client, doctor, hours)
    ist = timezone(timedelta(hours=5, minutes=30))
    free = slots(client, patient)
    assert free and all("10:00" <= datetime.fromisoformat(s["start_at"]).astimezone(ist).strftime("%H:%M") < "12:00"
                        for s in free)
    # Time off removes that day's slots
    day = datetime.fromisoformat(free[0]["start_at"]).astimezone(ist).date()
    assert client.post("/doctors/me/time-off", headers=doctor,
                       json={"start_date": day.isoformat(), "end_date": day.isoformat()}).status_code == 201
    assert all(datetime.fromisoformat(s["start_at"]).astimezone(ist).date() != day for s in slots(client, patient))


# US-11 -------------------------------------------------------------------------------------------
def test_AT11_reception_checks_in_with_vitals(client):
    """As a receptionist, I want to check patients in with their vitals.
    Criteria: only today's visits shown; vitals saved; no access to medical records."""
    today = make_appt()
    tomorrow = make_appt(starts_in=24 * 60 + 5, patient_id="P003")
    rh = reception(client)
    shown = {a["id"] for a in client.get("/reception/appointments", headers=rh, params=TZ).json()["appointments"]}
    assert today in shown and tomorrow not in shown
    r = client.post(f"/reception/appointments/{today}/check-in", headers=rh, params=TZ,
                    json={"symptoms": "Fever", "systolic_bp": 118, "diastolic_bp": 76, "pulse": 96, "temperature_c": 38.6, "spo2": 98})
    assert r.status_code == 201, r.text
    row = next(a for a in client.get("/reception/appointments", headers=rh, params=TZ).json()["appointments"] if a["id"] == today)
    assert row["checked_in"] and row["vitals"][0]["pulse"] == 96
    # No access to medical records
    assert client.get("/patients/P002/records", headers=rh).status_code == 403
    assert client.post("/ai/patients/P002/summary", headers=rh).status_code == 403


# US-12 -------------------------------------------------------------------------------------------
def test_AT12_doctor_applies_online(client, admin):
    """As an applicant doctor, I want to apply online with my documents.
    Criteria: application status visible; admin decision e-mailed; set-password link works for 48 h."""
    r = apply(client)
    assert r.status_code == 201, r.text
    ref = r.json()["reference"]
    st = client.get("/doctor-applications/status", params={"reference": ref, "email": FIELDS["email"]})
    assert st.status_code == 200 and st.json()["status"]
    assert client.post(f"/admin/doctor-applications/{ref}/approve", headers=admin, json={"note": "Checked"}).status_code == 200
    token = last_link("/set-password")  # the decision e-mail carries the set-password link
    assert client.post("/auth/set-password", json={"token": token, "password": "menon2026x"}).status_code == 200
    me = client.get("/users/me", headers=login(client, FIELDS["email"], "menon2026x")).json()
    assert me["role"] == "DOCTOR"


# US-13 -------------------------------------------------------------------------------------------
def test_AT13_unverified_doctor_is_denied(client, admin):
    """As an admin, I want to verify doctors before they see patients.
    Criteria: unverified doctors are denied patient access."""
    h = login(client, "vikram@ddht.demo", "doctor123")  # D003, PENDING
    r = client.get("/patients/P003/records", headers=h)
    assert r.status_code == 403 and "verified" in r.json()["detail"]["reason"]
    assert client.post("/admin/doctors/D003/verify", headers=admin, json={"status": "VERIFIED"}).status_code == 200
    assert client.get("/patients/P003/records", headers=h).status_code == 200


# US-14 -------------------------------------------------------------------------------------------
def test_AT14_admin_sees_who_accessed_which_patient(client, admin, doctor2):
    """As an admin, I want to see who accessed which patient.
    Criteria: audit log lists user, patient, action, result, reason and time with filters."""
    client.get("/patients/P003/records", headers=doctor2)  # a denied attempt
    rows = logs(client, admin, patient_id="P003")
    assert rows and all(r["patient_id"] == "P003" for r in rows)
    row = rows[0]
    for field in ("action", "result", "reason", "patient_id"):
        assert field in row, field
    assert row["user_role"] and row["timestamp"]
    denied = logs(client, admin, result="DENIED")
    assert denied and all(r["result"] == "DENIED" for r in denied)
    # A doctor only sees their own entries, never the whole log
    mine = client.get("/access-logs", headers=doctor2).json()
    assert mine and all(r["user_role"] == "DOCTOR" for r in mine)
    assert len(mine) < len(client.get("/access-logs", headers=admin).json())
