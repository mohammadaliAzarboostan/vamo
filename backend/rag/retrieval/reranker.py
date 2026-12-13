from backend.rag.text_norm import expand_query_tokens, tokens


class Reranker:
    """Token-overlap rerank. No downloaded cross-encoder, so the app still boots offline."""

    def rerank(self, query: str, documents: list[dict], top_k: int = 5) -> list[dict]:
        if not query or not documents:
            return []

        query_tokens = expand_query_tokens(query)
        ranked = []
        for document in documents:
            text_tokens = set(tokens(document.get("content") or document.get("text") or ""))
            overlap = sum(1 for token in query_tokens if token in text_tokens)
            coverage = overlap / len(query_tokens) if query_tokens else 0.0
            updated = document.copy()
            lexical = coverage
            updated["rerank_score"] = 0.7 * lexical + 0.3 * float(document.get("score") or 0)
            ranked.append(updated)

        ranked.sort(key=lambda item: (item["rerank_score"], -item.get("distance", 1.0)), reverse=True)
        return ranked[:top_k]


reranker = Reranker()
