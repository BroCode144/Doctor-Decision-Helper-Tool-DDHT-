"""Login security tests (PNFR-01): forged, edited, unsigned and expired tokens, and injection in login and search.

Part of the non-functional tests; see testing/5_non_functional_testing/NFR_TEST_REPORT.md.
"""
import base64
import json
from datetime import datetime, timedelta, timezone

import jwt
import pytest

from app.core.config import get_settings

INJECTIONS = ["' OR '1'='1", "admin@ddht.demo' --", "'; DROP TABLE users; --", '" OR ""="', "<script>alert(1)</script>"]


# --- PNFR-01 Authentication security ----------------------------------------

def _me(client, token):
    return client.get("/users/me", headers={"Authorization": f"Bearer {token}"})


def test_pnfr01_expired_token_is_refused(client, doctor):
    s = get_settings()
    me = client.get("/users/me", headers=doctor).json()
    payload = jwt.decode(doctor["Authorization"].split()[1], s.jwt_secret, algorithms=[s.jwt_algorithm])
    payload["exp"] = int((datetime.now(timezone.utc) - timedelta(minutes=1)).timestamp())  # expired a minute ago
    expired = jwt.encode(payload, s.jwt_secret, algorithm=s.jwt_algorithm)
    assert me["email"] == "doctor@ddht.demo"
    assert _me(client, expired).status_code == 401


def test_pnfr01_edited_token_is_refused(client, patient):
    """A patient edits their own token to say ADMIN: the signature no longer matches."""
    head, body, sig = patient["Authorization"].split()[1].split(".")
    claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
    claims["role"] = "ADMIN"
    forged_body = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    assert _me(client, f"{head}.{forged_body}.{sig}").status_code == 401
    assert client.get("/admin/users", headers={"Authorization": f"Bearer {head}.{forged_body}.{sig}"}).status_code == 401


def test_pnfr01_unsigned_token_is_refused(client):
    """The 'alg: none' trick (a token with no signature) must not work."""
    claims = {"sub": "1", "role": "ADMIN", "tv": 0, "exp": 9_999_999_999}
    enc = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip("=")  # noqa: E731
    assert _me(client, f"{enc({'alg': 'none', 'typ': 'JWT'})}.{enc(claims)}.").status_code == 401


@pytest.mark.parametrize("attack", INJECTIONS)
def test_pnfr01_injection_in_login_is_refused_safely(client, attack):
    r = client.post("/auth/login", json={"email": attack, "password": attack})
    assert r.status_code in (401, 422), r.text  # refused, never 500 and never a login
    assert "access_token" not in r.text
    # the real account still works afterwards (nothing was changed or dropped)
    assert client.post("/auth/login", json={"email": "patient@ddht.demo", "password": "patient123"}).status_code == 200


@pytest.mark.parametrize("attack", INJECTIONS)
def test_pnfr01_injection_in_patient_search_finds_nothing(client, doctor, attack):
    r = client.get("/patients", headers=doctor, params={"q": attack})
    assert r.status_code == 200 and r.json() == []
    assert any(p["id"] == "P001" for p in client.get("/patients", headers=doctor, params={"q": "Rahul"}).json())
