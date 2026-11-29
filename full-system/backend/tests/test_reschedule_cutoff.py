"""Patients can move a booking to another free time only until 6 hours before it starts; doctors any time before the
start. The booking answers and the intake chat move with it."""

from datetime import datetime, timedelta, timezone

from app.db.session import SessionLocal
from app.models import Appointment, IntakeRecord
from tests.test_appointments import ANSWERS, set_hours, slots


def _book(client, patient, start):
    r = client.post("/appointments", headers=patient, json={
        "doctor_id": "D001", "start_at": start, "reason": "Cough", "answers": ANSWERS,
        "intake": {"form": {"main_symptoms_narrative": "Cough", "cough": True, "consent_processing": True}}})
    assert r.status_code == 201, r.text
    return r.json()["id"]


def _starts_in(appt_id, hours):
    with SessionLocal() as db:
        a = db.get(Appointment, appt_id)
        length = a.end_at - a.start_at
        a.start_at = datetime.now(timezone.utc) + timedelta(hours=hours)
        a.end_at = a.start_at + length
        db.commit()


def test_patient_can_move_until_six_hours_before(client, doctor, patient):
    set_hours(client, doctor)
    free = [s["start_at"] for s in slots(client, patient)]
    appt = _book(client, patient, free[-1])
    _starts_in(appt, 24)
    card = client.get(f"/appointments/{appt}", headers=patient).json()
    assert card["can_reschedule"] and card["reschedule_until"]
    r = client.patch(f"/appointments/{appt}", headers=patient, json={"start_at": free[-2]})
    assert r.status_code == 200, r.text
    new = r.json()["id"]
    # the booking answers and the intake chat moved with it
    vi = client.get(f"/appointments/{new}/intake", headers=doctor).json()
    assert vi["answers"] and vi["intake_record"]
    with SessionLocal() as db:
        assert db.query(IntakeRecord).filter(IntakeRecord.appointment_id == appt).count() == 0


def test_too_late_for_the_patient_but_not_for_the_doctor(client, doctor, patient):
    set_hours(client, doctor)
    free = [s["start_at"] for s in slots(client, patient)]
    appt = _book(client, patient, free[-1])
    _starts_in(appt, 5)  # less than 6 hours away
    card = client.get(f"/appointments/{appt}", headers=patient).json()
    assert not card["can_reschedule"] and card["can_cancel"]
    r = client.patch(f"/appointments/{appt}", headers=patient, json={"start_at": free[-2]})
    assert r.status_code == 409 and r.json()["detail"]["code"] == "TOO_LATE_TO_RESCHEDULE"
    assert client.get(f"/appointments/{appt}", headers=doctor).json()["can_reschedule"]
    assert client.patch(f"/appointments/{appt}", headers=doctor, json={"start_at": free[-2]}).status_code == 200
