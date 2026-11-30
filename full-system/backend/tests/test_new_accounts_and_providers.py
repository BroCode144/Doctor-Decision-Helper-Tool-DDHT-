"""New self-registered accounts end to end, the Groq LLM provider, and the
document-search fallback."""

import httpx
import pytest

from app.modules.ai import llm as llm_mod
from app.modules.ai.embeddings import EmbeddingError
from app.modules.ai.llm import FallbackLLM, LLMUnavailableError, OpenAICompatibleLLM
from tests.conftest import login, upload, register


# ---------------------------------------------------------------------------
# Full journey for brand-new accounts
# ---------------------------------------------------------------------------
def test_new_patient_and_new_doctor_full_flow(client, admin, fake_llm):
    r = register(client, {"email": "new.patient@college.edu", "password": "patient2026",
                                            "full_name": "Kavya Rao", "role": "PATIENT"})
    assert r.status_code == 201, r.text
    # doctors join through the application (apply -> admin approves -> set password)
    from tests.test_doctor_applications import make_doctor

    dh = make_doctor(client, admin, email="new.doctor@college.edu", reg="LIC-COLLEGE-01")

    ph = login(client, "new.patient@college.edu", "patient2026")
    pid = client.get("/users/me", headers=ph).json()["patient_id"]
    did = client.get("/users/me", headers=dh).json()["doctor_id"]

    # New patient: every page works with an empty chart, and uploads work.
    for suffix in ("", "/records", "/timeline", "/diagnoses", "/prescriptions", "/consultations", "/documents", "/consent"):
        assert client.get(f"/patients/{pid}{suffix}", headers=ph).status_code == 200, suffix
    assert client.patch(f"/patients/{pid}/profile", headers=ph, json={"phone": "+91 90000 00000", "blood_group": "A+"}).status_code == 200
    r = upload(client, ph, title="My thyroid report", data=None)
    assert r.status_code == 201 and r.json()["document"]["index_status"] == "INDEXED"

    # The new doctor is verified (approved application) but has no consent yet: denied.
    r = client.get(f"/patients/{pid}/records", headers=dh)
    assert r.status_code == 403 and r.json()["detail"]["reason"] == "Patient has not authorized this doctor."
    assert did in {row["doctor"]["id"] for row in client.get(f"/patients/{pid}/consent", headers=ph).json()}

    # Admin records a visit -> still denied (no consent).
    assert client.post("/admin/relationships", headers=admin,
                       json={"doctor_id": did, "patient_id": pid, "visit_date": "2026-09-20"}).status_code == 201
    r = client.get(f"/patients/{pid}/records", headers=dh)
    assert r.status_code == 403 and r.json()["detail"]["reason"] == "Patient has not authorized this doctor."

    # Patient grants consent -> granted everywhere, including uploads and AI.
    r = client.post(f"/patients/{pid}/consent/{did}", headers=ph)
    assert r.json()["access"]["granted"] is True
    for suffix in ("", "/records", "/timeline", "/documents"):
        assert client.get(f"/patients/{pid}{suffix}", headers=dh).status_code == 200, suffix
    r = upload(client, dh, patient_id=pid, document_type="CONSULTATION", title="Endocrine consult")
    assert r.status_code == 201
    assert len(client.get(f"/patients/{pid}/documents", headers=ph).json()) == 2
    r = client.post(f"/ai/patients/{pid}/summary", headers=dh)
    assert r.status_code == 200 and r.json()["sources"]
    # Only this patient's data reached the model: nothing from the seeded patients.
    for marker in ("Essential hypertension", "Amlodipine", "Rahul", "Allergic rhinitis", "ligament"):
        assert marker not in fake_llm.all_prompts

    # The new doctor still cannot see anyone else.
    assert client.get("/patients/P001/records", headers=dh).status_code == 403

    # Admin sees both new users.
    emails = {u["email"] for u in client.get("/admin/users", headers=admin).json()}
    assert {"new.patient@college.edu", "new.doctor@college.edu"} <= emails


def test_registration_validation_messages(client):
    r = client.post("/auth/register", json={"email": "weak@college.edu", "password": "short", "full_name": "W", "role": "PATIENT"})
    assert r.status_code == 422
    r = client.post("/auth/register", json={"email": "doc@college.edu", "password": "doctor2026", "full_name": "Dr X", "role": "DOCTOR"})
    assert r.status_code == 422 and r.json()["detail"]["code"] == "DOCTORS_MUST_APPLY"
    client.post("/auth/register", json={"email": "dup@college.edu", "password": "patient2026", "full_name": "Dup", "role": "PATIENT"})
    r = client.post("/auth/register", json={"email": "DUP@college.edu", "password": "patient2026", "full_name": "Dup", "role": "PATIENT"})
    assert r.status_code == 409
    r = client.post("/auth/register", json={"email": "d2@college.edu", "password": "doctor2026", "full_name": "Dr Y", "role": "DOCTOR",
                                            "specialization": "ENT", "license_number": "MCI-GP-48210"})  # D001's license
    assert r.status_code == 422  # doctors apply instead (duplicate numbers are checked there)


# ---------------------------------------------------------------------------
# Groq provider
# ---------------------------------------------------------------------------
class _Resp:
    def __init__(self, status, body, headers=None):
        self.status_code = status
        self._body = body
        self.headers = headers or {}
        self.text = str(body)

    def json(self):
        return self._body


@pytest.mark.parametrize("status,code", [(429, "AI_RATE_LIMITED"), (401, "AI_UNAVAILABLE"), (402, "AI_CREDITS_EXHAUSTED"),
                                         (500, "AI_UNAVAILABLE")])
def test_groq_error_mapping(monkeypatch, status, code):
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(status, {"error": "x"}))
    with pytest.raises(LLMUnavailableError) as e:
        OpenAICompatibleLLM("groq", "key", "openai/gpt-oss-120b", 5).complete("s", "u")
    assert e.value.code == code


def test_groq_success_and_timeout(monkeypatch):
    seen = {}

    def ok(url, json, headers, timeout):
        seen.update(url=url, model=json["model"], auth=headers["Authorization"])
        return _Resp(200, {"choices": [{"message": {"content": "DOCUMENTED: x [S1]"}}]})

    monkeypatch.setattr(httpx, "post", ok)
    out = OpenAICompatibleLLM("groq", "gsk_test", "openai/gpt-oss-120b", 5).complete("s", "u")
    assert out == "DOCUMENTED: x [S1]"
    assert seen == {"url": "https://api.groq.com/openai/v1/chat/completions", "model": "openai/gpt-oss-120b",
                    "auth": "Bearer gsk_test"}
    for provider, url in [("cerebras", "https://api.cerebras.ai/v1/chat/completions"),
                          ("deepseek", "https://api.deepseek.com/v1/chat/completions"),
                          ("openrouter", "https://openrouter.ai/api/v1/chat/completions"),
                          ("gemini", "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions")]:
        OpenAICompatibleLLM(provider, "k", "m", 5).complete("s", "u")
        assert seen["url"] == url

    def slow(*a, **k):
        raise httpx.ReadTimeout("slow")

    monkeypatch.setattr(httpx, "post", slow)
    with pytest.raises(LLMUnavailableError) as e:
        OpenAICompatibleLLM("groq", "k", "m", 5).complete("s", "u")
    assert e.value.code == "AI_TIMEOUT"


def test_provider_selection_and_fallback_chain(monkeypatch):
    from app.core.config import get_settings

    s = get_settings()
    monkeypatch.setattr(s, "llm_provider", "cerebras")
    monkeypatch.setattr(s, "llm_fallbacks", "groq, huggingface, nonsense, cerebras")
    with pytest.raises(LLMUnavailableError, match="CEREBRAS_API_KEY"):
        llm_mod.get_llm()
    monkeypatch.setattr(s, "cerebras_api_key", "csk_test")
    single = llm_mod.get_llm()
    assert isinstance(single, OpenAICompatibleLLM) and single.provider == "cerebras" and single.model == "gpt-oss-120b"
    monkeypatch.setattr(s, "groq_api_key", "gsk_test")
    chain = llm_mod.get_llm()
    assert isinstance(chain, FallbackLLM) and [c.provider for c in chain.clients] == ["cerebras", "groq"]
    assert s.llm_chain == [("cerebras", "gpt-oss-120b"), ("groq", "openai/gpt-oss-120b"),
                           ("huggingface", s.hf_model)]


def test_fallback_uses_next_provider_when_first_is_rate_limited(monkeypatch):
    calls = []

    def fake_post(url, json, headers, timeout):
        calls.append(url)
        if "cerebras" in url:
            return _Resp(429, {"error": "rate limit"})
        return _Resp(200, {"choices": [{"message": {"content": "DOCUMENTED: from groq [S1]"}}]})

    monkeypatch.setattr(httpx, "post", fake_post)
    chain = FallbackLLM([OpenAICompatibleLLM("cerebras", "k", "gpt-oss-120b", 5),
                         OpenAICompatibleLLM("groq", "k", "openai/gpt-oss-120b", 5)])
    assert chain.complete("s", "u") == "DOCUMENTED: from groq [S1]"
    assert chain.model == "openai/gpt-oss-120b" and len(calls) == 2

    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(429, {}))
    with pytest.raises(LLMUnavailableError) as e:
        chain.complete("s", "u")
    assert e.value.code == "AI_RATE_LIMITED"


def test_unknown_model_gives_clear_message(monkeypatch):
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(404, {"error": {"code": "model_not_found"}}))
    with pytest.raises(LLMUnavailableError) as e:
        OpenAICompatibleLLM("groq", "k", "llama-3.3-70b-versatile", 5).complete("s", "u")
    assert e.value.code == "AI_MODEL_NOT_FOUND" and "app.modules.ai.check" in e.value.message


# ---------------------------------------------------------------------------
# Document-search fallback
# ---------------------------------------------------------------------------
def test_ai_falls_back_to_records_when_document_search_fails(client, doctor, fake_llm, monkeypatch):
    from app.modules.ai import vector_store
    def broken(*a, **k):
        raise EmbeddingError("down")

    monkeypatch.setattr(vector_store, "query", broken)
    r = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What diagnoses are present?"})
    assert r.status_code == 200
    body = r.json()
    assert body["warnings"] and "Document search is temporarily unavailable" in body["warnings"][0]
    assert body["sources"]  # structured records still cited
    assert "Essential hypertension" in fake_llm.all_prompts


def test_groq_sends_low_reasoning_effort_only_to_reasoning_models(monkeypatch):
    sent = []
    monkeypatch.setattr(httpx, "post", lambda url, json, headers, timeout: sent.append(json) or
                        _Resp(200, {"choices": [{"message": {"content": "ok"}}]}))
    OpenAICompatibleLLM("groq", "k", "openai/gpt-oss-120b", 5, "low").complete("s", "u")
    OpenAICompatibleLLM("groq", "k", "llama-3.1-8b-instant", 5, "low").complete("s", "u")
    assert sent[0]["reasoning_effort"] == "low" and "reasoning_effort" not in sent[1]


def test_unusual_citation_formats_become_clickable_sources(client, doctor, fake_llm):
    fake_llm.complete = lambda system, user, max_tokens=900: "DOCUMENTED: consult 【S1】 and 【S2†L1-L3】"
    body = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What consultations are recorded?"}).json()
    assert body["answer"] == "DOCUMENTED: consult [S1] and [S2]"
    assert {s["ref"] for s in body["sources"]} == {"S1", "S2"}


def test_rate_limit_waits_and_retries_once(monkeypatch):
    import app.modules.ai.llm as m

    slept, replies = [], [
        _Resp(429, {}, {"retry-after": "3"}),
        _Resp(200, {"choices": [{"message": {"content": "DOCUMENTED: ok [S1]"}}]}),
    ]
    monkeypatch.setattr(m.time, "sleep", slept.append)
    monkeypatch.setattr(httpx, "post", lambda *a, **k: replies.pop(0))
    assert OpenAICompatibleLLM("groq", "k", "openai/gpt-oss-120b", 5).complete("s", "u") == "DOCUMENTED: ok [S1]"
    assert slept == [3.5]

    # A long reset (e.g. daily request limit used up) is not waited for.
    slept.clear()
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(429, {}, {
        "x-ratelimit-reset-requests": "9m30s", "x-ratelimit-remaining-requests": "0",
        "x-ratelimit-reset-tokens": "2s", "x-ratelimit-remaining-tokens": "5000"}))
    with pytest.raises(LLMUnavailableError) as e:
        OpenAICompatibleLLM("groq", "k", "openai/gpt-oss-120b", 5).complete("s", "u")
    assert slept == [] and e.value.code == "AI_RATE_LIMITED" and "in a minute" in e.value.message


def test_retry_after_parsing():
    from app.modules.ai.llm import retry_after_seconds as r

    assert r({"retry-after": "7"}) == 7
    assert r({"x-ratelimit-reset-tokens": "32.5s", "x-ratelimit-remaining-tokens": "0",
              "x-ratelimit-reset-requests": "10m4.8s", "x-ratelimit-remaining-requests": "990"}) == 32.5
    assert r({"x-ratelimit-reset-tokens": "250ms"}) == 0.25
    assert r({}) is None


def test_fallback_chain_does_not_wait_on_first_provider(monkeypatch):
    from app.core.config import get_settings

    s = get_settings()
    monkeypatch.setattr(s, "llm_provider", "groq")
    monkeypatch.setattr(s, "llm_fallbacks", "cerebras")
    monkeypatch.setattr(s, "groq_api_key", "g")
    monkeypatch.setattr(s, "cerebras_api_key", "c")
    chain = llm_mod.get_llm()
    assert all(c.max_wait == 0 for c in chain.clients)  # the chain itself decides when to wait


def test_bare_citations_become_sources(client, doctor, fake_llm):
    fake_llm.complete = lambda system, user, max_tokens=900: "NOT AVAILABLE; imaging only (see S1, S2)."
    body = client.post("/ai/patients/P001/ask", headers=doctor, json={"question": "What was the brain MRI result?"}).json()
    assert body["answer"] == "NOT AVAILABLE; imaging only (see [S1], [S2])."
    assert {s["ref"] for s in body["sources"]} == {"S1", "S2"}


def test_model_level_fallbacks(monkeypatch):
    from app.core.config import get_settings

    s = get_settings()
    monkeypatch.setattr(s, "llm_provider", "groq")
    monkeypatch.setattr(s, "groq_api_key", "g")
    monkeypatch.setattr(s, "openrouter_api_key", "o")
    monkeypatch.setattr(s, "openrouter_model", "qwen/qwen3.8-27b:free")
    monkeypatch.setattr(s, "llm_fallbacks", "groq:qwen/qwen3.8-27b, groq, openrouter, bogus:x")
    assert s.llm_chain == [("groq", "openai/gpt-oss-120b"), ("groq", "qwen/qwen3.8-27b"),
                           ("openrouter", "qwen/qwen3.8-27b:free")]
    chain = llm_mod.get_llm()
    assert [c.model for c in chain.clients] == ["openai/gpt-oss-120b", "qwen/qwen3.8-27b", "qwen/qwen3.8-27b:free"]


def test_reasoning_options_per_model():
    opts = lambda provider, model: OpenAICompatibleLLM(provider, "k", model, 5, "low")._reasoning_options()  # noqa: E731
    assert opts("groq", "openai/gpt-oss-120b") == {"reasoning_effort": "low"}
    assert opts("groq", "qwen/qwen3.8-27b") == {"reasoning_effort": "none"}
    assert opts("openrouter", "qwen/qwen3.8-27b:free") == {"reasoning": {"enabled": False}}
    assert opts("openrouter", "other/model:free") == {"reasoning": {"exclude": True}}
    assert opts("deepseek", "deepseek-chat") == {}
    assert opts("gemini", "gemini-2.5-flash") == {"reasoning_effort": "none"}


def test_empty_answer_from_thinking_model_falls_through(monkeypatch):
    replies = {"thinker": _Resp(200, {"choices": [{"finish_reason": "length", "message": {"content": "", "reasoning": "..."}}]}),
               "backup": _Resp(200, {"choices": [{"message": {"content": "DOCUMENTED: ok [S1]"}}]})}
    monkeypatch.setattr(httpx, "post", lambda url, json, headers, timeout: replies[json["model"]])
    chain = FallbackLLM([OpenAICompatibleLLM("groq", "k", "thinker", 5), OpenAICompatibleLLM("groq", "k", "backup", 5)])
    assert chain.complete("s", "u") == "DOCUMENTED: ok [S1]" and chain.model == "backup"


def test_all_busy_waits_for_the_soonest_provider(monkeypatch):
    import app.modules.ai.llm as m

    state = {"a": 0}
    slept = []

    def post(url, json, headers, timeout):
        if json["model"] == "a":
            state["a"] += 1
            if state["a"] == 1:
                return _Resp(429, {}, {"retry-after": "4"})
            return _Resp(200, {"choices": [{"message": {"content": "from a [S1]"}}]})
        return _Resp(429, {}, {"retry-after": "20"})

    monkeypatch.setattr(httpx, "post", post)
    monkeypatch.setattr(m.time, "sleep", slept.append)
    a, b = OpenAICompatibleLLM("groq", "k", "a", 5), OpenAICompatibleLLM("openrouter", "k", "b", 5)
    a.max_wait = b.max_wait = 0
    chain = FallbackLLM([a, b])
    assert chain.complete("s", "u") == "from a [S1]" and slept == [4.5]


def test_truncated_answer_is_kept_with_a_note(monkeypatch):
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(200, {"choices": [
        {"finish_reason": "length", "message": {"content": "DOCUMENTED: partial summary [S1]"}}]}))
    out = OpenAICompatibleLLM("gemini", "k", "gemini-2.5-flash", 5).complete("s", "u")
    assert out.startswith("DOCUMENTED: partial summary [S1]") and "length limit" in out
