from backend.rag.retrieval.embeddings import embedding_service
from backend.rag.retrieval.vector_store import vector_store


class Retriever:
    def retrieve(self, query: str, business_id: str, top_k: int | None = None) -> list[dict]:
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")
        if not business_id or not business_id.strip():
            raise ValueError("business_id is required.")

        results = vector_store.search(
            query_embedding=embedding_service.embed_text(query),
            top_k=top_k,
            where={"business_id": business_id},
        )
        documents = []
        for doc_id, document, metadata, distance in zip(
            results["ids"][0],
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ):
            if distance > 0.82:
                continue
            documents.append({
                "id": doc_id,
                "text": document,
                "content": document,
                "metadata": metadata or {},
                "distance": distance,
            })
        return documents


retriever = Retriever()
