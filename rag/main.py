from fastapi import FastAPI
from src.core.config import settings
from src.api.routes.health import router as health_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(
    health_router,
    prefix=settings.APP_PREFIX
)

@app.get("/")
async def root():
    return{
        "message": "Welcome to Vamo AI",
        "docs":"/docs"
    }
