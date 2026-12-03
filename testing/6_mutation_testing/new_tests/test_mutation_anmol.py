"""Extra tests for the patient consent screen (records/router.py `_consent_view`).

Written after mutation testing showed that the existing tests opened the consent screen
but never checked WHICH doctors are listed or WHAT each row says.
"""

from datetime import date

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import (ConsentStatus, Doctor, DoctorPatientRelationship, PatientDoctorConsent,
                        VerificationStatus)
from app.modules.records.router import _consent_view


def _rows(pid):
    with SessionLocal() as db:
        return _consent_view(db, pid)


def _ids(rows):
    return [r["doctor"]["id"] for r in rows]


def _iso(dt):
    return dt.isoformat() if dt else None


def _expected_times(pid, did):
    with SessionLocal() as db:
        c = db.scalar(select(PatientDoctorConsent).where(
            PatientDoctorConsent.patient_id == pid, PatientDoctorConsent.doctor_id == did))
        return (_iso(c.granted_at), _iso(c.revoked_at)) if c else (None, None)


def test_patient_sees_exact_rows_through_the_api(client, patient):
    r = client.get("/patients/P001/consent", headers=patient)
    assert r.status_code == 200
    rows = r.json()
    assert _ids(rows) == ["D001", "D002"]  # pending D003 has no link to P001, so it is hidden
    d1, d2 = rows
    assert d1["doctor"] == {"id": "D001", "name": "Dr. Raj Mehta", "specialization": "General Physician",
                            "hospital": "City Care Hospital", "verification_status": "VERIFIED"}
    assert d2["doctor"] == {"id": "D002", "name": "Dr. Anjali Shah", "specialization": "Cardiologist",
                            "hospital": "Sunrise Multispecialty Hospital", "verification_status": "VERIFIED"}
    assert (d1["previous_visit"], d1["first_visit_date"], d1["last_visit_date"]) == (True, "2026-03-14", "2026-08-25")
    assert (d2["previous_visit"], d2["first_visit_date"], d2["last_visit_date"]) == (True, "2026-04-18", "2026-04-18")
    for row in rows:
        assert row["consent_status"] == "GRANTED"
        assert (row["granted_at"], row["revoked_at"]) == _expected_times("P001", row["doctor"]["id"])
        assert row["granted_at"] is not None and row["revoked_at"] is None
        assert row["has_access"] is True and row["access_reason"] is None


def test_revoked_consent_row(client):
    rows = _rows("P002")
    assert _ids(rows) == ["D001", "D002"]
    d1 = rows[0]
    assert d1["consent_status"] == "REVOKED"
    assert (d1["granted_at"], d1["revoked_at"]) == _expected_times("P002", "D001")
    assert d1["revoked_at"] is not None
    assert d1["has_access"] is False
    assert d1["access_reason"] == "Patient has not authorized this doctor."
    assert rows[1]["consent_status"] == "GRANTED" and rows[1]["has_access"] is True


def test_verified_doctor_without_any_link_is_listed_as_not_granted(client):
    rows = _rows("P003")
    assert _ids(rows) == ["D001", "D002", "D003"]
    d2 = rows[1]
    assert d2["previous_visit"] is False
    assert (d2["first_visit_date"], d2["last_visit_date"]) == (None, None)
    assert (d2["consent_status"], d2["granted_at"], d2["revoked_at"]) == ("NOT_GRANTED", None, None)
    assert d2["has_access"] is False
    assert d2["access_reason"] == "Patient has not authorized this doctor."
    # P003 has consent for D001 but never visited: dates stay empty, access is still granted
    d1 = rows[0]
    assert (d1["previous_visit"], d1["first_visit_date"], d1["last_visit_date"]) == (False, None, None)
    assert d1["consent_status"] == "GRANTED" and d1["has_access"] is True
    # pending D003 is shown because P003 has a visit and consent, but it gives no access
    d3 = rows[2]
    assert d3["doctor"]["verification_status"] == "PENDING"
    assert d3["previous_visit"] is True and d3["first_visit_date"] == "2026-05-05"
    assert d3["consent_status"] == "GRANTED" and d3["has_access"] is False
    assert d3["access_reason"]


def test_pending_doctor_with_only_a_visit_is_shown(client):
    with SessionLocal() as db:
        db.add(DoctorPatientRelationship(doctor_id="D003", patient_id="P001", first_visit_date=date(2026, 1, 2),
                                         last_visit_date=date(2026, 1, 9), visit_count=2))
        db.commit()
    rows = _rows("P001")
    assert _ids(rows) == ["D001", "D002", "D003"]
    d3 = rows[2]
    assert (d3["previous_visit"], d3["first_visit_date"], d3["last_visit_date"]) == (True, "2026-01-02", "2026-01-09")
    assert (d3["consent_status"], d3["granted_at"], d3["revoked_at"]) == ("NOT_GRANTED", None, None)
    assert d3["has_access"] is False


def test_pending_doctor_with_only_consent_is_shown(client):
    with SessionLocal() as db:
        db.add(PatientDoctorConsent(patient_id="P002", doctor_id="D003", status=ConsentStatus.GRANTED))
        db.commit()
    rows = _rows("P002")
    assert _ids(rows) == ["D001", "D002", "D003"]
    d3 = rows[2]
    assert d3["previous_visit"] is False and d3["consent_status"] == "GRANTED"
    assert d3["granted_at"] is None  # stored without a time, so none is shown
    assert d3["has_access"] is False


def test_pending_doctor_without_links_is_hidden_and_verified_ones_are_not(client):
    with SessionLocal() as db:
        d3 = db.get(Doctor, "D003")
        d3.verification_status = VerificationStatus.VERIFIED
        db.commit()
    assert _ids(_rows("P001")) == ["D001", "D002", "D003"]  # verified now, so listed even without links
    with SessionLocal() as db:
        db.get(Doctor, "D003").verification_status = VerificationStatus.PENDING
        db.commit()
    assert _ids(_rows("P001")) == ["D001", "D002"]


def test_doctor_without_hospital_shows_none(client):
    with SessionLocal() as db:
        d = db.get(Doctor, "D002")
        d.hospital_id = None
        db.commit()
    row = [r for r in _rows("P001") if r["doctor"]["id"] == "D002"][0]
    assert row["doctor"]["hospital"] is None
