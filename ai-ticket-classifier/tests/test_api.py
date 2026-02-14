"""Unit tests for the AI ticket classifier API."""

import pytest
from httpx import AsyncClient

from app.services.llm_service import analyze_ticket


class TestTicketClassification:
    """Tests for ticket classification logic (LLM service)."""

    def test_billing_ticket_classification(self) -> None:
        """Verify billing category and high priority for payment-related tickets."""
        text = "My payment failed but money was deducted"
        result = analyze_ticket(text)
        assert result["category"] == "billing"
        assert result["priority"] == "high"
        assert "We are checking your payment issue" in result["suggested_response"]

    def test_technical_ticket_classification(self) -> None:
        """Verify technical category and appropriate priority for error-related tickets."""
        text = "The app crashes when I click the submit button"
        result = analyze_ticket(text)
        assert result["category"] == "technical"
        assert result["priority"] in ("high", "medium", "urgent")

    def test_general_ticket_classification(self) -> None:
        """Verify default general category for unrelated text."""
        text = "I wanted to say hello and thanks"
        result = analyze_ticket(text)
        assert result["category"] == "general"
        assert result["priority"] == "low"


class TestAPIEndpoint:
    """Tests for the POST /tickets API endpoint."""

    @pytest.mark.asyncio
    async def test_post_tickets_returns_classification(self, client: AsyncClient) -> None:
        """POST /tickets returns category, priority, and suggested_response."""
        response = await client.post(
            "/tickets",
            json={"text": "My payment failed but money was deducted"},
        )
        assert response.status_code == 201
        data = response.json()
        assert "category" in data
        assert "priority" in data
        assert "suggested_response" in data
        assert data["category"] == "billing"
        assert data["priority"] == "high"
        assert isinstance(data["suggested_response"], str)
        assert len(data["suggested_response"]) > 0

    @pytest.mark.asyncio
    async def test_post_tickets_rejects_empty_text(self, client: AsyncClient) -> None:
        """POST /tickets returns 422 when text is empty."""
        response = await client.post("/tickets", json={"text": ""})
        assert response.status_code == 422
