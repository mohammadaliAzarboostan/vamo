
import os
from pathlib import Path
from dotenv import load_dotenv

# مسیر پوشه اصلی rag_backend
BASE_DIR = Path(__file__).resolve().parent.parent

# بارگذاری تنظیمات از فایل .env
load_dotenv(BASE_DIR / ".env")


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "VAMO RAG Backend")
    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG: bool = os.getenv("DEBUG", "true").lower() == "true"

    HOST: str = os.getenv("HOST", "127.0.0.1")
    PORT: int = int(os.getenv("PORT", "8000"))

    # تنظیمات مدل زبانی
    LLM_API_KEY: str = os.getenv("LLM_API_KEY", "")
    LLM_BASE_URL: str = os.getenv("LLM_BASE_URL", "")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "")

    # مدل Embedding
    EMBEDDING_MODEL: str = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # تنظیمات ChromaDB
    CHROMA_PATH: str = os.getenv(
        "CHROMA_PATH",
        str(BASE_DIR / "data" / "chroma")
    )

    COLLECTION_NAME: str = os.getenv(
        "COLLECTION_NAME",
        "vamo_knowledge"
    )

    # تنظیمات RAG
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", "800"))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", "150"))
    TOP_K: int = int(os.getenv("TOP_K", "5"))


# ساخت نمونه تنظیمات برای استفاده در کل پروژه
settings = Settings()
