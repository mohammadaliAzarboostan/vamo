import json
from pathlib import Path

from backend.core.config import settings


def _cosine(left: list[float], right: list[float]) -> float:
    return sum(a * b for a, b in zip(left, right))


class VectorStore:
    """Local cosine index. Chroma is optional and not required to boot."""

    def __init__(self) -> None:
        self.path = Path(settings.CHROMA_PATH)
        self.path.mkdir(parents=True, exist_ok=True)
        self.file = self.path / f"{settings.COLLECTION_NAME}.json"
        self.rows: list[dict] = []
        if self.file.exists():
            self.rows = json.loads(self.file.read_text(encoding="utf-8"))

    def _save(self) -> None:
        self.file.write_text(json.dumps(self.rows, ensure_ascii=False), encoding="utf-8")

    def add_documents(self, ids, documents, embeddings, metadatas=None) -> None:
        if not ids:
            return
        if not (len(ids) == len(documents) == len(embeddings)):
            raise ValueError("Input lengths must match.")
        metadatas = metadatas or [{} for _ in ids]
        existing = {row["id"]: row for row in self.rows}
        for doc_id, document, embedding, metadata in zip(ids, documents, embeddings, metadatas):
            existing[doc_id] = {
                "id": doc_id,
                "document": document,
                "embedding": embedding,
                "metadata": metadata or {},
            }
        self.rows = list(existing.values())
        self._save()

    def delete_source(self, business_id: str, source: str) -> None:
        self.rows = [
            row for row in self.rows
            if not (
                (row.get("metadata") or {}).get("business_id") == business_id
                and (row.get("metadata") or {}).get("source") == source
            )
        ]
        self._save()

    def search(self, query_embedding, top_k=None, where=None):
        scored = []
        for row in self.rows:
            metadata = row.get("metadata") or {}
            if where and any(metadata.get(key) != value for key, value in where.items()):
                continue
            distance = 1 - _cosine(query_embedding, row["embedding"])
            scored.append((distance, row))
        scored.sort(key=lambda item: item[0])
        chosen = scored[: top_k or settings.TOP_K]
        return {
            "ids": [[row["id"] for _, row in chosen]],
            "documents": [[row["document"] for _, row in chosen]],
            "metadatas": [[row["metadata"] for _, row in chosen]],
            "distances": [[distance for distance, _ in chosen]],
        }

    def count(self) -> int:
        return len(self.rows)


vector_store = VectorStore()
