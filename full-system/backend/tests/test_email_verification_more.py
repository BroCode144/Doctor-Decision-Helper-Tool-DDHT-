"""Unit tests (white box) for email codes, sign-in, passwords, the audit log, appointments and the admin API.

Files under test: app/modules/auth/email_verification.py, app/modules/auth/router.py, app/core/security.py,
app/shared/audit.py, app/modules/appointments/router.py, app/modules/admin/router.py (Nena).
No real email is sent: SMTP is replaced by a fake.
"""

import smtplib
from datetime import timedelta
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from app.core.errors import AppError
from app.core.security import hash_password, verify_password
from app.db.session import SessionLocal
from app.models import User
from app.modules.auth import email_verification as ev
from app.modules.auth.email_verification import _send as real_send  # imported before the test fixture replaces it
from app.shared import audit as audit_mod
from tests.conftest import SENT_CODES
from tests.test_appointments import book, set_hours, slots

NEW_PATIENT = {"email": "new.tester@ddht.demo", "password": "secret123", "full_name": "Test Patient",
               "role": "PATIENT"}


def _sign_up(client):
    r = client.post("/auth/register", json=NEW_PATIENT)
    assert r.status_code == 201 and r.json()["needs_verification"] is True
    return r


# --- Sending the code email (_send) ---------------------------------------------------------------------
class FakeSMTP:
    sent, fail = [], False

    def __init__(self, host, port, timeout):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def starttls(self):
        pass

    def login(self, user, password):
        if FakeSMTP.fail:
            raise smtplib.SMTPServerDisconnected("gone")

    def send_message(self, msg):
        FakeSMTP.sent.append(msg)


def _smtp(monkeypatch, configured=True, fail=False):
    monkeypatch.setattr(ev, "email_configured", lambda: configured)
    monkeypatch.setattr(ev, "get_settings", lambda: SimpleNamespace(
        smtp_from_name="DDHT", smtp_user="ddht@example.com", smtp_password="app pass", smtp_host="smtp.test", smtp_port=587))
    monkeypatch.setattr(ev.smtplib, "SMTP", FakeSMTP)
    FakeSMTP.sent, FakeSMTP.fail = [], fail


def test_without_email_settings_the_code_is_only_logged(monkeypatch):
    _smtp(monkeypatch, configured=False)
    assert real_send("a@b.test", "Asha", "123456") is False
    assert FakeSMTP.sent == []


@pytest.mark.parametrize("purpose, subject", [("verify", "Your DDHT code: 123456"),
                                              ("reset", "Your DDHT password reset code: 123456")])
def test_code_email_is_sent(monkeypatch, purpose, subject):
    _smtp(monkeypatch)
    assert real_send("a@b.test", "Asha", "123456", purpose) is True
    assert FakeSMTP.sent[0]["Subject"] == subject


def test_email_failure_gives_a_clear_503(monkeypatch):
    _smtp(monkeypatch, fail=True)
    with pytest.raises(AppError) as e:
        real_send("a@b.test", "Asha", "123456")
    assert e.value.status_code == 503 and e.value.code == "EMAIL_NOT_SENT"


def test_too_many_codes_in_an_hour_is_refused(client, monkeypatch):
    monkeypatch.setattr(ev, "MAX_PER_HOUR", 0)
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "patient@ddht.demo"))
        with pytest.raises(AppError) as e:
            ev.issue(db, u, "reset")
    assert e.value.code == "TOO_MANY_CODES"


# --- Sign-in before confirming the email ----------------------------------------------------------------
def test_signing_in_unconfirmed_sends_a_fresh_code(client, monkeypatch):
    _sign_up(client)
    monkeypatch.setattr(ev, "RESEND_AFTER", timedelta(0))  # allow a new code straight away
    r = client.post("/auth/login", json={"email": NEW_PATIENT["email"], "password": NEW_PATIENT["password"]})
    assert r.status_code == 403 and r.json()["detail"]["code"] == "EMAIL_NOT_VERIFIED"
    assert r.json()["detail"]["email_sent"] is True  # a fresh code went out (the fixture captured it)


@pytest.mark.parametrize("path, body", [
    ("/auth/login", {"email": NEW_PATIENT["email"], "password": NEW_PATIENT["password"]}),
    ("/auth/resend-code", {"email": NEW_PATIENT["email"]}),
])
def test_email_outage_is_not_hidden(client, monkeypatch, path, body):
    _sign_up(client)

    def down(*a, **k):
        raise AppError(503, "EMAIL_NOT_SENT", "Email is down.")

    monkeypatch.setattr(ev, "issue", down)
    r = client.post(path, json=body)
    assert r.status_code == 503 and r.json()["detail"]["code"] == "EMAIL_NOT_SENT"


def test_forgot_password_does_not_hide_an_email_outage(client, monkeypatch):
    def down(*a, **k):
        raise AppError(503, "EMAIL_NOT_SENT", "Email is down.")

    monkeypatch.setattr(ev, "issue", down)
    r = client.post("/auth/forgot-password", json={"email": "patient@ddht.demo"})
    assert r.status_code == 503


def test_deactivated_account_cannot_finish_sign_up(client):
    _sign_up(client)
    with SessionLocal() as db:
        db.scalar(select(User).where(User.email == NEW_PATIENT["email"])).is_active = False
        db.commit()
    r = client.post("/auth/verify-email", json={"email": NEW_PATIENT["email"], "code": SENT_CODES[NEW_PATIENT["email"]]})
    assert r.status_code == 403 and r.json()["detail"]["code"] == "ACCOUNT_INACTIVE"


# --- security.py ----------------------------------------------------------------------------------------
def test_password_is_stored_as_a_hash_and_bad_hashes_never_match():
    h = hash_password("Str0ng!pass")
    assert h != "Str0ng!pass" and h.startswith("$2")
    assert verify_password("Str0ng!pass", h) is True
    assert verify_password("Str0ng!pass", "not-a-bcrypt-hash") is False


# --- audit.py -------------------------------------------------------------------------------------------
def test_audit_failure_is_loud_not_silent(monkeypatch):
    def broken_session():
        raise RuntimeError("database gone")

    monkeypatch.setattr(audit_mod.db_session, "SessionLocal", broken_session)
    with pytest.raises(RuntimeError):
        audit_mod.audit(audit_mod.Action.LOGIN_SUCCESS, audit_mod.Result.SUCCESS, user_email="x@y.test")


# --- appointments/router.py -----------------------------------------------------------------------------
def test_doctor_reads_and_removes_own_time_off(client, doctor, doctor2):
    set_hours(client, doctor)
    r = client.post("/doctors/me/time-off", headers=doctor, json={"start_date": "2026-12-24", "end_date": "2026-12-26"})
    off_id = r.json()["id"]
    mine = client.get("/doctors/me/availability", headers=doctor).json()
    assert mine["weekly_hours"] and any(t["id"] == off_id for t in mine["time_off"])
    assert client.delete(f"/doctors/me/time-off/{off_id}", headers=doctor2).status_code == 404  # not theirs
    assert client.delete(f"/doctors/me/time-off/{off_id}", headers=doctor).json() == {"message": "Time off removed."}


def test_appointment_update_must_be_exactly_one_change(client, doctor, patient):
    set_hours(client, doctor)
    s = slots(client, patient)
    appt = book(client, patient, s[0]["start_at"]).json()
    both = client.patch(f"/appointments/{appt['id']}", headers=doctor, json={"status": "CONFIRMED", "start_at": s[1]["start_at"]})
    assert both.status_code == 422 and both.json()["detail"]["code"] == "ONE_CHANGE"
    none = client.patch(f"/appointments/{appt['id']}", headers=doctor, json={})
    assert none.status_code == 422 and none.json()["detail"]["code"] == "NOTHING_TO_UPDATE"


def test_unread_notifications_filter(client, doctor, patient):
    set_hours(client, doctor)
    book(client, patient, slots(client, patient)[0]["start_at"])
    items = client.get("/notifications", headers=doctor, params={"unread_only": True}).json()["items"]
    assert items and all(i["read"] is False for i in items)


# --- admin/router.py ------------------------------------------------------------------------------------
def test_admin_filters_and_lists(client, admin):
    assert all(r["result"] == "SUCCESS" for r in
               client.get("/access-logs", headers=admin, params={"result": "SUCCESS"}).json())
    assert {"H001", "H002"} <= {h["id"] for h in client.get("/hospitals", headers=admin).json()}
    rels = client.get("/admin/relationships", headers=admin).json()
    assert {"doctor_id": "D001", "patient_id": "P001"}.items() <= rels[0].items()


@pytest.mark.parametrize("method, path, body, code", [
    ("get", "/admin/users?role=WIZARD", None, "INVALID_ROLE"),
    ("patch", "/admin/users/NOPE/status", {"is_active": False}, "USER_NOT_FOUND"),
    ("get", "/admin/doctors?status=MAYBE", None, "INVALID_STATUS"),
    ("post", "/admin/doctors/D999/verify", {"status": "VERIFIED"}, "DOCTOR_NOT_FOUND"),
    ("post", "/admin/relationships", {"doctor_id": "D999", "patient_id": "P001", "visit_date": "2026-09-01"}, "DOCTOR_NOT_FOUND"),
    ("post", "/admin/relationships", {"doctor_id": "D001", "patient_id": "P999", "visit_date": "2026-09-01"}, "PATIENT_NOT_FOUND"),
])
def test_admin_bad_requests_are_explained(client, admin, method, path, body, code):
    r = getattr(client, method)(path, headers=admin, **({"json": body} if body else {}))
    assert r.json()["detail"]["code"] == code
