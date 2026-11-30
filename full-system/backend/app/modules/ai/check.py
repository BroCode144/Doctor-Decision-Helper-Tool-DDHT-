"""Check the AI provider settings in backend/.env.

    cd full-system/backend && .venv/bin/python -m app.modules.ai.check

Lists the models each configured key can use and sends one short test
question through the same client the app uses (including fallbacks).
"""

import time

import httpx

from app.modules.ai.agent import SYSTEM_PROMPT, _normalize_citations
from app.modules.ai.llm import OPENAI_COMPATIBLE, LLMUnavailableError, get_llm
from app.core.config import get_settings

TEST_PROMPT = (
    "QUESTION: What diagnoses are present?\n\nCONTEXT:\n"
    "[S1] (DIAGNOSIS, 2026-04-18, id DIA-002)\nDocumented diagnosis: Essential hypertension, stage 1."
)


def list_models(provider: str, key: str) -> list[str]:
    if provider == "ollama":
        base = get_settings().ollama_base_url.rstrip("/").removesuffix("/v1")
        res = httpx.get(base + "/api/tags", timeout=20)
        res.raise_for_status()
        return sorted(m["name"] for m in res.json().get("models", []))
    _, base = OPENAI_COMPATIBLE[provider]
    res = httpx.get(base.rstrip("/") + "/models", headers={"Authorization": f"Bearer {key}"}, timeout=20)
    res.raise_for_status()
    return sorted(m["id"].removeprefix("models/") for m in res.json().get("data", []))  # Gemini prefixes ids


def main() -> None:
    s = get_settings()
    print(f"Order tried: {'  ->  '.join(f'{p}:{m}' for p, m in s.llm_chain)}\n")
    for provider, model in s.llm_chain:
        key = s.llm_key(provider)
        print(f"[{provider}] model: {model or '(not set)'}    key: {'set' if key else 'MISSING'}")
        if key and (provider in OPENAI_COMPATIBLE or provider == "ollama"):
            try:
                models = list_models(provider, key)
                mark = "OK - available" if model in models else "NOT in this key's model list"
                print(f"   model check: {mark}")
                print("   models this key can use: " + ", ".join(models[:40]) + (" ..." if len(models) > 40 else ""))
            except Exception as exc:  # network / auth problems
                print(f"   could not list models: {exc.__class__.__name__}: {exc}")
        print()
    try:
        llm = get_llm()
        t = time.time()
        answer = _normalize_citations(llm.complete(SYSTEM_PROMPT, TEST_PROMPT, max_tokens=300))
        print(f"Test answer from {llm.model} in {time.time() - t:.1f}s:\n{answer}")
        print("\nAI is working." if "[S1]" in answer else "\nAI answered, but without the expected [S1] citation.")
    except LLMUnavailableError as exc:
        print(f"AI is NOT working: {exc.message}")


if __name__ == "__main__":
    main()
