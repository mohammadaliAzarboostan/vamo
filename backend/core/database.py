from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession
)

from backend.core.config import settings

# Database Engine
database_url = settings.DATABASE_URL

connect_args = {
    {"timeout": 30}
    if database_url.startswith("sqlite") else {}
}


engine = create_async_engine(
    database_url,
    echo=settings.DEBUG,
    pool_pre_ping=True,
    connect_args=connect_args
)

# Session Factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False
)

# Database Dependency
async def get_db():
    async with AsyncSessionLocal() as session:
        try:    
            yield session
        except Exception:
            await session.rollback()
            raise

# Database Health Check
async def check_database_connection() -> bool:
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))
    return True

# Database Shutdown
async def close_database():
    await engine.dispose()