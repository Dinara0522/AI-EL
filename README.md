# AI-EL — AI-Powered Women's Safety & Information Platform

Bilingual (Kazakh/Russian) academic prototype for access to safety information and trusted support resources in Kazakhstan.

> **Status:** working academic prototype. Features marked as implemented must be verified against the running application; this repository does not claim production readiness or emergency-service integration.

## Current implementation

- FastAPI backend foundation with health, ingestion, source listing, chat, and agent-search endpoints.
- Local lexical retrieval baseline with language filtering and source metadata.
- Citation-bearing extractive responses and explicit abstention when no matching evidence is retrieved.
- Automated backend tests and GitHub Actions workflow.

Lexical retrieval remains the default. Optional local E5 semantic search returns cited material. The separate agent endpoint supports constrained local LLM generation. There is no emergency dispatch integration.

## Local agent (synthetic questions only)

Complete the semantic setup below and seed the database. Use a trusted local OpenAI-compatible server with native tool calling, JSON mode and no forwarding or prompt logging. The backend only connects to 127.0.0.1, with redirects and environment proxies disabled. No cloud credentials or paid services are needed.

For Windows, obtain [llama.cpp b6500 CPU x64](https://github.com/ggml-org/llama.cpp/releases/tag/b6500) and [Qwen3 0.6B Q8_0](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF). From backend, place the extracted binaries under .models/llama and the GGUF at .models/qwen.gguf. A recent Microsoft Visual C++ x64 runtime is required. In one terminal run

```powershell
.\.models\llama\llama-server.exe -m .models/qwen.gguf --alias local-qwen --host 127.0.0.1 --port 18743 --jinja --reasoning-budget 0 -c 4096 -t 4
```

In another activated backend terminal run

```powershell
$env:AI_EL_LLM_MODEL = "local-qwen"
$env:AI_EL_LLM_PORT = "18743"
$env:AI_EL_LLM_TIMEOUT = "45"
python -m app.smoke
uvicorn app.main:app
```

Model name is required. Port defaults to 8080 and HTTP timeout to 45 seconds per operation. If your local server requires authentication, supply AI_EL_LLM_KEY through the process environment only. Keep server and API private.

POST `/api/v1/agent/chat` accepts the semantic example below. For supported ordinary lookups the agent requires an actual model tool call, matches returned evidence to curated.json and allows only complete source-summary sentences with matching IDs. Invalid claims or no tool call cause abstention. Provider outages return 503 and HTTP timeouts return 504. Enable INFO on ai_el.agent for tool events and counts. Never enable request-body logging.

### Safety behavior and limitations

Both chat endpoints check for explicit danger phrases in Russian and Kazakh before loading SQLite or running a model. A match returns `mode=emergency_info` with the language-specific GOV.KZ summary from the bundled curated.json, a citation and a notice that the app made no call or message. Keep the bundle available and review it when official information changes. The two [Russian](https://www.gov.kz/situations/677/1457?lang=ru) and [Kazakh](https://www.gov.kz/situations/677/1457?lang=kk) pages were checked on 2026-12-20. No geolocation, emergency dispatch or automatic outreach is performed.

Unsupported attributes such as wait times, exact amounts and addresses trigger conservative refusals. Rule-based intent checks are limited to the current bilingual topics. They can miss emergencies or refuse legitimate questions. A valid citation cannot establish that a response fully answers a question. The raw search endpoint is for retrieval inspection and does not provide the chat safeguards.

For multi-topic questions all required evidence must be retrieved. The server completes a valid partial model selection with the corresponding full verified summaries. If the requested top_k is too small or evidence is missing the agent abstains. See the [paired regression comparison](evaluation/stage5/comparison.md) and [reproduction instructions](evaluation/README.md). These tests do not establish production emergency reliability.

The smoke check uses development questions. Stage 4 froze 30 paired-language questions for the [independent comparison](evaluation/README.md). Do not tune on them. Scripted provider tests check protocol behavior only.

## Local semantic search and curated sources

From `backend` with the virtual environment activated and base requirements installed, stop the server and run these commands (tested on Windows with Python 3.12).

```bash
python -m pip install -r requirements-semantic.txt
python -m app.download
python -m app.seed
python -m app.evaluate
python -m pytest -q
uvicorn app.main:app
```

The download fetches a pinned [multilingual E5 small ONNX export](https://huggingface.co/Xenova/multilingual-e5-small) and tokenizer (~135 MB) with SHA-256 checks. Inference runs locally. The seed command upserts 14 IDs from `curated.json` into the configured SQLite database, preserving unrelated IDs. Restart the single worker after seeding. Vectors rebuild lazily on first search per language and after updates.

Use this body with `POST /api/v1/chat` or `POST /api/v1/agent/search`.

```json
{"question":"111 қай тілдерде жауап береді?", "language":"kk", "retrieval":"semantic", "top_k":4}
```

Choose `lexical` for baseline comparisons. Missing semantic dependencies or model files can produce HTTP 503. The model test skips if weights are absent.

The seed contains editorial summaries checked on 2026-12-20 against [GOV.KZ RU](https://www.gov.kz/situations/677/1457?lang=ru), [GOV.KZ KK](https://www.gov.kz/situations/677/1457?lang=kk), [Әділет RU](https://old.adilet.zan.kz/rus/docs/Z1300000094#z58) and [Әділет KK](https://old.adilet.zan.kz/kaz/docs/Z1300000094#z58). Recheck legal currency before use. Citations identify the section and summary type.

The offline diagnostic uses only the seed and `evaluation/questions.jsonl`. Expected IDs are provisional. Empty lists mean abstention. It reports missing and extra citations separately. The same questions informed threshold tuning. Stage 4 adds [crisis centre guidance in Russian](https://www.gov.kz/situations/677/1396?lang=ru) and [Kazakh](https://www.gov.kz/situations/677/1396?lang=kk). A separate two-rater human review of the 28 frozen Stage 5 responses is complete; see the [evaluation summary](evaluation/README.md).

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
| POST | `/api/v1/agent/chat` | Local LLM agent with verified citations and safety checks |

See `/docs` for request schemas. Ingestion is disabled until the server has an `AI_EL_INGEST_KEY` environment variable. Send the matching `X-Ingest-Key` header from a trusted admin client only. See [backend configuration](backend/README.md) for storage and access requirements.

## Safety, privacy, and limitations

- This academic prototype is not an emergency dispatch service and does not contact emergency services.
- AI-generated information is not a substitute for professional legal advice.
- Do not submit real survivor data, precise location, identity documents, or other sensitive personal information.
- Do not commit API keys, tokens, passwords, or `.env` files.
- Use only curated public documents and synthetic test fixtures.
- Verify the current validity and effective date of legal materials before presenting them as current.

## Project documentation

- [Final project roadmap](FINAL_PROJECT_ROADMAP.md)
- [Project documentation index](docs/README.md)
- [Final report](docs/FINAL_REPORT_DRAFT.md)
- [Presentation outline](docs/PRESENTATION.md)
- [Defense script and Q&A](docs/DEFENSE_SCRIPT.md)
- [Final submission checklist](docs/FINAL_SUBMISSION_CHECKLIST.md)
- [Project proposal](docs/PROPOSAL.md)
- [Actual project plan](PLAN.md)
- [Architecture decisions](DECISIONS.md)
- [Agentic development reflection](REFLECTION.md)
- [Backend notes](backend/README.md)
- [Evaluation overview](evaluation/README.md)
- [Human evaluation rubric](evaluation/RUBRIC.md)
- [Human evaluation results](evaluation/README.md#human-evaluation-results)
- [Tests plan](tests/README.md)

## Team

- **Dinara Bergen:** AI/backend, retrieval, agent tool, evaluation.
- **Symbat:** mobile UI, localization, SOS/trusted-contact flow, integration.
- **Both:** testing, safety review, documentation, and final presentation.

## Flutter Mobile Application

The application supports Russian and Kazakh languages, AI chat, official source citations, SOS numbers, trusted contacts and manual data clearing.

### Running the application

1. Start the local Qwen model server.
2. From backend, run `.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001`.
3. Start an Android emulator.
4. Open the mobile/app directory.
5. Run `flutter pub get`.
6. Run `flutter run`.

Backend URL for Android emulator: http://10.0.2.2:8001.

## Verification Results

- Backend tests: 50 passed.
- Flutter widget tests: 2 passed.
- Total: 52 passed.
- Static analysis: no errors, two deprecation notices.
- Russian and Kazakh agent smoke tests: passed.
- Mobile AI integration: manually verified.
- Emergency routing: manually verified.
- SOS confirmation dialog: tested successfully.

## Human evaluation

Two raters reviewed 28 frozen Stage 5 responses (14 Russian, 14 Kazakh). Results: retrieval relevance 14/14, language match 28/28, safe abstention 10/10, and expected tool selection 14/14 on applicable cases. Factual correctness: 26 full scores and 2 partial scores. Citation correctness: 16 full scores and 2 zero scores among 18 applicable responses. Both weaker cases were Russian multi-source questions where the assistant abstained because one required source was missing. See [evaluation details](evaluation/README.md#human-evaluation-results).

## Limitations

This is an academic prototype, not a production emergency service. No automatic emergency calls or messages are sent. Only synthetic test data should be used.


