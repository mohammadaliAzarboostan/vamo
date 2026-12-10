
import secrets
from rag_backend.src.core.config import settings


def validate_api_key() -> bool:
    """
    بررسی وجود کلید API مدل زبانی
    """
    return bool(settings.LLM_API_KEY.strip())


def verify_secret(provided_secret: str, expected_secret: str) -> bool:
    """
    مقایسه امن دو مقدار محرمانه
    """
    if not provided_secret or not expected_secret:
        return False

    return secrets.compare_digest(
        provided_secret,
        expected_secret
    )


def validate_environment() -> None:
    """
    بررسی تنظیمات ضروری محیط اجرا
    """
    if not validate_api_key():
        raise ValueError(
            "LLM_API_KEY is missing. Please configure your .env file."
        )
