from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.routes.accounts import router as accounts_router
from backend.api.routes.assistant import router as assistant_router
from backend.api.routes.health import router as health_router

from backend.core.config import settings
from backend.core.database import close_database

# lifespan
@asynccontextmanager
async def lifespan(app : FastAPI):
    # Application Startup
    yield
    # Application shutdown & databse too
    await close_database()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan)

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
