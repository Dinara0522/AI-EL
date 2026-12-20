# AGENTS.md — AI-EL

## Project context

AI-EL is a bilingual (Kazakh/Russian) academic mobile prototype for selected women's safety and support information in Kazakhstan. The current stack and verified scope are described in the root `README.md`, `PLAN.md`, and `DECISIONS.md`.

## Source of truth

- Treat the implementation on the active task branch as the source of truth.
- Read relevant implementation and tests before editing documentation.
- Distinguish implemented behavior, team-reported manual verification, automated test results, and planned work.
- Never claim a feature works unless the repository contains implementation and the team has test evidence.
- Keep Stage 4 and Stage 5 datasets and metrics separate.
- Never present automatic checks as human factual-accuracy scores.

## Current technology summary

- Mobile: Flutter / Dart.
- Backend: Python / FastAPI.
- Knowledge persistence: SQLite.
- Retrieval: lexical baseline plus optional local multilingual E5 semantic retrieval.
- Agent model: local Qwen3 0.6B through a local OpenAI-compatible server.
- Agent search: constrained search of approved curated records.
- Source base: selected public GOV.KZ and Adilet summaries.

Do not describe PostgreSQL, pgvector, OCR, hosted LLM APIs, or production emergency dispatch as implemented unless a later verified change adds them.

## Safety and privacy rules

- Do not commit API keys, tokens, passwords, .env files, local model binaries, private data, or real survivor data.
- Use synthetic test cases and public information only.
- Do not claim that the app sends emergency calls or messages.
- Distinguish local SOS information/confirmation UI from any delivered communication.
- Keep limitations of phrase-based urgent detection explicit.
- Recheck legal source validity before giving current legal claims.

## Development workflow

1. Inspect relevant files and repository history.
2. Identify exactly which files will be changed.
3. Make focused changes only.
4. Run relevant tests when code is changed.
5. Report test results with commands and environment; do not infer results from documentation alone.
6. Update related documentation when implementation or evaluation changes.
7. Preserve other team members' work and commit history.

## Documentation requirements

Keep these files consistent with actual implementation:
- `README.md`: overview, setup, tests, limitations.
- `PLAN.md`: actual scope and responsibilities.
- `DECISIONS.md`: architecture decisions and trade-offs.
- `evaluation/`: datasets, protocols, raw results, rubric.
- `agent-logs/`: selected sanitized agent work logs.
- `REFLECTION.md`: final reflection on agent-assisted development, including mistakes, verification, and student review.

The students remain responsible for understanding and reviewing all project changes.
