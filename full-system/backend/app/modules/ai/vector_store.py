"""Chroma vector store with mandatory patient-level filtering.

`query()` requires an AuthorizedPatientContext, so retrieval cannot happen
before authorization, and every query is filtered by that context's
patient_id. Callers additionally re-verify every hit against PostgreSQL
(see app.modules.ai.tools) — vector metadata alone is never trusted for authorization.
"""

from dataclasses import dataclass
from functools import lru_cache

from app.modules.ai.embeddings import EmbeddingError, get_embedding_provider
from app.core.config import get_settings
from app.shared.access_control import AuthorizedPatientContext


class VectorStoreError(Exception):
    pass


@dataclass
class ChunkHit:
    text: str
    document_id: str
    record_id: str | None
    patient_id: str
    record_type: str
    date: str
    title: str
    chunk_index: int
    distance: float


def _collection_name() -> str:
    s = get_settings()
    # One collection per embedding provider: vector dimensions differ.
    return f"{s.chroma_collection}_{s.embedding_provider}"


@lru_cache
def _client():
    try:
        import chromadb
        from chromadb.config import Settings as ChromaSettings

        s = get_settings()
        s.chroma_dir.mkdir(parents=True, exist_ok=True)
        return chromadb.PersistentClient(path=str(s.chroma_dir), settings=ChromaSettings(anonymized_telemetry=False))
    except Exception as exc:
        raise VectorStoreError("The vector database (Chroma) is unavailable.") from exc


def _collection():
    try:
        return _client().get_or_create_collection(name=_collection_name(), metadata={"hnsw:space": "cosine"})
    except VectorStoreError:
        raise
    except Exception as exc:
        raise VectorStoreError("The vector database (Chroma) is unavailable.") from exc


def reset_collection() -> None:
    """Drop all vectors (used by `init_db --reset` and the test-suite)."""
    try:
        _client().delete_collection(_collection_name())
    except VectorStoreError:
        raise
    except Exception:
        pass  # collection did not exist


def index_chunks(
    *, patient_id: str, document_id: str, record_id: str | None, record_type: str,
    date: str, title: str, chunks: list[str],
) -> int:
    if not chunks:
        return 0
    vectors = get_embedding_provider().embed(chunks)  # may raise EmbeddingError
    try:
        col = _collection()
        col.delete(where={"document_id": document_id})
        col.add(
            ids=[f"{document_id}::{i}" for i in range(len(chunks))],
            documents=chunks,
            embeddings=vectors,
            metadatas=[
                {
                    "patient_id": patient_id,
                    "document_id": document_id,
                    "record_id": record_id or "",
                    "record_type": record_type,
                    "date": date,
                    "title": title,
                    "chunk_index": i,
                }
                for i in range(len(chunks))
            ],
        )
    except VectorStoreError:
        raise
    except Exception as exc:
        raise VectorStoreError("Failed to store embeddings in the vector database.") from exc
    return len(chunks)


def query(ctx: AuthorizedPatientContext, text: str, k: int) -> list[ChunkHit]:
    if not isinstance(ctx, AuthorizedPatientContext):
        raise PermissionError("Vector retrieval requires an authorized patient context.")
    try:
        [vector] = get_embedding_provider().embed([text])
    except EmbeddingError:
        raise
    try:
        col = _collection()
        res = col.query(
            query_embeddings=[vector],
            n_results=k,
            where={"patient_id": ctx.patient_id},  # patient-specific filtering
            include=["documents", "metadatas", "distances"],
        )
    except Exception as exc:
        raise VectorStoreError("The vector database (Chroma) query failed.") from exc
    hits: list[ChunkHit] = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        if meta.get("patient_id") != ctx.patient_id:  # belt and braces
            continue
        hits.append(
            ChunkHit(
                text=doc, document_id=meta["document_id"], record_id=meta.get("record_id") or None,
                patient_id=meta["patient_id"], record_type=meta.get("record_type", ""),
                date=meta.get("date", ""), title=meta.get("title", ""),
                chunk_index=int(meta.get("chunk_index", 0)), distance=float(dist),
            )
        )
    return hits


def delete_document(document_id: str) -> None:
    """Remove every chunk of one document from the index."""
    try:
        _collection().delete(where={"document_id": document_id})
    except VectorStoreError:
        raise
    except Exception as exc:
        raise VectorStoreError("Failed to remove the document from the vector database.") from exc


def count_for_patient(patient_id: str) -> int:
    try:
        return len(_collection().get(where={"patient_id": patient_id}, include=[])["ids"])
    except Exception as exc:
        raise VectorStoreError("The vector database (Chroma) is unavailable.") from exc
