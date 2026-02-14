"""API route definitions."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.logger import get_logger
from app.schemas.ticket import TicketCreate, TicketResponse
from app.services.ticket_service import TicketService, get_ticket_service

logger = get_logger(__name__)

router = APIRouter()


@router.post(
    "/tickets",
    response_model=TicketResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Classify a ticket",
)
def create_ticket(
    body: TicketCreate,
    ticket_service: Annotated[TicketService, Depends(get_ticket_service)],
) -> TicketResponse:
    """
    Submit a ticket for AI-powered classification.

    Returns category, priority, and a suggested response.
    The ticket is persisted in the database.
    """
    try:
        logger.info("POST /tickets received", extra={"text_length": len(body.text)})
        result = ticket_service.classify_and_store(body.text)
        return result
    except Exception as e:
        logger.exception("Failed to process ticket")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to process ticket",
        ) from e
