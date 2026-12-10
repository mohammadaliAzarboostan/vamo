
import chromadb

from rag_backend.src.core.config import settings


class VectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=settings.CHROMA_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name=settings.COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        ids: list[str],
        documents: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict] | None = None
    ):
        if not ids:
            return

        if not (
            len(ids) == len(documents) == len(embeddings)
        ):
            raise ValueError("Input lengths must match.")

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int | None = None
    ):
        return self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k or settings.TOP_K,
            include=["documents", "metadatas", "distances"]
        )

    def delete_documents(self, ids: list[str]):
        if ids:
            self.collection.delete(ids=ids)

    def count(self) -> int:
        return self.collection.count()


vector_store = VectorStore()
