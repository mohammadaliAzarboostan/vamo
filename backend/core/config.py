from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):
    APP_NAME: str = "Vamo"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    APP_PREFIX: str = "/api/v1"
    DATABASE_URL: str = "sqlite+aiosqlite:///./vamo.db"

    KAVENEGAR_API_KEY: str = ""
    KAVENEGAR_TEMPLATE: str = "vamo-otp"
    LLM_API_KEY: str = ""
    LLM_BASE_URL: str = "https://api.openai.com/v1"
    LLM_MODEL: str = "gpt-4o-mini"

    CHUNK_SIZE: int = 800
    CHUNK_OVERLAP: int = 150
    TOP_K: int = 4
    CHROMA_PATH: str = str(ROOT / "data" / "index")
    COLLECTION_NAME: str = "vamo_knowledge"

    model_config = SettingsConfigDict(env_file=ROOT / ".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
