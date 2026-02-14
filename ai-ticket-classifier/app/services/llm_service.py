"""LLM service - simulates ticket analysis using keyword-based rules."""

from typing import Literal

from app.core.logger import get_logger

logger = get_logger(__name__)

# Keyword rules for category classification (order matters for priority)
_CATEGORY_RULES: list[tuple[list[str], str]] = [
    (["payment", "billing", "charged", "invoice", "subscription", "money", "deducted", "refund"], "billing"),
    (["refund", "return", "cancel order", "money back"], "refund"),
    (["login", "password", "account", "sign in", "access", "locked"], "account"),
    (["error", "bug", "crash", "crashes", "slow", "not working", "broken", "freeze"], "technical"),
]

# Keyword rules for priority classification
_PRIORITY_RULES: list[tuple[list[str], Literal["urgent", "high", "medium", "low"]]] = [
    (["urgent", "critical", "immediately", "emergency", "down"], "urgent"),
    (["failed", "not working", "error", "broken", "crash", "crashes", "deducted", "money"], "high"),
    (["problem", "issue", "help", "question"], "medium"),
]

# Default category/priority when no rules match
_DEFAULT_CATEGORY: str = "general"
_DEFAULT_PRIORITY: Literal["low"] = "low"

# Suggested response templates by category
_SUGGESTED_RESPONSES: dict[str, str] = {
    "billing": "We are checking your payment issue.",
    "technical": "Our technical team will investigate this issue.",
    "general": "Thank you for reaching out. We will get back to you shortly.",
    "refund": "We will process your refund request and contact you soon.",
    "account": "Our support team will help you regain access to your account.",
}


def analyze_ticket(text: str) -> dict[str, str]:
    """
    Analyze ticket text and return category, priority, and suggested response.

    Uses simple keyword-based rules to simulate LLM behavior.
    Replace with actual OpenAI/LLM integration for production use.

    Args:
        text: Raw ticket content.

    Returns:
        Dictionary with keys: category, priority, suggested_response.
    """
    text_lower = text.lower().strip()
    if not text_lower:
        logger.warning("Empty ticket text provided")
        return {
            "category": _DEFAULT_CATEGORY,
            "priority": _DEFAULT_PRIORITY,
            "suggested_response": _SUGGESTED_RESPONSES[_DEFAULT_CATEGORY],
        }

    category = _classify_category(text_lower)
    priority = _classify_priority(text_lower)
    suggested_response = _SUGGESTED_RESPONSES.get(
        category, _SUGGESTED_RESPONSES[_DEFAULT_CATEGORY]
    )

    result = {
        "category": category,
        "priority": priority,
        "suggested_response": suggested_response,
    }
    logger.info("Ticket analyzed", extra={"category": category, "priority": priority})
    return result


def _classify_category(text: str) -> str:
    """Classify ticket category based on keyword rules."""
    for keywords, category in _CATEGORY_RULES:
        if any(kw in text for kw in keywords):
            return category
    return _DEFAULT_CATEGORY


def _classify_priority(text: str) -> Literal["urgent", "high", "medium", "low"]:
    """Classify ticket priority based on keyword rules."""
    for keywords, priority in _PRIORITY_RULES:
        if any(kw in text for kw in keywords):
            return priority
    return _DEFAULT_PRIORITY
