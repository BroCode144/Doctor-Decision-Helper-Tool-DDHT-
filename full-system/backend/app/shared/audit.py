"""Audit logging.

Audit rows are written in their own short-lived session so they are persisted
even when the surrounding request is rejected or its transaction rolls back
(e.g. an ACCESS_DENIED followed by a 403). Document contents are never logged.
"""

import logging

from fastapi import Request

from app.db import session as db_session
from app.models import AccessLog, User

log = logging.getLogger("ddht.audit")


class Action:
    LOGIN_SUCCESS = "LOGIN_SUCCESS"
    LOGIN_FAILURE = "LOGIN_FAILURE"
    LOGOUT = "LOGOUT"
    USER_REGISTERED = "USER_REGISTERED"
    EMAIL_CODE_SENT = "EMAIL_CODE_SENT"
    EMAIL_VERIFIED = "EMAIL_VERIFIED"
    EMAIL_CODE_FAILED = "EMAIL_CODE_FAILED"
    PASSWORD_RESET_REQUESTED = "PASSWORD_RESET_REQUESTED"
    PASSWORD_RESET = "PASSWORD_RESET"
    PASSWORD_RESET_FAILED = "PASSWORD_RESET_FAILED"
    ACCESS_GRANTED = "ACCESS_GRANTED"
    ACCESS_DENIED = "ACCESS_DENIED"
    CONSENT_GRANTED = "CONSENT_GRANTED"
    CONSENT_REVOKED = "CONSENT_REVOKED"
    CONSENT_REQUESTED = "CONSENT_REQUESTED"
    CONSENT_REQUEST_DECLINED = "CONSENT_REQUEST_DECLINED"
    CHECK_IN_RECORDED = "CHECK_IN_RECORDED"
    SYMPTOMS_ADDED = "SYMPTOMS_ADDED"
    RECORD_VIEWED = "RECORD_VIEWED"
    RECORD_CREATED = "RECORD_CREATED"
    RECORD_STATUS_CHANGED = "RECORD_STATUS_CHANGED"
    DOCUMENT_UPLOADED = "DOCUMENT_UPLOADED"
    DOCUMENT_UPLOAD_REJECTED = "DOCUMENT_UPLOAD_REJECTED"
    DOCUMENT_VIEWED = "DOCUMENT_VIEWED"
    DOCUMENT_DELETED = "DOCUMENT_DELETED"
    AI_QUERY = "AI_QUERY"
    AI_SUMMARY = "AI_SUMMARY"
    REPORT_COMPARISON = "REPORT_COMPARISON"
    DOCTOR_VERIFIED = "DOCTOR_VERIFIED"
    APPOINTMENT_REQUESTED = "APPOINTMENT_REQUESTED"
    APPOINTMENT_CONFIRMED = "APPOINTMENT_CONFIRMED"
    APPOINTMENT_RESCHEDULED = "APPOINTMENT_RESCHEDULED"
    APPOINTMENT_CANCELLED = "APPOINTMENT_CANCELLED"
    AVAILABILITY_UPDATED = "AVAILABILITY_UPDATED"
    CONSULTATION_COMPLETED = "CONSULTATION_COMPLETED"
    CONSULTATION_NO_SHOW = "CONSULTATION_NO_SHOW"
    VISIT_RECORDED = "VISIT_RECORDED"
    ADMIN_OPERATION = "ADMIN_OPERATION"


class Result:
    SUCCESS = "SUCCESS"
    DENIED = "DENIED"
    FAILURE = "FAILURE"


def audit(
    action: str,
    result: str,
    *,
    user: User | None = None,
    user_email: str | None = None,
    patient_id: str | None = None,
    resource_type: str | None = None,
    resource_id: str | None = None,
    reason: str | None = None,
    request: Request | None = None,
) -> None:
    ip = request.client.host if request is not None and request.client else None
    entry = AccessLog(
        user_id=user.id if user else None,
        user_role=user.role.value if user else None,
        user_email=user.email if user else user_email,
        action=action,
        result=result,
        patient_id=patient_id,
        resource_type=resource_type,
        resource_id=resource_id,
        reason=(reason or None) and reason[:1000],
        ip_address=ip,
    )
    try:
        with db_session.SessionLocal() as s:
            s.add(entry)
            s.commit()
    except Exception:  # never let audit failure leak a stack trace, but make it loud
        log.exception("FAILED TO WRITE AUDIT LOG action=%s result=%s", action, result)
        raise
