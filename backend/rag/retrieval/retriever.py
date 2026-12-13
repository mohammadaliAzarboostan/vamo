from backend.core.config import settings
from backend.rag.retrieval.embeddings import embedding_service
from backend.rag.retrieval.reranker import reranker
from backend.rag.retrieval.vector_store import vector_store
from backend.rag.text_norm import expand_query_tokens, tokens


class Retriever:
    def retrieve(self, query: str, business_id: str, top_k: int | None = None) -> list[dict]:
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")
        if not business_id or not business_id.strip():
            raise ValueError("business_id is required.")

        limit = top_k or settings.TOP_K
        query_tokens = expand_query_tokens(query)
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
            text_tokens = set(tokens(document))
            overlap = sum(1 for token in query_tokens if token in text_tokens)
            coverage = overlap / len(query_tokens) if query_tokens else 0.0
            cosine = max(0.0, 1.0 - distance)
            if coverage == 0 and cosine < 0.22:
                continue
            documents.append({
                "id": doc_id,
                "text": document,
                "content": document,
                "metadata": metadata or {},
                "distance": distance,
                "score": round(0.4 * cosine + 0.6 * coverage, 4),
            })
        documents.sort(key=lambda item: item["score"], reverse=True)
        ranked = reranker.rerank(query, documents, top_k=limit)
        if not ranked:
            return []
        floor = max(0.25, ranked[0]["rerank_score"] * 0.55)
        return [item for item in ranked if item["rerank_score"] >= floor]


retriever = Retriever()
