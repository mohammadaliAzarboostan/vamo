from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes.accounts import router as accounts_router
from backend.api.routes.assistant import router as assistant_router
from backend.api.routes.health import router as health_router
from backend.core.config import settings

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, debug=settings.DEBUG)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)
app.include_router(health_router, prefix=settings.APP_PREFIX)
app.include_router(accounts_router, prefix=settings.APP_PREFIX)
app.include_router(assistant_router, prefix=settings.APP_PREFIX)


@app.get("/")
async def root():
    return {"message": "Welcome to Vamo", "docs": "/docs"}
