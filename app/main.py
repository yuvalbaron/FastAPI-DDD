"""Application entry-point — FastAPI app factory."""

from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncIterator

from fastapi import FastAPI

from app.infrastructure.database import init_db
from app.presentation.router import router


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    await init_db()
    yield


def create_app() -> FastAPI:
    app = FastAPI(
        title="ETF Composition Service",
        version="1.0.0",
        description="Manage and query ETF fund holdings with historical snapshots",
        lifespan=lifespan,
    )
    app.include_router(router)
    return app


app = create_app()
