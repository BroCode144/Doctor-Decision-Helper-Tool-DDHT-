"""Unit tests (white box) for error handling, login checks, demo data setup and consent.

Files under test: app/core/errors.py, app/core/deps.py, app/main.py, app/db/init_db.py,
app/modules/records/consent.py (Sahil).
"""

import sys
from datetime import datetime, timedelta, timezone

import jwt
import pytest
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy import select
from sqlalchemy.exc import OperationalError, SQLAlchemyError

from app.core.config import get_settings
from app.core.errors import AppError, forbidden, not_found, register_exception_handlers
from app.db import init_db
from app.db.session import SessionLocal
from app.models import Doctor, DoctorAvailability, User
from app.modules.records import consent as consent_svc


# --- app/core/errors.py: every error becomes {"detail": {"code", "message"}} ------------------------
@pytest.fixture()
def error_app():
    app = FastAPI()
    register_exception_handlers(app)

    @app.get("/http-dict")
    def http_dict():
        raise HTTPException(409, detail={"code": "CUSTOM", "message": "Already done."})

    @app.get("/db-down")
    def db_down():
        raise OperationalError("SELECT 1", {}, Exception("connection refused"))

    @app.get("/db-error")
    def db_error():
        raise SQLAlchemyError("constraint failed")

    @app.get("/crash")
    def crash():
        raise RuntimeError("boom")

    return TestClient(app, raise_server_exceptions=False)


def test_not_found_helper_builds_code_from_name():
    e = not_found("medical record")
    assert e.status_code == 404
    assert e.body() == {"detail": {"code": "MEDICAL_RECORD_NOT_FOUND", "message": "Medical record not found."}}


def test_forbidden_helper_keeps_extra_fields():
    e = forbidden("No consent.", code="NO_CONSENT", patient_id="P001")
    assert e.status_code == 403
    assert e.body()["detail"] == {"code": "NO_CONSENT", "message": "No consent.", "patient_id": "P001"}


def test_http_error_with_dict_detail_is_passed_through(error_app):
    r = error_app.get("/http-dict")
    assert r.status_code == 409
    assert r.json() == {"detail": {"code": "CUSTOM", "message": "Already done."}}


def test_database_down_returns_503_without_details(error_app):
    r = error_app.get("/db-down")
    assert r.status_code == 503
    assert r.json()["detail"]["code"] == "DATABASE_UNAVAILABLE"
    assert "connection refused" not in r.text


def test_other_database_error_returns_500(error_app):
    r = error_app.get("/db-error")
    assert r.status_code == 500 and r.json()["detail"]["code"] == "DATABASE_ERROR"


def test_unexpected_crash_never_shows_a_stack_trace(error_app):
    r = error_app.get("/crash")
    assert r.status_code == 500
    assert r.json()["detail"]["code"] == "INTERNAL_ERROR"
    assert "boom" not in r.text and "Traceback" not in r.text


# --- app/core/deps.py: login token checks -----------------------------------------------------------
def test_expired_login_token_is_refused(client):
    s = get_settings()
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "patient@ddht.demo"))
        past = datetime.now(timezone.utc) - timedelta(hours=2)
        token = jwt.encode({"sub": u.id, "role": "PATIENT", "tv": u.token_version, "iat": past,
                            "exp": past + timedelta(minutes=1)}, s.jwt_secret, algorithm=s.jwt_algorithm)
    r = client.get("/patients/P001", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 401 and r.json()["detail"]["code"] == "TOKEN_EXPIRED"


def test_deactivated_account_is_refused(client, patient):
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "patient@ddht.demo"))
        u.is_active = False
        db.commit()
    r = client.get("/patients/P001", headers=patient)
    assert r.status_code == 403 and r.json()["detail"]["code"] == "ACCOUNT_INACTIVE"


# --- app/main.py: /health ---------------------------------------------------------------------------
def test_health_reports_database_down(client, monkeypatch):
    import app.main as main

    class DeadEngine:
        def connect(self):
            raise OperationalError("SELECT 1", {}, Exception("down"))

    monkeypatch.setattr(main, "engine", DeadEngine())
    body = client.get("/health").json()
    assert body["status"] == "degraded" and body["database"] == "unavailable"


# --- app/db/init_db.py: demo data setup -------------------------------------------------------------
def test_demo_availability_is_added_once(client):
    with SessionLocal() as db:
        first = init_db.seed_demo_availability(db)
        again = init_db.seed_demo_availability(db)
        rows = db.scalars(select(DoctorAvailability).where(DoctorAvailability.doctor_id == "D002")).all()
    assert first == 8  # D001: 5 weekdays, D002: 3 weekdays
    assert again == 0  # already there, nothing added twice
    assert sorted(r.weekday for r in rows) == [0, 2, 4]


def test_demo_availability_skips_missing_doctor(client, monkeypatch):
    with SessionLocal() as db:
        real_get = db.get
        monkeypatch.setattr(db, "get", lambda model, key: None if model is Doctor and key == "D002" else real_get(model, key))
        assert init_db.seed_demo_availability(db) == 5  # only D001


def test_intake_demo_is_safe_to_run_twice(client):
    with SessionLocal() as db:
        assert init_db.seed_intake_demo(db) == []  # seed() already added everything


def test_main_on_existing_database_skips_seed(client, monkeypatch, capsys):
    monkeypatch.setattr(init_db, "run_migrations", lambda conn: None)
    monkeypatch.setattr(sys, "argv", ["init_db"])
    init_db.main()
    out = capsys.readouterr().out
    assert "skipping seed" in out
    assert "Added demo availability (8 weekly blocks)" in out
    assert "Tables in public schema:" in out


def test_main_with_reset_reseeds_from_empty(client, monkeypatch, capsys):
    from app.db.session import Base

    monkeypatch.setattr(init_db, "run_migrations", lambda conn: Base.metadata.create_all(conn))
    monkeypatch.setattr(sys, "argv", ["init_db", "--reset"])
    init_db.main()
    assert "Seeded fictional demo data." in capsys.readouterr().out
    with SessionLocal() as db:
        assert db.scalar(select(User).where(User.email == "doctor@ddht.demo")) is not None


# --- app/modules/records/consent.py -----------------------------------------------------------------
def test_granting_consent_to_unknown_doctor_is_404(client, patient):
    r = client.post("/patients/P001/consent/D999", headers=patient)
    assert r.status_code == 404 and r.json()["detail"]["code"] == "DOCTOR_NOT_FOUND"


def test_consent_request_for_unknown_patient_is_404(client):
    with SessionLocal() as db:
        with pytest.raises(AppError) as e:
            consent_svc.create_request(db, db.get(Doctor, "D001"), "P999", None)
    assert e.value.code == "PATIENT_NOT_FOUND"
