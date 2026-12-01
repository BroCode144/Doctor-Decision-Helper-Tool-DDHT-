"""Live checks against Hugging Face. Skipped unless a real HF_TOKEN is present
in the environment when pytest starts (never runs in offline CI)."""

import os

import pytest

TOKEN = os.environ.get("HF_TOKEN_TEST_BACKUP", "").strip()
pytestmark = pytest.mark.skipif(not TOKEN or TOKEN == "your_actual_token_here", reason="HF_TOKEN not configured")


def test_llama_3_3_70b_answers_from_context_only():
    from app.modules.ai.agent import SYSTEM_PROMPT
    from app.modules.ai.llm import HuggingFaceLLM

    llm = HuggingFaceLLM(TOKEN, "meta-llama/Llama-3.3-70B-Instruct", 90)
    out = llm.complete(SYSTEM_PROMPT, "QUESTION: What diagnoses are present?\n\nCONTEXT:\n[S1] (DIAGNOSIS, 2026-04-18)\n"
                                      "Documented diagnosis: Essential hypertension, stage 1.")
    assert "[S1]" in out and "hypertension" in out.lower()


def test_hf_embeddings():
    from app.modules.ai.embeddings import HuggingFaceEmbeddings

    vecs = HuggingFaceEmbeddings(TOKEN, "sentence-transformers/all-MiniLM-L6-v2", 60).embed(["blood pressure", "lipid profile"])
    assert len(vecs) == 2 and len(vecs[0]) > 100
