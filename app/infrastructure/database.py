"""Async SQLAlchemy engine & session factory."""

from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from .orm_models import Base

# Default: async SQLite for local development.
# For SQL Server, set the DATABASE_URL env var, e.g.:
#   mssql+aioodbc://user:pass@host/db?driver=ODBC+Driver+18+for+SQL+Server
DATABASE_URL = "sqlite+aiosqlite:///./etf_composition.db"

engine = create_async_engine(DATABASE_URL, echo=False)

async_session_factory = async_sessionmaker(engine, expire_on_commit=False)


async def init_db() -> None:
    """Create all tables (idempotent)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def get_session() -> AsyncSession:  # type: ignore[misc]
    """Yield a session per request — used as a FastAPI dependency."""
    async with async_session_factory() as session:
        yield session  # type: ignore[misc]
