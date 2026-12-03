"""Extra tests for the doctor application emails (app/modules/doctors/doctor_mail.py, Alvitha).

Written after mutation testing showed that the existing tests checked THAT an email was sent, but not WHAT it says,
who it goes to, or how send() behaves in each branch. These tests compare every email word for word.

Equivalent mutants (no test can tell them apart from the real code, so none is written for them):
  - _hello: r"^\\s*dr..." -> r"^\\s*DR..." : the pattern is matched with re.I, so case does not matter.
  - send: msg["Subject"] -> msg["subject"] / msg["SUBJECT"], msg["From"] -> msg["from"] : email headers are
    case-insensitive, EmailMessage stores and sends them the same way.
  - send: write_text(encoding="utf-8") -> encoding="UTF-8" : the same codec.
"""

import logging
import re
import smtplib
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from app.modules.doctors import doctor_mail

TO = "new@doc.test"
FOOTER = "\n\nDDHT (university project; fictional demo data only)"


def _settings(monkeypatch, tmp_path, configured, outbox=None):
    s = SimpleNamespace(outbox_dir=outbox or tmp_path / "outbox", smtp_from_name="DDHT Team",
                        smtp_user=" ddht@example.com ", smtp_password=" abcd efgh ijkl ",
                        smtp_host="smtp.example.com", smtp_port=2525)
    monkeypatch.setattr(doctor_mail, "get_settings", lambda: s)
    monkeypatch.setattr(doctor_mail, "email_configured", lambda: configured)
    return s


def _outbox(s):
    files = sorted(s.outbox_dir.iterdir())
    return [(f.name, f.read_text(encoding="utf-8")) for f in files]


def _only_mail(s):
    """(to, subject, body) of the single email in the outbox."""
    (_, text), = _outbox(s)
    head, body = text.split("\n\n", 1)
    to_line, subject_line = head.split("\n")
    assert to_line.startswith("To: ") and subject_line.startswith("Subject: ")
    assert body.endswith(FOOTER + "\n")
    return to_line[4:], subject_line[9:], body[: -len(FOOTER + "\n")]


# --- _hello ----------------------------------------------------------------------------------------------
@pytest.mark.parametrize("name", ["Dr. Meera Rao", "dr Meera Rao", "DR. Meera Rao", "  Dr.   Meera Rao", "Meera Rao"])
def test_greeting_is_the_same_however_the_title_was_typed(name):
    assert doctor_mail._hello(name) == "Hello Dr. Meera Rao"


def test_name_that_only_starts_with_dr_letters_is_kept():
    assert doctor_mail._hello("Drishti Nair") == "Hello Dr. Drishti Nair"


# --- each email, word for word ---------------------------------------------------------------------------
def test_received_email(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    assert doctor_mail.received(TO, "Dr. Meera Rao", "APP-7") == "outbox"
    assert _only_mail(s) == (
        TO, "DDHT: application APP-7 received",
        "Hello Dr. Meera Rao,\n\nWe received your application to join DDHT as a doctor. Your reference is APP-7.\n\n"
        "Your documents are checked automatically first, then by our team. This usually takes 1-2 working days. "
        "We will email you when there is news. You can also check the status any time on the 'Check application "
        "status' page with your reference and email.")


def test_approved_email(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    link = "https://ddht.test/set-password?t=abc"
    assert doctor_mail.approved(TO, "Meera Rao", link) == "outbox"
    assert _only_mail(s) == (
        TO, "DDHT: you're approved, set your password",
        "Hello Dr. Meera Rao,\n\nYour DDHT doctor account has been approved.\n\nChoose your password here "
        f"(link valid for 48 hours, works once):\n{link}\n\nThen sign in with this email address. "
        "If the link has expired, use 'Send a new link' on that page.")


def test_rejected_email(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    assert doctor_mail.rejected(TO, "dr Meera Rao", "APP-7", "Registration number not found") == "outbox"
    assert _only_mail(s) == (
        TO, "DDHT: application APP-7 was not approved",
        "Hello Dr. Meera Rao,\n\nWe could not approve application APP-7.\n\nReason: Registration number not found\n\n"
        "If you think this is a mistake, you can apply again with the correct documents.")


def test_needs_info_email_with_a_note(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    link = "https://ddht.test/upload?t=xyz"
    assert doctor_mail.needs_info(TO, "Meera Rao", "APP-7", ["Degree certificate", "Council registration"],
                                  "The photo was blurred.", link) == "outbox"
    assert _only_mail(s) == (
        TO, "DDHT: application APP-7 needs another document",
        "Hello Dr. Meera Rao,\n\nTo continue with application APP-7, please upload:\n"
        "  - Degree certificate\n  - Council registration\n\n"
        "Note from our team: The photo was blurred.\n\n"
        f"Upload here (link valid for 7 days, works once):\n{link}")


@pytest.mark.parametrize("message", [None, ""])
def test_needs_info_email_without_a_note(monkeypatch, tmp_path, message):
    s = _settings(monkeypatch, tmp_path, configured=False)
    link = "https://ddht.test/upload?t=xyz"
    assert doctor_mail.needs_info(TO, "Meera Rao", "APP-7", ["Degree certificate"], message, link) == "outbox"
    to, subject, body = _only_mail(s)
    assert "Note from our team" not in body
    assert body == ("Hello Dr. Meera Rao,\n\nTo continue with application APP-7, please upload:\n"
                    "  - Degree certificate\n\n"
                    f"Upload here (link valid for 7 days, works once):\n{link}")


# --- send(): outbox branch -------------------------------------------------------------------------------
def test_outbox_file_name_is_a_utc_timestamp(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    before = datetime.now(timezone.utc).replace(tzinfo=None)
    assert doctor_mail.send(TO, "Subject line", "Body text") == "outbox"
    after = datetime.now(timezone.utc).replace(tzinfo=None)
    (name, text), = _outbox(s)
    assert re.fullmatch(r"\d{8}-\d{6}-\d{6}\.txt", name)
    stamp = datetime.strptime(name[:-4], "%Y%m%d-%H%M%S-%f")
    assert before <= stamp <= after  # UTC, not local time
    assert text == f"To: {TO}\nSubject: Subject line\n\nBody text{FOOTER}\n"


def test_outbox_folder_and_its_parents_are_created(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False, outbox=tmp_path / "storage" / "deep" / "outbox")
    assert doctor_mail.send(TO, "A", "B") == "outbox"
    assert len(_outbox(s)) == 1


def test_existing_outbox_folder_is_reused(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    s.outbox_dir.mkdir()
    assert doctor_mail.send(TO, "First", "B") == "outbox"
    assert doctor_mail.send(TO, "Second", "B") == "outbox"
    assert len(_outbox(s)) == 2


def test_outbox_is_written_as_utf8(monkeypatch, tmp_path):
    s = _settings(monkeypatch, tmp_path, configured=False)
    used = []
    real = Path.write_text

    def spy(self, data, encoding=None, *a, **k):
        used.append(encoding)
        return real(self, data, encoding, *a, **k)

    monkeypatch.setattr(Path, "write_text", spy)
    assert doctor_mail.received(TO, "Dr. Zoë Fernandes डॉ", "APP-7") == "outbox"
    assert used and used[0] is not None and used[0].lower() == "utf-8"
    raw = next(s.outbox_dir.iterdir()).read_bytes().decode("utf-8")
    assert "Hello Dr. Zoë Fernandes डॉ," in raw


def test_outbox_failure_is_logged_and_reported(monkeypatch, tmp_path, caplog):
    s = _settings(monkeypatch, tmp_path, configured=False)
    s.outbox_dir.write_text("a file where the folder should be")
    with caplog.at_level(logging.ERROR, logger="ddht.email"):
        assert doctor_mail.send(TO, "A", "B") == "failed"
    assert [(r.name, r.levelno, r.getMessage()) for r in caplog.records] == [
        ("ddht.email", logging.ERROR, "Could not save an email to the outbox")]


def test_outbox_branch_never_opens_smtp(monkeypatch, tmp_path):
    _settings(monkeypatch, tmp_path, configured=False)

    def boom(*a, **k):
        raise AssertionError("SMTP must not be used when email is not configured")

    monkeypatch.setattr(doctor_mail.smtplib, "SMTP", boom)
    assert doctor_mail.send(TO, "A", "B") == "outbox"


# --- send(): Gmail (SMTP) branch -------------------------------------------------------------------------
class FakeSMTP:
    calls = []
    sent = []
    fail_at = None  # "connect", "login", "send"

    def __init__(self, host, port, timeout=None):
        FakeSMTP.calls.append(("connect", host, port, timeout))
        if FakeSMTP.fail_at == "connect":
            raise ConnectionRefusedError("no server")

    def __enter__(self):
        return self

    def __exit__(self, *a):
        FakeSMTP.calls.append(("quit",))
        return False

    def starttls(self):
        FakeSMTP.calls.append(("starttls",))

    def login(self, user, password):
        FakeSMTP.calls.append(("login", user, password))
        if FakeSMTP.fail_at == "login":
            raise smtplib.SMTPAuthenticationError(535, b"bad password")

    def send_message(self, msg):
        FakeSMTP.calls.append(("send",))
        if FakeSMTP.fail_at == "send":
            raise smtplib.SMTPRecipientsRefused({TO: (550, b"no such user")})
        FakeSMTP.sent.append(msg)


@pytest.fixture
def smtp(monkeypatch, tmp_path):
    FakeSMTP.calls, FakeSMTP.sent, FakeSMTP.fail_at = [], [], None
    monkeypatch.setattr(doctor_mail.smtplib, "SMTP", FakeSMTP)
    return _settings(monkeypatch, tmp_path, configured=True)


def test_gmail_message_headers_body_and_steps(smtp):
    assert doctor_mail.rejected(TO, "Meera Rao", "APP-7", "Expired licence") == "sent"
    msg, = FakeSMTP.sent
    assert msg["To"] == TO
    assert msg["From"] == "DDHT Team <ddht@example.com>"
    assert msg["Subject"] == "DDHT: application APP-7 was not approved"
    assert msg.get_content() == (
        "Hello Dr. Meera Rao,\n\nWe could not approve application APP-7.\n\nReason: Expired licence\n\n"
        "If you think this is a mistake, you can apply again with the correct documents." + FOOTER + "\n")
    assert FakeSMTP.calls == [("connect", "smtp.example.com", 2525, 15), ("starttls",),
                              ("login", "ddht@example.com", "abcdefghijkl"), ("send",), ("quit",)]
    assert not smtp.outbox_dir.exists()  # nothing saved to the outbox when Gmail works


@pytest.mark.parametrize("fn,args,subject", [
    (doctor_mail.received, ("Meera Rao", "APP-7"), "DDHT: application APP-7 received"),
    (doctor_mail.approved, ("Meera Rao", "https://x.test/p"), "DDHT: you're approved, set your password"),
    (doctor_mail.needs_info, ("Meera Rao", "APP-7", ["Degree"], None, "https://x.test/u"),
     "DDHT: application APP-7 needs another document"),
])
def test_every_email_goes_to_the_applicant_with_its_subject(smtp, fn, args, subject):
    assert fn(TO, *args) == "sent"
    msg, = FakeSMTP.sent
    assert (msg["To"], msg["Subject"]) == (TO, subject)
    assert msg.get_content().startswith("Hello Dr. Meera Rao,\n\n")
    assert msg.get_content().endswith(FOOTER + "\n")


@pytest.mark.parametrize("fail_at,error", [("connect", "ConnectionRefusedError"),
                                           ("login", "SMTPAuthenticationError"),
                                           ("send", "SMTPRecipientsRefused")])
def test_gmail_failures_are_logged_and_reported(smtp, caplog, fail_at, error):
    FakeSMTP.fail_at = fail_at
    with caplog.at_level(logging.ERROR, logger="ddht.email"):
        assert doctor_mail.received(TO, "Meera Rao", "APP-7") == "failed"
    assert [(r.name, r.levelno, r.getMessage()) for r in caplog.records] == [
        ("ddht.email", logging.ERROR, f"Could not send email to {TO}: {error}")]
    assert FakeSMTP.sent == []
    assert not smtp.outbox_dir.exists()
