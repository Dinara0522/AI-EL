# AI-EL — AI-Powered Women's Safety & Information Platform

Bilingual (Kazakh/Russian) academic prototype for access to safety information and trusted support resources in Kazakhstan.

> **Status:** implementation in progress. Features marked as implemented must be verified against the running application; this repository does not claim production readiness or emergency-service integration.

## Current implementation

- FastAPI backend foundation with health, ingestion, source listing, chat, and agent-search endpoints.
- Local lexical retrieval baseline with language filtering and source metadata.
- Citation-bearing extractive responses and explicit abstention when no matching evidence is retrieved.
- Automated backend tests and GitHub Actions workflow.

The current retrieval method is a transparent baseline, **not yet semantic embedding-based RAG**. LLM synthesis, production document ingestion, mobile client, and real emergency integrations are not yet complete.

## Backend quick start

```bash
cd backend
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/health

Run tests:

```bash
cd backend
pytest -q
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health and indexed-document count |
| POST | `/api/v1/ingest` | Add curated source documents |
| GET | `/api/v1/sources` | List indexed source metadata |
| POST | `/api/v1/chat` | Retrieve evidence and return cited excerpts or abstain |
| POST | `/api/v1/agent/search` | Invoke the auditable knowledge-search tool |

See the interactive OpenAPI page at `/docs` for request schemas. Ingestion is currently an unauthenticated prototype endpoint and must not be exposed to the public internet.

## Safety, privacy, and limitations

- This academic prototype is not an emergency dispatch service and does not contact emergency services.
- AI-generated information is not a substitute for professional legal advice.
- Do not submit real survivor data, precise location, identity documents, or other sensitive personal information.
- Do not commit API keys, tokens, passwords, or `.env` files.
- Use only curated public documents and synthetic test fixtures.
- Verify the current validity and effective date of legal materials before presenting them as current.

## Project documentation

- [Final project roadmap](FINAL_PROJECT_ROADMAP.md)
- [Project proposal](docs/PROPOSAL.md)
- [Development plan](PLAN.md)
- [Architecture decisions](DECISIONS.md)
- [Backend notes](backend/README.md)
- [Evaluation plan](evaluation/README.md)
- [Tests plan](tests/README.md)

## Team

- **Dinara Bergen:** AI/backend, retrieval, agent tool, evaluation.
- **Symbat:** mobile UI, localization, SOS/trusted-contact flow, integration.
- **Both:** testing, safety review, documentation, and final presentation.
