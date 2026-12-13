# Backend

This directory contains the AI-EL API and RAG implementation.

## Planned service contract

- `GET /health` — service health and configuration status (never expose secrets).
- `POST /api/v1/chat` — answer a question in Kazakh or Russian with source citations.
- `GET /api/v1/sources` — list indexed public sources and their metadata.
- `POST /api/v1/ingest` — development/admin-only ingestion entry point; do not expose publicly without authentication.

The implementation must preserve official source metadata and return an explicit insufficient-evidence answer when retrieval does not support a response.

## Local setup

See the root README for the current end-to-end setup. Never commit `.env` or API credentials.
