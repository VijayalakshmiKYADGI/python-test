"""Database connection and session management."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import get_settings
from app.core.logger import get_logger
from app.db.models import Base

logger = get_logger(__name__)

settings = get_settings()
_db_url = settings.database_url
_connect_args = {"check_same_thread": False}
_poolclass = StaticPool if ":memory:" in _db_url else None

engine = create_engine(
    _db_url,
    echo=False,
    connect_args=_connect_args,
    poolclass=_poolclass,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_db() -> None:
    """Create database tables if they do not exist."""
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized")


def get_db() -> Generator[Session, None, None]:
    """Dependency that yields a database session."""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
