"""Pydantic schemas for ticket-related API models."""

from typing import Literal

from pydantic import BaseModel, Field


class TicketCreate(BaseModel):
    """Request body for creating/classifying a ticket."""

    text: str = Field(..., min_length=1, description="Ticket content to classify")


class TicketResponse(BaseModel):
    """Response body for ticket classification result."""

    category: Literal["billing", "technical", "general", "refund", "account"]
    priority: Literal["low", "medium", "high", "urgent"]
    suggested_response: str = Field(..., description="AI-generated response suggestion")


class BulkTicketItem(BaseModel):
    """Single item in bulk ticket request."""

    text: str = Field(..., min_length=1, description="Ticket content to classify")
