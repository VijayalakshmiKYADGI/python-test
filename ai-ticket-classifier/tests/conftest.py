"""Pytest fixtures and configuration."""

import os

import pytest
from httpx import ASGITransport, AsyncClient

# Use in-memory SQLite for tests - must be set before any app import
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app.db.database import init_db
from app.main import app


@pytest.fixture(autouse=True)
def _ensure_db() -> None:
    """Ensure database tables exist before API tests run."""
    init_db()


@pytest.fixture
async def client() -> AsyncClient:
    """Async HTTP client for testing the API."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
