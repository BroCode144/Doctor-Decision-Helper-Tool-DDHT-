"""Local MedGemma through Ollama: request shape, reasoning removal, errors, and local embeddings.

No Ollama server is needed: httpx.post is replaced by fakes."""

import httpx
import pytest

from app.modules.ai import llm as llm_mod
from app.modules.ai.embeddings import EmbeddingError, OllamaEmbeddings
from app.modules.ai.llm import LLMUnavailableError, OllamaLLM, strip_thinking


class _Resp:
    def __init__(self, status, body):
        self.status_code = status
        self._body = body
        self.text = str(body)
        self.headers = {}

    def json(self):
        return self._body


def _llm():
    return OllamaLLM("http://localhost:11434/v1", "medgemma1.5:4b", 60, 16384)


def test_strip_thinking():
    assert strip_thinking("<unused94> thought\nplan...\n<unused95> **Answer** [S1]") == "**Answer** [S1]"
    assert strip_thinking("<unused94>thought\nstill thinking") == ""  # reasoning cut off: nothing to show
    assert strip_thinking("Plain answer [S1]") == "Plain answer [S1]"


def test_ollama_request_sets_context_window_and_strips_reasoning(monkeypatch):
    seen = {}

    def fake_post(url, json, timeout):
        seen.update(url=url, body=json, timeout=timeout)
        return _Resp(200, {"message": {"content": "<unused94> thought\nx<unused95>Amlodipine 5 mg [S6]"},
                           "done_reason": "stop"})

    monkeypatch.setattr(httpx, "post", fake_post)
    assert _llm().complete("system", "question", max_tokens=900) == "Amlodipine 5 mg [S6]"
    assert seen["url"] == "http://localhost:11434/api/chat"  # native API, not the OpenAI-style one
    opts = seen["body"]["options"]
    assert opts["num_ctx"] == 16384 and opts["num_predict"] == 900 + 1500 and seen["body"]["stream"] is False
    assert seen["timeout"] >= 180


def test_ollama_length_limit(monkeypatch):
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(200, {"message": {"content": "<unused94> thought\n..."},
                                                                    "done_reason": "length"}))
    with pytest.raises(LLMUnavailableError, match="ran out of answer space"):
        _llm().complete("s", "u")
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(200, {"message": {"content": "Partial answer"},
                                                                    "done_reason": "length"}))
    assert _llm().complete("s", "u").startswith("Partial answer\n\n_(This answer reached its length limit")


def test_ollama_errors_are_explained(monkeypatch):
    def down(*a, **k):
        raise httpx.ConnectError("refused")

    monkeypatch.setattr(httpx, "post", down)
    with pytest.raises(LLMUnavailableError, match="Ollama server is not running"):
        _llm().complete("s", "u")
    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(404, {"error": "model not found"}))
    with pytest.raises(LLMUnavailableError, match="ollama pull medgemma1.5:4b") as e:
        _llm().complete("s", "u")
    assert e.value.code == "AI_MODEL_NOT_FOUND"


def test_ollama_needs_no_key_and_is_the_default_backup(monkeypatch):
    from app.core.config import get_settings

    s = get_settings()
    monkeypatch.setattr(s, "llm_provider", "ollama")
    client = llm_mod.get_llm()
    assert isinstance(client, OllamaLLM) and client.model == s.ollama_model
    assert type(s).model_fields["llm_provider"].default == "groq"
    assert type(s).model_fields["llm_fallbacks"].default.endswith(",ollama")
    assert type(s).model_fields["embedding_provider"].default == "ollama"


def test_ollama_embeddings(monkeypatch):
    seen = {}

    def fake_post(url, json, timeout):
        seen.update(url=url, body=json)
        return _Resp(200, {"embeddings": [[0.1, 0.2], [0.3, 0.4]]})

    monkeypatch.setattr(httpx, "post", fake_post)
    emb = OllamaEmbeddings("http://localhost:11434/v1", "all-minilm", 30)
    assert emb.embed(["a", "b"]) == [[0.1, 0.2], [0.3, 0.4]]
    assert seen["url"] == "http://localhost:11434/api/embed" and seen["body"] == {"model": "all-minilm", "input": ["a", "b"]}

    monkeypatch.setattr(httpx, "post", lambda *a, **k: _Resp(404, {}))
    with pytest.raises(EmbeddingError, match="ollama pull all-minilm"):
        emb.embed(["a"])


def test_groq_failure_falls_back_to_local_medgemma(monkeypatch):
    from app.core.config import get_settings

    s = get_settings()
    monkeypatch.setattr(s, "llm_provider", "groq")
    monkeypatch.setattr(s, "llm_fallbacks", "ollama")
    monkeypatch.setattr(s, "groq_api_key", "gsk_test")
    calls = []

    def fake_post(url, json, headers=None, timeout=None):
        calls.append(url)
        if "groq" in url:
            return _Resp(429, {"error": "rate limit"})  # Groq busy: switch at once, no waiting
        return _Resp(200, {"message": {"content": "Essential hypertension [S1]"}, "done_reason": "stop"})

    monkeypatch.setattr(httpx, "post", fake_post)
    chain = llm_mod.get_llm()
    assert chain.complete("s", "u") == "Essential hypertension [S1]"
    assert chain.model == s.ollama_model  # the answer is labelled with the model that actually wrote it
    assert calls == ["https://api.groq.com/openai/v1/chat/completions", "http://localhost:11434/api/chat"]
