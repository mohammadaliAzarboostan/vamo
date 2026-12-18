from backend.rag.retrieval.scoring import coverage


class Reranker:
    """Token-overlap rerank. No downloaded cross-encoder, so the app still boots offline."""

    def rerank(self, query: str, documents: list[dict], top_k: int = 5) -> list[dict]:
        if not query or not documents:
            return []

        ranked = []
        for document in documents:
            text = document.get("content") or document.get("text") or ""
            direct, blended = coverage(query, text)
            updated = document.copy()
            updated["direct"] = round(direct, 4)
            updated["rerank_score"] = 0.75 * blended + 0.25 * float(document.get("score") or 0)
            ranked.append(updated)

        ranked.sort(key=lambda item: (item["rerank_score"], -item.get("distance", 1.0)), reverse=True)
        return ranked[:top_k]


reranker = Reranker()
