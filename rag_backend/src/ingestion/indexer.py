
from pathlib import Path

from rag_backend.src.ingestion.loader import loader
from rag_backend.src.ingestion.chunker import chunker


class DocumentIndexer:

    def process_file(self, file_path: str) -> list[dict]:
        document = loader.load(file_path)

        text_chunks = chunker.split_text(
            document["text"]
        )

        indexed_documents = []

        for index, chunk in enumerate(text_chunks):
            indexed_documents.append({
                "id": f"{Path(file_path).stem}_{index}",
                "text": chunk,
                "metadata": {
                    "filename": document["filename"],
                    "file_type": document["file_type"],
                    "chunk_index": index,
                }
            })

        return indexed_documents


indexer = DocumentIndexer()
