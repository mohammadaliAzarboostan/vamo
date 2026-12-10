
from rag_backend.src.retrieval.embeddings import embedding_service
from rag_backend.src.retrieval.vector_store import vector_store


class Retriever:
    def __init__(self):
        self.embedding_service = embedding_service
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        top_k: int | None = None
    ) -> list[dict]:

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        query_embedding = self.embedding_service.embed_text(
            query
        )

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        retrieved_documents = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]
        ids = results.get("ids", [[]])[0]

        for doc_id, document, metadata, distance in zip(
            ids,
            documents,
            metadatas,
            distances
        ):
            retrieved_documents.append({
                "id": doc_id,
                "content": document,
                "metadata": metadata or {},
                "distance": distance
            })

        return retrieved_documents


retriever = Retriever()
