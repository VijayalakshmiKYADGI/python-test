"""FastAPI application entry point."""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from app.api.routes import router as tickets_router
from app.core.config import get_settings
from app.core.logger import get_logger
from app.db.database import init_db

settings = get_settings()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Initialize resources on startup and cleanup on shutdown."""
    logger.info("Starting application", extra={"app_name": settings.app_name})
    init_db()
    yield
    logger.info("Shutting down application")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title=settings.app_name,
        description="AI-powered ticket classification service",
        version="1.0.0",
        lifespan=lifespan,
    )
    app.include_router(tickets_router, tags=["tickets"])
    return app


app = create_app()
