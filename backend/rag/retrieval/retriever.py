from backend.core.config import settings
from backend.rag.retrieval.embeddings import embedding_service
from backend.rag.retrieval.reranker import reranker
from backend.rag.retrieval.scoring import coverage
from backend.rag.retrieval.vector_store import vector_store


class Retriever:
    def retrieve(self, query: str, business_id: str, top_k: int | None = None) -> list[dict]:
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")
        if not business_id or not business_id.strip():
            raise ValueError("business_id is required.")

        limit = top_k or settings.TOP_K
        results = vector_store.search(
            query_embedding=embedding_service.embed_text(query, expand=True),
            top_k=max(limit * 4, limit),
            where={"business_id": business_id},
        )
        documents = []
        for doc_id, document, metadata, distance in zip(
            results["ids"][0],
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            direct, blended = coverage(query, document)
            cosine = max(0.0, 1.0 - distance)
            if direct == 0 and blended == 0 and cosine < 0.22:
                continue
            documents.append({
                "id": doc_id,
                "text": document,
                "content": document,
                "metadata": metadata or {},
                "distance": distance,
                "direct": round(direct, 4),
                "score": round(0.35 * cosine + 0.65 * blended, 4),
            })
        documents.sort(key=lambda item: item["score"], reverse=True)
        ranked = reranker.rerank(query, documents, top_k=limit)
        if not ranked:
            return []
        floor = max(0.25, ranked[0]["rerank_score"] * 0.55)
        return [
            item for item in ranked
            if item["rerank_score"] >= floor or item.get("direct", 0) >= 0.5
        ]


retriever = Retriever()
