"""Unit tests (white box) for embeddings, the AI providers, the AI agent and the booking questions.

Files under test: app/modules/ai/embeddings.py, app/modules/ai/llm.py, app/modules/ai/agent.py,
app/modules/booking/questionnaire.py, app/modules/booking/chat_router.py, app/modules/booking/router.py (Yash).
No real AI service is called: every network call is replaced by a fake answer.
"""

from types import SimpleNamespace

import httpx
import huggingface_hub
import pytest
from huggingface_hub.errors import HfHubHTTPError, InferenceTimeoutError
from sqlalchemy import select

from app.db.session import SessionLocal
from app.models import Document, HealthAnswers, User
from app.modules.ai import embeddings, llm
from app.modules.ai.agent import DDHTAgent
from app.modules.ai.embeddings import EmbeddingError
from app.modules.ai.llm import FallbackLLM, LLMUnavailableError
from app.modules.booking import questionnaire
from app.shared.access_control import resolve_patient_context


def reply(status=200, body=None, text=None, headers=None):
    if text is not None:
        return httpx.Response(status, text=text, headers=headers)
    return httpx.Response(status, json=body if body is not None else {}, headers=headers)


# --- Embeddings: local Ollama ------------------------------------------------------------------------
def _ollama_embed(monkeypatch, result):
    def post(url, **kw):
        if isinstance(result, Exception):
            raise result
        return result

    monkeypatch.setattr(httpx, "post", post)
    return embeddings.OllamaEmbeddings("http://localhost:11434/v1", "nomic-embed-text", 30)


@pytest.mark.parametrize("result, words", [
    (httpx.ConnectError("refused"), "not running"),
    (reply(500), "HTTP 500"),
    (reply(200, text="not json"), "unexpected response"),
    (reply(200, {"embeddings": [[0.1, 0.2]]}), "wrong number"),
])
def test_ollama_embedding_failures_are_explained(monkeypatch, result, words):
    e = _ollama_embed(monkeypatch, result)
    with pytest.raises(EmbeddingError, match=words):
        e.embed(["one", "two"])


def test_ollama_embedding_success(monkeypatch):
    e = _ollama_embed(monkeypatch, reply(200, {"embeddings": [[1, 2], [3, 4]]}))
    assert e.url == "http://localhost:11434/api/embed"
    assert e.embed(["a", "b"]) == [[1.0, 2.0], [3.0, 4.0]]


# --- Embeddings: Hugging Face ------------------------------------------------------------------------
class FakeHF:
    def __init__(self, *a, **k):
        pass

    def feature_extraction(self, text, model):
        if text == "fail":
            raise RuntimeError("rate limited")
        return [[[1.0, 3.0], [3.0, 5.0]]]  # token-level vectors, nested one level deeper


def test_huggingface_token_vectors_are_averaged(monkeypatch):
    monkeypatch.setattr(huggingface_hub, "InferenceClient", FakeHF)
    e = embeddings.HuggingFaceEmbeddings("token", "model", 30)
    assert e.embed(["hello"]) == [[2.0, 4.0]]
    with pytest.raises(EmbeddingError, match="RuntimeError"):
        e.embed(["fail"])


# --- Choosing the embedding provider -----------------------------------------------------------------
def _settings(**kw):
    base = dict(embedding_provider="hash", ollama_base_url="http://localhost:11434", ollama_embedding_model="m",
                ai_timeout_seconds=30, hf_token=None, hf_embedding_model="m")
    return SimpleNamespace(**{**base, **kw})


def test_provider_is_chosen_from_settings(monkeypatch):
    monkeypatch.setattr(huggingface_hub, "InferenceClient", FakeHF)

    def pick(**kw):
        monkeypatch.setattr(embeddings, "get_settings", lambda: _settings(**kw))
        embeddings.get_embedding_provider.cache_clear()  # the provider is cached; start fresh each time
        try:
            return embeddings.get_embedding_provider()
        finally:
            embeddings.get_embedding_provider.cache_clear()

    assert isinstance(pick(embedding_provider="ollama"), embeddings.OllamaEmbeddings)
    assert isinstance(pick(embedding_provider="huggingface", hf_token="t"), embeddings.HuggingFaceEmbeddings)
    with pytest.raises(EmbeddingError, match="HF_TOKEN"):
        pick(embedding_provider="huggingface")
    with pytest.raises(EmbeddingError, match="Unknown EMBEDDING_PROVIDER"):
        pick(embedding_provider="magic")


# --- LLM: Hugging Face client ------------------------------------------------------------------------
def _http_error(status):
    e = HfHubHTTPError.__new__(HfHubHTTPError)
    e.response = SimpleNamespace(status_code=status)
    return e


def _hf_llm(monkeypatch, outcome):
    class Client:
        def __init__(self, *a, **k):
            pass

        def chat_completion(self, **kw):
            if isinstance(outcome, BaseException):
                raise outcome
            return outcome

    monkeypatch.setattr(huggingface_hub, "InferenceClient", Client)
    return llm.HuggingFaceLLM("token", "model", 30)


def _choices(text):
    return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=text))])


@pytest.mark.parametrize("outcome, code", [
    (InferenceTimeoutError("slow"), "AI_TIMEOUT"),
    (_http_error(402), "AI_CREDITS_EXHAUSTED"),
    (_http_error(429), "AI_RATE_LIMITED"),
    (_http_error(401), "AI_UNAVAILABLE"),
    (_http_error(500), "AI_UNAVAILABLE"),
    (RuntimeError("other"), "AI_UNAVAILABLE"),
    (_choices("   "), "AI_UNAVAILABLE"),
])
def test_huggingface_llm_failures(monkeypatch, outcome, code):
    with pytest.raises(LLMUnavailableError) as e:
        _hf_llm(monkeypatch, outcome).complete("system", "user")
    assert e.value.code == code


def test_huggingface_llm_answer(monkeypatch):
    assert _hf_llm(monkeypatch, _choices(" Answer [S1] ")).complete("s", "u") == "Answer [S1]"


# --- LLM: OpenAI-style providers and local Ollama ----------------------------------------------------
def _post_returns(monkeypatch, result):
    def post(url, **kw):
        if isinstance(result, Exception):
            raise result
        return result

    monkeypatch.setattr(httpx, "post", post)


@pytest.mark.parametrize("result, words", [
    (httpx.ConnectError("refused"), "could not reach"),
    (reply(200, text="<html>"), "unexpected response"),
    (reply(200, {"choices": [{"message": {"content": ""}, "finish_reason": "stop"}]}), "empty response"),
])
def test_openai_style_failures(monkeypatch, result, words):
    _post_returns(monkeypatch, result)
    with pytest.raises(LLMUnavailableError, match=words):
        llm.OpenAICompatibleLLM("groq", "key", "llama", 30).complete("s", "u")


@pytest.mark.parametrize("result, words", [
    (httpx.ReadTimeout("slow"), "timed out"),
    (reply(500), "currently unavailable"),
    (reply(200, text="oops"), "unexpected response"),
    (reply(200, {"message": {"content": ""}}), "empty response"),
])
def test_ollama_llm_failures(monkeypatch, result, words):
    _post_returns(monkeypatch, result)
    with pytest.raises(LLMUnavailableError, match=words):
        llm.OllamaLLM("http://localhost:11434", "medgemma", 30, 8192).complete("s", "u")


def test_unreadable_retry_after_header_is_ignored():
    assert llm.retry_after_seconds({"retry-after": "soon"}) is None


def test_huggingface_is_built_with_its_provider_name(monkeypatch):
    monkeypatch.setattr(huggingface_hub, "InferenceClient", FakeHF)
    monkeypatch.setattr(llm, "get_settings", lambda: SimpleNamespace(
        llm_key=lambda p: "token", llm_model_for=lambda p: "model", ai_timeout_seconds=30))
    client = llm.build_client("huggingface")
    assert isinstance(client, llm.HuggingFaceLLM) and client.provider == "huggingface"


def test_fallback_waits_once_then_gives_up_if_still_busy(monkeypatch):
    class Busy:
        model = "busy"

        def __init__(self):
            self.calls = 0

        def complete(self, *a, **k):
            self.calls += 1
            raise LLMUnavailableError("busy", "AI_RATE_LIMITED", retry_after=1)

    a, b = Busy(), Busy()
    monkeypatch.setattr(llm.time, "sleep", lambda s: None)
    monkeypatch.setattr(llm, "get_settings", lambda: SimpleNamespace(llm_max_rate_limit_wait=30))
    with pytest.raises(LLMUnavailableError) as e:
        FallbackLLM([a, b]).complete("s", "u")
    assert e.value.code == "AI_RATE_LIMITED"
    assert a.calls + b.calls == 3  # each tried once, then one retry after waiting


# --- agent.py -------------------------------------------------------------------------------------------
def _doctor_ctx(patient_id="P001"):
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "doctor@ddht.demo"))
        return resolve_patient_context(db, u, patient_id, "test", log_grant=False)


def test_agent_only_works_for_a_doctor(client):
    with SessionLocal() as db:
        u = db.scalar(select(User).where(User.email == "patient@ddht.demo"))
        ctx = resolve_patient_context(db, u, "P001", "test")
        with pytest.raises(PermissionError):
            DDHTAgent(db, ctx, lambda: None)


def test_summary_says_insufficient_when_ai_says_so(client, doctor, fake_llm):
    fake_llm.force_insufficient = True
    r = client.post("/ai/patients/P001/summary", headers=doctor).json()
    assert r["insufficient_information"] is True and r["sources"] == []


def test_summary_with_nothing_found_does_not_call_the_ai(client, fake_llm):
    with SessionLocal() as db:
        agent = DDHTAgent(db, _doctor_ctx("P003"), lambda: fake_llm)
        agent.tools.record_retrieval = lambda *a, **k: []  # nothing on record
        agent.tools.document_retrieval = lambda *a, **k: []  # and no reports
        out = agent.summary()
    assert out["insufficient_information"] is True
    assert fake_llm.calls == []


def test_reports_without_text_cannot_be_compared(client, doctor):
    with SessionLocal() as db:
        ids = [d.id for d in db.scalars(select(Document).where(Document.patient_id == "P001")).all()[:2]]
        db.get(Document, ids[0]).extracted_text = ""
        db.commit()
    r = client.post("/ai/patients/P001/compare", headers=doctor, json={"document_a_id": ids[0], "document_b_id": ids[1]})
    assert r.status_code == 200 and "cannot be compared" in r.json()["answer"]


# --- Booking questions ----------------------------------------------------------------------------------
def test_duration_and_severity_labels():
    assert questionnaire.label("severity", "severe") == "severe"
    assert questionnaire.label("duration", "made-up-value") == "made-up-value"


def test_summary_mentions_chest_pain_details_and_pregnancy():
    a = HealthAnswers(smoking="never", diabetes="no", bp_medicine="no", chest_pain="yes", cp_central="yes",
                      cp_exertion="yes", cp_rest_relief="yes", pregnant="no")
    line = questionnaire.summary(a)
    assert "chest pain details:" in line and "pregnant:" in line


def test_intake_chat_schema_for_patients(client, patient):
    r = client.get("/intake/schema", headers=patient)
    assert r.status_code == 200 and r.json()


def test_deleting_unknown_local_disease_is_404(client, admin):
    assert client.delete("/admin/local-diseases/999999", headers=admin).status_code == 404
