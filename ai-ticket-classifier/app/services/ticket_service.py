"""Ticket service - orchestrates classification and persistence."""

from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.logger import get_logger
from app.db.database import get_db
from app.db.models import Ticket
from app.schemas.ticket import TicketResponse
from app.services.llm_service import analyze_ticket

logger = get_logger(__name__)


class TicketService:
    """Service for classifying and storing tickets."""

    def __init__(self, db: Session) -> None:
        """Initialize with database session."""
        self._db = db

    def classify_and_store(self, text: str) -> TicketResponse:
        """
        Analyze ticket text, persist to database, and return classification result.

        Args:
            text: Raw ticket content.

        Returns:
            TicketResponse with category, priority, and suggested_response.
        """
        analysis = analyze_ticket(text)
        ticket = Ticket(
            text=text,
            category=analysis["category"],
            priority=analysis["priority"],
            suggested_response=analysis["suggested_response"],
        )
        self._db.add(ticket)
        self._db.flush()
        logger.info("Ticket stored", extra={"ticket_id": ticket.id})
        return TicketResponse(
            category=analysis["category"],
            priority=analysis["priority"],
            suggested_response=analysis["suggested_response"],
        )


def get_ticket_service(
    db: Annotated[Session, Depends(get_db)],
) -> TicketService:
    """Dependency that provides TicketService with injected database session."""
    return TicketService(db)
