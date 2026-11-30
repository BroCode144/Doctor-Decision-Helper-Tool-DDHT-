"""Embedding providers.

The embedding model is configured separately from the generative model
(OLLAMA_EMBEDDING_MODEL / HF_EMBEDDING_MODEL vs the chat model): MedGemma is NOT used for embeddings.

- OllamaEmbeddings: all-MiniLM-L6-v2 on this computer through Ollama (default; free, nothing leaves the machine).
- HuggingFaceEmbeddings: HF Inference API feature-extraction (needs HF_TOKEN and Hugging Face credit).
- HashingEmbeddings: deterministic, local, lexical feature-hashing vectors.
  Used for offline development and the automated test-suite. It is a real
  (bag-of-words) vector representation, not a semantic model, and is
  documented as such.
"""

import hashlib
import math
import re
from abc import ABC, abstractmethod
from functools import lru_cache

from app.core.config import get_settings


class EmbeddingError(Exception):
    """Raised when embeddings cannot be generated."""


class EmbeddingProvider(ABC):
    name: str

    @abstractmethod
    def embed(self, texts: list[str]) -> list[list[float]]: ...


class HashingEmbeddings(EmbeddingProvider):
    name = "hash"

    def __init__(self, dim: int = 512):
        self.dim = dim

    def _tokens(self, text: str) -> list[str]:
        words = re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", text.lower())
        return words + [f"{a} {b}" for a, b in zip(words, words[1:])]

    def embed(self, texts: list[str]) -> list[list[float]]:
        out = []
        for text in texts:
            vec = [0.0] * self.dim
            for tok in self._tokens(text):
                h = int.from_bytes(hashlib.blake2b(tok.encode(), digest_size=8).digest(), "big")
                vec[h % self.dim] += 1.0 if (h >> 63) & 1 else -1.0
            norm = math.sqrt(sum(v * v for v in vec)) or 1.0
            out.append([v / norm for v in vec])
        return out


class OllamaEmbeddings(EmbeddingProvider):
    name = "ollama"

    def __init__(self, base_url: str, model: str, timeout: int):
        self.url = base_url.rstrip("/").removesuffix("/v1") + "/api/embed"
        self.model = model
        self.timeout = timeout

    def embed(self, texts: list[str]) -> list[list[float]]:
        import httpx

        try:
            res = httpx.post(self.url, json={"model": self.model, "input": texts}, timeout=self.timeout)
        except httpx.HTTPError as exc:
            raise EmbeddingError("Embedding service failed: the local Ollama server is not running.") from exc
        if res.status_code == 404:
            raise EmbeddingError(f"Embedding model '{self.model}' is not downloaded (run: ollama pull {self.model}).")
        if res.status_code >= 400:
            raise EmbeddingError(f"Embedding service failed (Ollama HTTP {res.status_code}).")
        try:
            vectors = res.json()["embeddings"]
        except (ValueError, KeyError) as exc:
            raise EmbeddingError("Embedding service returned an unexpected response.") from exc
        if len(vectors) != len(texts):
            raise EmbeddingError("Embedding service returned the wrong number of vectors.")
        return [[float(x) for x in v] for v in vectors]


class HuggingFaceEmbeddings(EmbeddingProvider):
    name = "huggingface"

    def __init__(self, token: str, model: str, timeout: int):
        from huggingface_hub import InferenceClient

        self.model = model
        self.client = InferenceClient(provider="hf-inference", api_key=token, timeout=timeout)

    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        try:
            for text in texts:
                arr = self.client.feature_extraction(text, model=self.model)
                data = arr.tolist() if hasattr(arr, "tolist") else arr
                # Some models return token-level vectors -> mean-pool them.
                while isinstance(data, list) and data and isinstance(data[0], list) and isinstance(data[0][0], list):
                    data = data[0]
                if data and isinstance(data[0], list):
                    n = len(data)
                    data = [sum(col) / n for col in zip(*data)]
                vectors.append([float(x) for x in data])
        except Exception as exc:  # network, auth, rate-limit, model loading ...
            raise EmbeddingError(f"Embedding service failed: {exc.__class__.__name__}") from exc
        return vectors


@lru_cache
def get_embedding_provider() -> EmbeddingProvider:
    s = get_settings()
    if s.embedding_provider == "hash":
        return HashingEmbeddings()
    if s.embedding_provider == "ollama":
        return OllamaEmbeddings(s.ollama_base_url, s.ollama_embedding_model, s.ai_timeout_seconds)
    if s.embedding_provider == "huggingface":
        if not s.hf_token:
            raise EmbeddingError("HF_TOKEN is not configured, so embeddings cannot be generated.")
        return HuggingFaceEmbeddings(s.hf_token, s.hf_embedding_model, s.ai_timeout_seconds)
    raise EmbeddingError(f"Unknown EMBEDDING_PROVIDER '{s.embedding_provider}'.")
