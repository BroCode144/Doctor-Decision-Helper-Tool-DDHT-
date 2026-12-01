"""Chat-model clients for the DDHT AI agent.

LLM_PROVIDER selects the main service; LLM_FALLBACKS lists backups that are
tried automatically when the main one is rate-limited, out of credit or down.

  ollama      -> MedGemma on this computer via Ollama (default backup; free, no key, nothing leaves the machine)
  huggingface -> Hugging Face Inference Providers (HF_TOKEN), hosted MedGemma 27B
  groq        -> Groq (GROQ_API_KEY), GPT-OSS 120B (default) } OpenAI-compatible
  cerebras    -> Cerebras (CEREBRAS_API_KEY)         } chat completions APIs
  deepseek    -> DeepSeek (DEEPSEEK_API_KEY)         }
  openrouter  -> OpenRouter (OPENROUTER_API_KEY)     }
  gemini      -> Google Gemini (GEMINI_API_KEY)      }

Keys are read on the backend only; they are never sent to the frontend.
"""

from abc import ABC, abstractmethod
import logging
import re
import time

from app.core.config import get_settings

log = logging.getLogger("ddht.llm")


class LLMUnavailableError(Exception):
    """AI service is not configured / not reachable / failed."""

    def __init__(self, message: str = "AI service is currently unavailable.", code: str = "AI_UNAVAILABLE",
                 retry_after: float | None = None):
        super().__init__(message)
        self.message = message
        self.code = code
        self.retry_after = retry_after  # seconds until a rate limit resets, when known


class LLMClient(ABC):
    model: str

    @abstractmethod
    def complete(self, system: str, user: str, max_tokens: int = 900) -> str: ...


class HuggingFaceLLM(LLMClient):
    def __init__(self, token: str, model: str, timeout: int):
        from huggingface_hub import InferenceClient

        self.model = model
        self.client = InferenceClient(provider="auto", api_key=token, timeout=timeout)

    def complete(self, system: str, user: str, max_tokens: int = 900) -> str:
        from huggingface_hub.errors import HfHubHTTPError, InferenceTimeoutError

        try:
            out = self.client.chat_completion(
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                model=self.model,
                max_tokens=max_tokens,
                temperature=0.1,
            )
        except InferenceTimeoutError:
            raise LLMUnavailableError("AI service timed out. Please try again.", "AI_TIMEOUT")
        except HfHubHTTPError as exc:
            status = getattr(getattr(exc, "response", None), "status_code", None)
            if status == 402:
                raise LLMUnavailableError(
                    "AI service is currently unavailable: the Hugging Face account's monthly AI credits are used up. "
                    "Add credits or upgrade the plan at huggingface.co, then try again.",
                    "AI_CREDITS_EXHAUSTED",
                )
            if status == 429:
                raise LLMUnavailableError("AI service rate limit reached. Please wait and try again.", "AI_RATE_LIMITED")
            if status in (401, 403):
                raise LLMUnavailableError("AI service is currently unavailable (authentication with the model provider failed).")
            raise LLMUnavailableError()
        except Exception:
            raise LLMUnavailableError()
        text = (out.choices[0].message.content or "").strip() if out.choices else ""
        if not text:
            raise LLMUnavailableError("AI service returned an empty response.")
        return text


OPENAI_COMPATIBLE = {
    # provider: (display name, base URL)
    "groq": ("Groq", "https://api.groq.com/openai/v1"),
    "cerebras": ("Cerebras", "https://api.cerebras.ai/v1"),
    "deepseek": ("DeepSeek", "https://api.deepseek.com/v1"),
    "openrouter": ("OpenRouter", "https://openrouter.ai/api/v1"),
    # Google's OpenAI-compatible endpoint for Gemini.
    "gemini": ("Google Gemini", "https://generativelanguage.googleapis.com/v1beta/openai"),
}


_THOUGHT_END = "<unused95>"


def strip_thinking(text: str) -> str:
    """MedGemma 1.5 always writes its reasoning first ("<unused94> thought ... <unused95> answer").

    Only the answer is kept. Unfinished reasoning (the length limit was hit) leaves nothing, so the caller reports
    it instead of showing half a thought to the doctor."""
    if "<unused94>" not in text and _THOUGHT_END not in text:
        return text
    return text.split(_THOUGHT_END, 1)[1].strip() if _THOUGHT_END in text else ""


_DURATION = re.compile(r"(?:(\d+(?:\.\d+)?)h)?(?:(\d+(?:\.\d+)?)m(?!s))?(?:(\d+(?:\.\d+)?)s)?(?:(\d+(?:\.\d+)?)ms)?$")


def retry_after_seconds(headers) -> float | None:
    """Seconds until a rate limit resets, from Retry-After or x-ratelimit-reset-* ("32.09s", "1m2s", "250ms")."""
    value = headers.get("retry-after")
    if value:
        try:
            return float(value)
        except ValueError:
            pass
    waits = {}
    for kind in ("tokens", "requests"):
        raw = (headers.get(f"x-ratelimit-reset-{kind}") or "").strip()
        m = _DURATION.match(raw) if raw else None
        if m and any(m.groups()):
            h, mi, s, ms = (float(x) if x else 0.0 for x in m.groups())
            waits[kind] = h * 3600 + mi * 60 + s + ms / 1000
    if not waits:
        return None
    # Use the reset time of the limit that is actually used up.
    exhausted = [k for k in waits if str(headers.get(f"x-ratelimit-remaining-{k}", "")).strip() in ("0", "0.0")]
    return max(waits[k] for k in exhausted) if exhausted else min(waits.values())


class OpenAICompatibleLLM(LLMClient):
    """Groq / Cerebras / DeepSeek / OpenRouter (OpenAI-style chat completions).

    On a per-minute rate limit it waits (up to `max_wait` seconds) and retries once,
    so users see a slower answer instead of an error. Fallback chains set max_wait=0
    on all but the last provider so they switch provider immediately instead.
    """

    def __init__(self, provider: str, api_key: str, model: str, timeout: int, reasoning_effort: str | None = "low",
                 base_url: str | None = None):
        self.provider = provider
        self.label, default_url = OPENAI_COMPATIBLE[provider]
        self.model = model
        self._url = (base_url or default_url).rstrip("/") + "/chat/completions"
        self._headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        self._timeout = timeout
        self._reasoning_effort = reasoning_effort
        self.max_wait = get_settings().llm_max_rate_limit_wait

    def complete(self, system: str, user: str, max_tokens: int = 900) -> str:
        import httpx

        payload = {
            "model": self.model,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "max_tokens": max_tokens,
            "temperature": 0.1,
        }
        payload.update(self._reasoning_options())
        res = self._post(payload)
        waited = 0.0
        for _ in range(3):  # up to 3 retries while the total wait stays within max_wait
            if res.status_code != 429:
                break
            wait = retry_after_seconds(res.headers)
            if wait is None or waited + wait > self.max_wait:
                break
            log.info("%s rate limit: waiting %.1fs and retrying", self.label, wait)
            time.sleep(wait + 0.5)
            waited += wait + 0.5
            res = self._post(payload)
        if res.status_code == 429:
            wait = retry_after_seconds(res.headers)
            when = f"in about {int(wait) + 1} seconds" if wait is not None and wait < 120 else "in a minute"
            raise LLMUnavailableError(
                f"AI service is busy ({self.label} free-tier limit reached). Please try again {when}.",
                "AI_RATE_LIMITED",
                retry_after=wait,
            )
        if res.status_code in (401, 403):
            raise LLMUnavailableError(f"AI service is currently unavailable (the {self.label} API key was rejected).")
        if res.status_code == 402:
            raise LLMUnavailableError(
                f"AI service is currently unavailable: the {self.label} account has no remaining credit.",
                "AI_CREDITS_EXHAUSTED",
            )
        if res.status_code == 404 or (res.status_code == 400 and "model" in res.text.lower()):
            raise LLMUnavailableError(
                f"AI service is currently unavailable: {self.label} does not offer the model '{self.model}'. "
                "Check the model name in backend/.env (run: python -m app.modules.ai.check).",
                "AI_MODEL_NOT_FOUND",
            )
        if res.status_code >= 400:
            raise LLMUnavailableError()
        try:
            choice = res.json()["choices"][0]
            text = (choice["message"].get("content") or "").strip()
        except (ValueError, KeyError, IndexError, TypeError, AttributeError):
            raise LLMUnavailableError("AI service returned an unexpected response.")
        if text and choice.get("finish_reason") == "length":
            return text + "\n\n_(This answer reached its length limit and may be incomplete. Ask a narrower question for more detail.)_"
        if not text:
            if choice.get("finish_reason") == "length":
                # Thinking models can spend the whole answer budget on hidden reasoning.
                raise LLMUnavailableError(f"{self.label} ({self.model}) ran out of answer space while reasoning.")
            raise LLMUnavailableError("AI service returned an empty response.")
        return text

    def _reasoning_options(self) -> dict:
        """Keep "thinking" models short so the answer fits in max_tokens."""
        model = self.model.lower()
        if self.provider == "gemini":
            # Gemini's "thinking" counts toward max_tokens; with "low" it could use ~85% of a
            # summary's budget and cut the answer short, so it is switched off.
            return {"reasoning_effort": "none"}
        if self.provider == "openrouter":
            return {"reasoning": {"enabled": False}} if "qwen" in model else {"reasoning": {"exclude": True}}
        if "gpt-oss" in model and self._reasoning_effort:
            return {"reasoning_effort": self._reasoning_effort}
        if self.provider == "groq" and "qwen" in model:
            return {"reasoning_effort": "none"}
        return {}

    def _post(self, payload: dict):
        import httpx

        try:
            return httpx.post(self._url, json=payload, headers=self._headers, timeout=self._timeout)
        except httpx.TimeoutException:
            raise LLMUnavailableError("AI service timed out. Please try again.", "AI_TIMEOUT")
        except httpx.HTTPError:
            raise LLMUnavailableError(f"AI service is currently unavailable (could not reach {self.label}).")


class OllamaLLM(LLMClient):
    """MedGemma (or any model) on this computer through Ollama's own chat API.

    Ollama's OpenAI-style endpoint always uses the server's default context window (4096 tokens), which cut off the
    start of longer prompts (records + report text) without any error. The native API sets the window per request."""

    provider = "ollama"
    label = "Ollama (local MedGemma)"

    def __init__(self, base_url: str, model: str, timeout: int, num_ctx: int):
        self.model = model
        self._url = base_url.rstrip("/").removesuffix("/v1") + "/api/chat"
        # A local model on a laptop is slower than a hosted one, and MedGemma 1.5 reasons before answering.
        self._timeout = max(timeout, 180)
        self._num_ctx = num_ctx
        self.max_wait = 0  # no rate limits locally

    def complete(self, system: str, user: str, max_tokens: int = 900) -> str:
        import httpx

        payload = {
            "model": self.model,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "stream": False,
            # +1500: room for the reasoning MedGemma 1.5 writes before every answer.
            "options": {"temperature": 0.1, "num_predict": max_tokens + 1500, "num_ctx": self._num_ctx},
        }
        try:
            res = httpx.post(self._url, json=payload, timeout=self._timeout)
        except httpx.TimeoutException:
            raise LLMUnavailableError("AI service timed out. Please try again.", "AI_TIMEOUT")
        except httpx.HTTPError:
            raise LLMUnavailableError("AI service is currently unavailable: the local Ollama server is not running "
                                      "(start the Ollama app, or run: ollama serve).")
        if res.status_code == 404:
            raise LLMUnavailableError(
                f"AI service is currently unavailable: the local model '{self.model}' is not downloaded yet "
                f"(run: ollama pull {self.model}).",
                "AI_MODEL_NOT_FOUND",
            )
        if res.status_code >= 400:
            raise LLMUnavailableError()
        try:
            data = res.json()
            raw = (data["message"].get("content") or "").strip()
        except (ValueError, KeyError, TypeError, AttributeError):
            raise LLMUnavailableError("AI service returned an unexpected response.")
        text = strip_thinking(raw)
        if data.get("done_reason") == "length":
            if not text:
                raise LLMUnavailableError(f"{self.label} ({self.model}) ran out of answer space while reasoning.")
            return text + "\n\n_(This answer reached its length limit and may be incomplete. Ask a narrower question for more detail.)_"
        if not text:
            raise LLMUnavailableError("AI service returned an empty response.")
        return text


class FallbackLLM(LLMClient):
    """Tries each configured provider in order until one answers."""

    def __init__(self, clients: list[LLMClient]):
        self.clients = clients
        self.model = clients[0].model

    def complete(self, system: str, user: str, max_tokens: int = 900) -> str:
        last: LLMUnavailableError | None = None
        waits: list[tuple[float, LLMClient]] = []
        for client in self.clients:
            try:
                return self._use(client, system, user, max_tokens)
            except LLMUnavailableError as exc:
                log.warning("LLM %s/%s failed (%s); trying next.", getattr(client, "provider", "?"), client.model, exc.code)
                last = exc
                if exc.code == "AI_RATE_LIMITED" and exc.retry_after is not None:
                    waits.append((exc.retry_after, client))
        # Everything is busy: wait for whichever frees up first, if that's soon enough.
        limit = get_settings().llm_max_rate_limit_wait
        if waits:
            wait, client = min(waits, key=lambda w: w[0])
            if wait <= limit:
                log.info("All AI providers busy; waiting %.1fs for %s", wait, client.model)
                time.sleep(wait + 0.5)
                try:
                    return self._use(client, system, user, max_tokens)
                except LLMUnavailableError as exc:
                    last = exc
        raise last or LLMUnavailableError()

    def _use(self, client: LLMClient, system: str, user: str, max_tokens: int) -> str:
        out = client.complete(system, user, max_tokens)
        self.model = client.model  # report the model that actually answered
        return out


def build_client(provider: str, model: str | None = None) -> LLMClient | None:
    s = get_settings()
    key, model = s.llm_key(provider), model or s.llm_model_for(provider)
    if not key or not model:
        return None
    if provider == "ollama":
        return OllamaLLM(s.ollama_base_url, model, s.ai_timeout_seconds, s.ollama_num_ctx)
    if provider == "huggingface":
        client = HuggingFaceLLM(key, model, s.ai_timeout_seconds)
        client.provider = "huggingface"
        return client
    return OpenAICompatibleLLM(provider, key, model, s.ai_timeout_seconds, s.llm_reasoning_effort)


def get_llm() -> LLMClient:
    """Returns the configured client(s). Raises LLMUnavailableError when none is configured.

    Not cached: it is cheap, and a new request always sees the current settings."""
    s = get_settings()
    clients = [c for c in (build_client(p, m) for p, m in s.llm_chain) if c]
    if not clients:
        env = "HF_TOKEN" if s.llm_provider == "huggingface" else f"{s.llm_provider.upper()}_API_KEY"
        raise LLMUnavailableError(f"AI service is currently unavailable ({env} is not configured on the server).")
    if len(clients) == 1:
        return clients[0]
    for c in clients:
        c.max_wait = 0  # switch to the next provider immediately; FallbackLLM waits only if all are busy
    return FallbackLLM(clients)
