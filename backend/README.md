# Backend

This directory contains the AI-EL API and RAG implementation.

## Service contract

- `GET /health` — service status and indexed document count.
- `POST /api/v1/agent/search` — retrieve ranked excerpts in the selected language.
- `POST /api/v1/chat` — answer a question in Kazakh or Russian with source citations.
- `GET /api/v1/sources` — list indexed public sources and their metadata.
- `POST /api/v1/ingest` — development/admin-only ingestion entry point; do not expose publicly without authentication.

The implementation must preserve official source metadata and return an explicit insufficient-evidence answer when retrieval does not support a response.

## Local setup

See the root README for the current end-to-end setup. Never commit `.env` or API credentials.

Run one worker. On first use the backend opens `backend/knowledge.sqlite3` and rebuilds the in-memory index. To change the location, set `AI_EL_DB_PATH` to a file in an existing writable directory before startup. Each document ID identifies one record across languages. Use distinct IDs for translations. Reusing an ID replaces the document.

Set `AI_EL_INGEST_KEY` through the server environment using a long random secret. Without a configured key ingestion returns 503. Missing or incorrect `X-Ingest-Key` headers return 401 when enabled. Keep the key out of mobile clients, URLs and logs. Use TLS outside localhost. Review public sources manually before upload. Read endpoints remain public.
