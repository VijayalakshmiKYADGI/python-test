# AI Ticket Classifier

Production-style Python AI service for classifying support tickets. Uses keyword-based rules (mock LLM) to categorize tickets, assign priority, and suggest responses.

## Requirements

- Python 3.11+

## Setup

1. **Clone and enter the project directory**

   ```bash
   cd ai-ticket-classifier
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/macOS
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment (optional)**

   Copy `.env.example` to `.env` and adjust:

   ```bash
   copy .env.example .env   # Windows
   cp .env.example .env    # Linux/macOS
   ```

## Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

- **Docs**: http://127.0.0.1:8000/docs
- **Health check**: http://127.0.0.1:8000/docs (via OpenAPI)

## Run Tests

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

## API

### POST /tickets

Submit a ticket for classification.

**Request**

```json
{
  "text": "My payment failed but money was deducted"
}
```

**Response** (201 Created)

```json
{
  "category": "billing",
  "priority": "high",
  "suggested_response": "We are checking your payment issue."
}
```

## Project Structure

```
ai-ticket-classifier/
├── app/
│   ├── api/routes.py      # API endpoints
│   ├── core/config.py     # Configuration
│   ├── core/logger.py     # Logging
│   ├── db/database.py     # Database setup
│   ├── db/models.py       # SQLAlchemy models
│   ├── schemas/ticket.py  # Pydantic schemas
│   ├── services/
│   │   ├── llm_service.py     # Ticket analysis (keyword rules)
│   │   └── ticket_service.py  # Classification + persistence
│   └── main.py
├── tests/test_api.py
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```
