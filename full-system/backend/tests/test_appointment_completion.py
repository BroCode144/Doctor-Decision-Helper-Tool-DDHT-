"""After an appointment: the assigned doctor marks it completed (records a previous visit) or a no-show."""

from datetime import datetime, timedelta, timezone

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import Appointment, AppointmentStatus, DoctorPatientRelationship, Patient
from tests.conftest import logs


def make_appt(patient_id="P003", doctor_id="D001", starts_in=-30, minutes=20, status=AppointmentStatus.CONFIRMED):
    start = datetime.now(timezone.utc) + timedelta(minutes=starts_in)
    with SessionLocal() as db:
        a = Appointment(patient_id=patient_id, doctor_id=doctor_id, start_at=start, end_at=start + timedelta(minutes=minutes),
                        status=status, reason="Fictional test visit", patient_timezone="Asia/Kolkata",
                        created_by_user_id=db.get(Patient, patient_id).user_id)
        db.add(a)
        db.commit()
        return a.id


def relationship(doctor_id="D001", patient_id="P003"):
    with SessionLocal() as db:
        return db.scalar(select(DoctorPatientRelationship).where(DoctorPatientRelationship.doctor_id == doctor_id,
                                                                 DoctorPatientRelationship.patient_id == patient_id))


def test_doctor_marks_completed_and_a_visit_is_recorded(client, doctor, patient3, admin):
    assert relationship() is None
    appt = make_appt()
    a = next(x for x in client.get("/appointments", headers=doctor).json() if x["id"] == appt)
    assert a["can_complete"] and a["can_mark_no_show"]  # started, still confirmed: shown so the doctor can close it
    assert "can_join" not in a and "video" not in a
    r = client.post(f"/appointments/{appt}/complete", headers=doctor)
    assert r.status_code == 200 and r.json()["status"] == "COMPLETED"
    rel = relationship()
    assert rel and rel.visit_count == 1 and rel.has_previous_visit
    assert logs(client, admin, action="CONSULTATION_COMPLETED")[0]["resource_id"] == appt
    assert logs(client, admin, action="VISIT_RECORDED")
    assert "Consultation completed" in [n["title"] for n in client.get("/notifications", headers=patient3).json()["items"]]
    assert client.post(f"/appointments/{appt}/complete", headers=doctor).status_code == 409  # only once


def test_completion_records_the_visit_but_consent_still_decides_access(client, doctor, patient3):
    """Seed: P003 consented to D001 but was never seen. Completion adds the visit; revoking consent removes access."""
    assert client.get("/patients/P003/access", headers=doctor).json()["access"]["previous_visit"] is False
    client.post(f"/appointments/{make_appt()}/complete", headers=doctor)
    assert client.get("/patients/P003/access", headers=doctor).json()["access"]["previous_visit"] is True
    assert client.get("/patients/P003/records", headers=doctor).status_code == 200
    assert client.delete("/patients/P003/consent/D001", headers=patient3).status_code == 200
    r = client.get("/patients/P003/records", headers=doctor)
    assert r.status_code == 403 and r.json()["detail"]["access"]["previous_visit"] is True


def test_only_the_assigned_doctor_after_the_start_can_close_an_appointment(client, doctor, doctor2, patient3, admin):
    future = make_appt(starts_in=60)
    assert client.post(f"/appointments/{future}/complete", headers=doctor).json()["detail"]["code"] == "NOT_STARTED"
    assert client.post(f"/appointments/{future}/no-show", headers=doctor).json()["detail"]["code"] == "NOT_STARTED"
    appt = make_appt()
    assert client.post(f"/appointments/{appt}/complete", headers=patient3).status_code == 403   # patient cannot
    for outsider in (doctor2, admin):
        assert client.post(f"/appointments/{appt}/complete", headers=outsider).status_code == 404
    requested = make_appt(patient_id="P002", starts_in=-90, status=AppointmentStatus.REQUESTED)
    assert client.post(f"/appointments/{requested}/complete", headers=doctor).json()["detail"]["code"] == "INVALID_STATE"


def test_no_show_records_no_visit(client, doctor, admin):
    appt = make_appt()
    r = client.post(f"/appointments/{appt}/no-show", headers=doctor)
    assert r.status_code == 200 and r.json()["status"] == "NO_SHOW"
    assert relationship() is None
    assert logs(client, admin, action="CONSULTATION_NO_SHOW")[0]["resource_id"] == appt


def test_video_endpoints_are_gone(client, doctor):
    appt = make_appt()
    for path in (f"/appointments/{appt}/video/join", f"/appointments/{appt}/video/joined", f"/appointments/{appt}/end"):
        assert client.post(path, headers=doctor).status_code in (404, 405)
    assert client.get("/video/status", headers=doctor).status_code == 404
