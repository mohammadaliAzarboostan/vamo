from pathlib import Path
from typing import Literal

from pydantic import Field , SecretStr , field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


ROOT = Path(__file__).resolve().parents[1]


class Settings(BaseSettings):

    # application
    APP_NAME: str = "Vamo"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT:Literal["development","testing","staging","production"] = "development"
    DEBUG: bool = False
    APP_PREFIX: str = "/api/v1"
  
    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./vamo.db"

    # Security
    SECRET_KEY: SecretStr = Field(
        default=SecretStr(""),
        description="application secret key. must be sent in production"
    )
    JWT_ALOGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30 , gt=0)
    REFRESH_TOKEN_EXPIRE_DAYS: int = Field(default=7, gt=0)

    # SMS
    KAVENEGAR_API_KEY: SecretStr = SecretStr("")
    KAVENEGAR_TEMPLATE: str = "vamo-otp"

    # LLM
    LLM_API_KEY: SecretStr = SecretStr("")
    LLM_BASE_URL: str = "https://api.openai.com/v1"
    LLM_MODEL: str = "gpt-4o-mini"

    # RAG
    CHUNK_SIZE: int = Field(default=800, gt=0)
    CHUNK_OVERLAP: int = Field(default=150, gt=0)
    TOP_K: int = Field(default=4,gt=0)
    CHROMA_PATH: Path = ROOT / "data" / "index"
    COLLECTION_NAME: str = "vamo_knowledge"

    # Storage
    UPLOAD_DIR: Path = ROOT / "data" / "uploads"
    MAX_UPLOAD_SIZE_MB : int = Field(default=20, gt=0)

    # API
    CORS_ORIGINS: list[str] = Field(default_factory=list)


    @field_validator("CHUNL_OVERLAP")
    @classmethod
    def valida_chunk_overlap(cls, value : int , info):
        chunk_size = info.data.get("CHUNK_SIZE",800)
        if value >= chunk_size:
            raise ValueError("CHUNK_OVERLAP must be smaller than CHUNK_SIZE")
        return value

    @field_validator("SECRET_KEY")
    @classmethod
    def validate_secret_key(cls, value: SecretStr, info):
        environment = info.data.get("ENVIRONMENT","development")
        if environment == "production" and len(value.get_secret_value()) < 32:
            raise ValueError("SECRET_KEY must contain at least 32 characters in production")
        return value    
    
    model_config = SettingsConfigDict(
        env_file=ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=True
    )
    

settings = Settings()
