from datetime import datetime, timezone
from pathlib import Path

from backend.rag.ingestion.chunker import chunker
from backend.rag.ingestion.loader import load_document
from backend.rag.retrieval.embeddings import embedding_service
from backend.rag.retrieval.vector_store import vector_store


class DocumentIndexer:
    def index_texts(self, business_id: str, items: list[tuple[str, str]]) -> int:
        ids: list[str] = []
        documents: list[str] = []
        metadatas: list[dict] = []
        for source, text in items:
            vector_store.delete_source(business_id, source)
            for index, chunk in enumerate(chunker.split_text(text)):
                ids.append(f"{business_id}:{source}:{index}")
                documents.append(chunk)
                metadatas.append({
                    "business_id": business_id,
                    "source": source,
                    "chunk_index": index,
                    "indexed_at": datetime.now(timezone.utc).isoformat(),
                })
        if not documents:
            return 0
        vector_store.add_documents(
            ids=ids,
            documents=documents,
            embeddings=embedding_service.embed_texts(documents),
            metadatas=metadatas,
        )
        return len(documents)

    def process_file(self, file_path: str, business_id: str) -> int:
        document = load_document(file_path)
        stem = Path(file_path).stem
        return self.index_texts(business_id, [(stem, document["content"])])


indexer = DocumentIndexer()
