"""Unit tests (white box) for doctor application emails, the councils list and the document checks.

Files under test: app/modules/doctors/doctor_mail.py, app/modules/doctors/councils.py,
app/modules/doctors/doctor_documents.py (Alvitha). No real email is sent and no AI service is called.
"""

import smtplib
from types import SimpleNamespace

import fitz

from app.db.session import SessionLocal
from app.models import DoctorApplication
from app.modules.doctors import councils, doctor_documents as dd, doctor_mail


# --- doctor_mail.py -------------------------------------------------------------------------------------
def _mail_settings(monkeypatch, tmp_path, configured):
    s = SimpleNamespace(outbox_dir=tmp_path / "outbox", smtp_from_name="DDHT", smtp_user=" ddht@example.com ",
                        smtp_password="abcd efgh", smtp_host="smtp.example.com", smtp_port=587)
    monkeypatch.setattr(doctor_mail, "get_settings", lambda: s)
    monkeypatch.setattr(doctor_mail, "email_configured", lambda: configured)
    return s


def test_greeting_does_not_double_the_title():
    assert doctor_mail._hello("Dr. Meera Rao") == "Hello Dr. Meera Rao"
    assert doctor_mail._hello("Meera Rao") == "Hello Dr. Meera Rao"


def test_without_gmail_emails_are_saved_to_the_outbox(monkeypatch, tmp_path):
    s = _mail_settings(monkeypatch, tmp_path, configured=False)
    assert doctor_mail.approved("new@doc.test", "Meera Rao", "https://ddht.test/set-password?t=abc") == "outbox"
    assert doctor_mail.rejected("new@doc.test", "Meera Rao", "APP-7", "Registration number not found") == "outbox"
    texts = sorted(p.read_text() for p in s.outbox_dir.iterdir())
    assert any("Subject: DDHT: you're approved" in t and "set-password?t=abc" in t for t in texts)
    assert any("Reason: Registration number not found" in t for t in texts)
    assert all("fictional demo data only" in t for t in texts)


def test_outbox_that_cannot_be_written_reports_failed(monkeypatch, tmp_path):
    s = _mail_settings(monkeypatch, tmp_path, configured=False)
    s.outbox_dir.write_text("a file where the folder should be")
    assert doctor_mail.received("new@doc.test", "Meera Rao", "APP-7") == "failed"


class FakeSMTP:
    sent, fail = [], False

    def __init__(self, host, port, timeout):
        self.host = host

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def starttls(self):
        pass

    def login(self, user, password):
        if FakeSMTP.fail:
            raise smtplib.SMTPAuthenticationError(535, b"bad password")
        FakeSMTP.login_as = (user, password)

    def send_message(self, msg):
        FakeSMTP.sent.append(msg)


def test_with_gmail_the_email_is_sent(monkeypatch, tmp_path):
    _mail_settings(monkeypatch, tmp_path, configured=True)
    FakeSMTP.sent, FakeSMTP.fail = [], False
    monkeypatch.setattr(doctor_mail.smtplib, "SMTP", FakeSMTP)
    assert doctor_mail.needs_info("new@doc.test", "Meera Rao", "APP-7", ["Degree certificate"], None,
                                  "https://ddht.test/upload") == "sent"
    msg = FakeSMTP.sent[0]
    assert msg["To"] == "new@doc.test" and msg["From"] == "DDHT <ddht@example.com>"
    assert "  - Degree certificate" in msg.get_content()
    assert FakeSMTP.login_as == ("ddht@example.com", "abcdefgh")  # spaces in the app password removed


def test_gmail_failure_reports_failed(monkeypatch, tmp_path):
    _mail_settings(monkeypatch, tmp_path, configured=True)
    FakeSMTP.fail = True
    monkeypatch.setattr(doctor_mail.smtplib, "SMTP", FakeSMTP)
    try:
        assert doctor_mail.received("new@doc.test", "Meera Rao", "APP-7") == "failed"
    finally:
        FakeSMTP.fail = False


# --- councils.py ----------------------------------------------------------------------------------------
def test_council_options_for_the_sign_up_form():
    opts = councils.options()
    assert opts[0] == {"value": "NMC", "label": "National Medical Commission (Indian Medical Register)"}
    assert len(opts) == len(councils.COUNCILS)


# --- doctor_documents.py: reading files ------------------------------------------------------------------
def _blank_pdf():
    doc = fitz.open()
    doc.new_page()
    return doc.tobytes()


def test_broken_pdf_gives_no_text_and_no_pages():
    assert dd._pdf_text(b"not a pdf") == ""
    assert dd._pdf_pages_png(b"not a pdf") == []


def test_large_photo_is_shrunk_to_jpeg(monkeypatch):
    pix = fitz.Pixmap(fitz.csRGB, fitz.IRect(0, 0, 1600, 1600), True)  # with a transparency layer
    pix.clear_with(200)
    monkeypatch.setattr(dd, "MAX_IMAGE_BYTES", 100)
    out, mime = dd._shrink(pix.tobytes("png"))
    assert mime == "image/jpeg" and out[:2] == b"\xff\xd8"


def test_scanned_pdf_is_sent_to_the_reader_page_by_page(monkeypatch):
    monkeypatch.setattr(dd, "_read_image", lambda img: "MBBS degree certificate")
    assert dd.read(_blank_pdf(), "application/pdf", "DEGREE") == ("MBBS degree certificate", dd.READER_LABEL)


def test_scanned_pdf_with_reader_off_is_not_read(monkeypatch):
    monkeypatch.setattr(dd, "_read_image", lambda img: None)
    assert dd.read(_blank_pdf(), "application/pdf", "DEGREE") == (None, "not read")


def test_reader_failure_returns_nothing(monkeypatch):
    monkeypatch.setattr(dd, "get_settings", lambda: SimpleNamespace(doctor_doc_reader="vision-model",
                                                                     doctor_doc_groq_api_key="key"))

    def down(*a, **k):
        raise ConnectionError("offline")

    monkeypatch.setattr(dd.httpx, "post", down)
    assert dd._read_image(b"\x89PNG small") is None


# --- doctor_documents.py: checks ---------------------------------------------------------------------------
def _app(**kw):
    base = dict(full_name="Meera Rao", registration_number="GMC-55821", council="GJ", registration_year=2015,
                claims_specialist=False, hospital_id=None)
    return DoctorApplication(**{**base, **kw})


def test_name_made_only_of_titles_never_matches():
    assert dd.name_match("Dr. Prof.", "Dr. Prof. anything") == "no"


def test_unreadable_photo_id_asks_for_a_check_by_eye():
    out = dd.check_document(_app(), "PHOTO_ID", None, "not read (ID kept private)")
    assert out["kind_ok"] is None and out["block"] is None
    assert "for privacy" in out["checks"][0]["detail"]


def test_degree_dated_after_registration_fails():
    text = "Bachelor of Medicine and Bachelor of Surgery (MBBS) awarded to Meera Rao in the year 2019. University degree."
    out = dd.check_document(_app(registration_year=2015), "DEGREE", text, "pdf text")
    assert {"label": "Degree before registration", "result": "fail",
            "detail": "Degree shows 2019, registration year is 2015."} in out["checks"]


def test_hospital_chosen_without_letter_is_a_warning(client):
    with SessionLocal() as db:
        checks = dd.application_checks(db, _app(hospital_id="H001"))
    assert any(c["label"] == "Hospital link supported" and c["result"] == "warn" for c in checks)
