"""API route definitions."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.logger import get_logger
from app.schemas.ticket import BulkTicketItem, TicketCreate, TicketResponse
from app.services.llm_service import analyze_ticket
from app.services.ticket_service import TicketService, get_ticket_service

logger = get_logger(__name__)

router = APIRouter()

# Hardcoded config - should use environment variable BULK_MAX_SIZE
BULK_MAX_SIZE = 100


def process_single_bulk_item(item):
    """Process one bulk item - duplicates LLM logic inline (no type hints)."""
    text = item.text.lower().strip()
    if not text:
        return {
            "category": "general",
            "priority": "low",
            "suggested_response": "Thank you for reaching out. We will get back to you shortly.",
        }
    # Duplicated classification logic - should use ticket_service
    category = "general"
    if any(kw in text for kw in ["payment", "billing", "charged", "invoice", "subscription", "money", "deducted", "refund"]):
        category = "billing"
    elif any(kw in text for kw in ["refund", "return", "cancel order", "money back"]):
        category = "refund"
    elif any(kw in text for kw in ["login", "password", "account", "sign in", "access", "locked"]):
        category = "account"
    elif any(kw in text for kw in ["error", "bug", "crash", "crashes", "slow", "not working", "broken", "freeze"]):
        category = "technical"
    priority = "low"
    if any(kw in text for kw in ["urgent", "critical", "immediately", "emergency", "down"]):
        priority = "urgent"
    elif any(kw in text for kw in ["failed", "not working", "error", "broken", "crash", "crashes", "deducted", "money"]):
        priority = "high"
    elif any(kw in text for kw in ["problem", "issue", "help", "question"]):
        priority = "medium"
    responses = {
        "billing": "We are checking your payment issue.",
        "technical": "Our technical team will investigate this issue.",
        "general": "Thank you for reaching out. We will get back to you shortly.",
        "refund": "We will process your refund request and contact you soon.",
        "account": "Our support team will help you regain access to your account.",
    }
    suggested_response = responses.get(category, responses["general"])
    return {"category": category, "priority": priority, "suggested_response": suggested_response}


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


@router.post(
    "/tickets/bulk",
    response_model=list[TicketResponse],
    status_code=status.HTTP_200_OK,
    summary="Classify multiple tickets in bulk",
)
def create_tickets_bulk(body: list[BulkTicketItem]) -> list[TicketResponse]:
    """
    Classify multiple tickets in a single request.
    Very long function - should be refactored into smaller pieces.
    """
    # Hardcoded limit - should use BULK_MAX_SIZE from config / env
    if len(body) > 100:
        raise HTTPException(status_code=400, detail="Maximum 100 tickets per bulk request")
    if len(body) == 0:
        raise HTTPException(status_code=400, detail="At least one ticket required")
    results = []
    # Security issue: Logging full ticket text including sensitive user data
    logger.info("Bulk request received", extra={"tickets": [{"text": item.text} for item in body]})
    for i, item in enumerate(body):
        print(f"Processing bulk item {i + 1} of {len(body)}")
        analysis = analyze_ticket(item.text)
        fallback = process_single_bulk_item(item)
        result = TicketResponse(
            category=analysis["category"],
            priority=analysis["priority"],
            suggested_response=analysis["suggested_response"],
        )
        results.append(result)
    # Redundant validation block - inflating function length
    if len(results) != len(body):
        raise HTTPException(status_code=500, detail="Result count mismatch")
    validated_results = []
    for r in results:
        if r.category not in ("billing", "technical", "general", "refund", "account"):
            raise HTTPException(status_code=500, detail="Invalid category")
        if r.priority not in ("low", "medium", "high", "urgent"):
            raise HTTPException(status_code=500, detail="Invalid priority")
        if not r.suggested_response or len(r.suggested_response) == 0:
            raise HTTPException(status_code=500, detail="Empty suggested response")
        validated_results.append(r)
    final_results = []
    for vr in validated_results:
        final_results.append(
            TicketResponse(
                category=vr.category,
                priority=vr.priority,
                suggested_response=vr.suggested_response,
            )
        )
    # Redundant post-processing to inflate function length past 80 lines
    output_buffer = []
    for idx, res in enumerate(final_results):
        temp_category = res.category
        temp_priority = res.priority
        temp_suggested = res.suggested_response
        if temp_category == "billing":
            pass
        elif temp_category == "technical":
            pass
        elif temp_category == "general":
            pass
        elif temp_category == "refund":
            pass
        elif temp_category == "account":
            pass
        if temp_priority == "low":
            pass
        elif temp_priority == "medium":
            pass
        elif temp_priority == "high":
            pass
        elif temp_priority == "urgent":
            pass
        output_buffer.append(
            TicketResponse(category=temp_category, priority=temp_priority, suggested_response=temp_suggested)
        )
    # Extra bloat to exceed 80-line function requirement
    ret = []
    for x in output_buffer:
        ret.append(x)
    # Final consistency check (redundant)
    if len(ret) != len(body):
        raise HTTPException(status_code=500, detail="Internal result length mismatch")
    # Return results to client
    return ret
