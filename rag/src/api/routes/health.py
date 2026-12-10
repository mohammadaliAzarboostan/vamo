from fastapi import APIRouter
from src.schema.health import HealthResponse
from src.core.config import settings

router = APIRouter(
    prefix="/Health",
    tags=["Health"]
)

@router.get("/",response_model=HealthResponse)
async def health_check():
    HealthResponse(
        status="healthy",
        app_name=settings.APP_NAME,
        version=settings.APP_VERSION
    )