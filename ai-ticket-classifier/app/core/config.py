"""Application configuration via environment variables."""

from functools import lru_cache
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    app_name: str = "ai-ticket-classifier"
    log_level: str = "INFO"
    database_url: str = "sqlite:///./tickets.db"


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance (dependency injection)."""
    return Settings()
