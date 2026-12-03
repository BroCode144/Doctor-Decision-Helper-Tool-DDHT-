"""In-memory stand-in for chromadb, used ONLY for mutation testing.
The real chromadb Rust client crashes in forked processes on macOS (SIGTRAP), and mutmut forks one child per mutant."""
import math

def _match(meta, where):
    return not where or all(meta.get(k) == v for k, v in where.items())

class _Collection:
    def __init__(self): self.rows = {}
    def add(self, ids, documents, embeddings, metadatas):
        for i, d, e, m in zip(ids, documents, embeddings, metadatas): self.rows[i] = (d, list(e), dict(m))
    upsert = add
    def delete(self, ids=None, where=None):
        for i in [i for i, r in self.rows.items() if (ids is None or i in ids) and _match(r[2], where)]: del self.rows[i]
    def get(self, ids=None, where=None, include=None):
        hit = [(i, r) for i, r in self.rows.items() if (ids is None or i in ids) and _match(r[2], where)]
        return {"ids": [i for i, _ in hit], "documents": [r[0] for _, r in hit], "metadatas": [r[2] for _, r in hit]}
    def count(self): return len(self.rows)
    def query(self, query_embeddings, n_results=10, where=None, include=None):
        out = {"ids": [], "documents": [], "metadatas": [], "distances": []}
        for q in query_embeddings:
            def dist(e):
                dot = sum(a * b for a, b in zip(q, e)); n = math.sqrt(sum(a*a for a in q)) * math.sqrt(sum(b*b for b in e))
                return 1 - dot / n if n else 1.0
            hit = sorted(((dist(r[1]), i, r) for i, r in self.rows.items() if _match(r[2], where)), key=lambda t: t[0])[:n_results]
            out["ids"].append([h[1] for h in hit]); out["documents"].append([h[2][0] for h in hit])
            out["metadatas"].append([h[2][2] for h in hit]); out["distances"].append([h[0] for h in hit])
        return out

class PersistentClient:
    _store = {}
    def __init__(self, path=None, settings=None): self.cols = PersistentClient._store.setdefault(path, {})
    def get_or_create_collection(self, name, metadata=None, **kw): return self.cols.setdefault(name, _Collection())
    get_collection = create_collection = get_or_create_collection
    def delete_collection(self, name):
        if name not in self.cols: raise ValueError(name)
        del self.cols[name]
