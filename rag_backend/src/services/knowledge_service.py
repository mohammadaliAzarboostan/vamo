
from ingestion.loader import DocumentLoader
from ingestion.chunker import DocumentChunker
from ingestion.indexer import DocumentIndexer


class KnowledgeService:
    def __init__(self):
        self.loader = DocumentLoader()
        self.chunker = DocumentChunker()
        self.indexer = DocumentIndexer()

    def add_knowledge(
        self,
        file_path: str,
        business_id: str,
    ) -> dict:
        try:
            # Load document
            documents = self.loader.load(file_path)

            if not documents:
                return {
                    "success": False,
                    "message": "فایلی برای پردازش پیدا نشد."
                }

            # Split document into chunks
            chunks = self.chunker.split(documents)

            if not chunks:
                return {
                    "success": False,
                    "message": "محتوایی برای ذخیره‌سازی پیدا نشد."
                }

            # Add business metadata
            for chunk in chunks:
                if hasattr(chunk, "metadata"):
                    chunk.metadata["business_id"] = business_id
                elif isinstance(chunk, dict):
                    chunk.setdefault("metadata", {})
                    chunk["metadata"]["business_id"] = business_id

            # Store chunks in vector database
            self.indexer.index(chunks)

            return {
                "success": True,
                "message": "اطلاعات کسب‌وکار با موفقیت ثبت شد.",
                "chunks_count": len(chunks),
            }

        except Exception as error:
            return {
                "success": False,
                "message": "خطا در ثبت اطلاعات کسب‌وکار.",
                "error": str(error),
            }
