"""Rebuild the document-search index (Chroma) for every stored document.

Needed after changing EMBEDDING_PROVIDER, because each provider has its own collection.

    cd full-system/backend && .venv/bin/python -m app.modules.ai.reindex
"""

from sqlalchemy import select

from app.modules.ai import vector_store
from app.core.config import get_settings
from app.db.session import SessionLocal
from app.models import Document
from app.modules.records.documents import index_document


def main() -> None:
    s = get_settings()
    print(f"Embedding provider: {s.embedding_provider}")
    vector_store.reset_collection()
    with SessionLocal() as db:
        docs = db.scalars(select(Document).order_by(Document.id)).all()
        counts: dict[str, int] = {}
        for doc in docs:
            index_document(db, doc)
            counts[doc.index_status] = counts.get(doc.index_status, 0) + 1
            print(f"  {doc.id}  {doc.index_status:8}  {doc.chunk_count or 0:3} chunks  {doc.title}")
    print("Done: " + ", ".join(f"{n} {status}" for status, n in sorted(counts.items())))


if __name__ == "__main__":
    main()
