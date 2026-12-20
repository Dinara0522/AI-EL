# AI-EL Project Plan and Actual Scope

**Course:** CSS4007 Artificial Intelligence  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Updated to reflect the implementation documented on 21 December 2026.

## 1. Project overview

AI-EL is a bilingual academic mobile prototype for selected women's safety and support information in Kazakhstan. It supports Kazakh and Russian and combines a Flutter client with a Python FastAPI backend.

The system is informational. It does not provide emergency dispatch, automatic calls, or automatic messages.

## 2. Implemented project scope

The current repository documents:
- Flutter mobile application.
- FastAPI backend and REST endpoints.
- Curated bilingual public information summaries.
- Lexical retrieval baseline.
- Optional multilingual E5 semantic retrieval.
- Local Qwen3 0.6B agent workflow.
- Constrained official-knowledge search tool.
- Evidence and citation validation with abstention.
- Urgent-information path based on bilingual danger phrase rules.
- SOS and trusted-contact interface flows.
- Automated backend and Flutter tests.

See the root README, backend notes, evaluation artifacts, and mobile application source for implementation details.

## 3. Actual technology choices

| Area | Current implementation |
|---|---|
| Mobile | Flutter / Dart |
| Backend | Python / FastAPI |
| Knowledge persistence | SQLite |
| Default retrieval | Lexical |
| Semantic retrieval | Multilingual E5, local ONNX inference |
| Agent model | Local Qwen3 0.6B through llama.cpp/OpenAI-compatible server |
| API and validation | FastAPI and Pydantic |
| Version control | GitHub |

The original proposal listed PostgreSQL, pgvector, hosted LLM APIs, OCR, and evidence-timeline ideas as possible or planned technologies. They are not part of the current verified scope and must not be described as implemented.

## 4. Team responsibilities

**Dinara Bergen**
- AI/backend architecture and initial backend implementation.
- Retrieval, chunking, and knowledge-base handling.
- Agent tool workflow and evidence validation.
- AI evaluation design, datasets, rubric, and automatic comparisons.
- Technical decision log and evaluation documentation.

**Symbat Toregaliyeva**
- Flutter mobile application and UI.
- Localization and navigation.
- SOS and trusted-contact interface flows.
- Backend/mobile integration.
- Mobile verification and setup documentation.

**Both**
- Scope decisions, integration checks, safety review, final documentation, and presentation.

Review this summary together before final submission. Adjust it to match the work actually performed by each person.

## 5. Evaluation

Stage 4 and Stage 5 use separate synthetic datasets and must be reported separately. Stage 5 includes 28 prompts, with 18 supported-evidence cases and 10 expected-refusal cases. Full metrics are in [evaluation/stage5/comparison.md](evaluation/stage5/comparison.md).

Human scoring using two independent raters is pending. Do not claim human accuracy or consensus until the worksheet is complete.

## 6. Remaining work

- Complete two-rater human evaluation.
- Update the report with human results after scoring.
- Record final demo evidence and final tested commit.
- Review official source freshness and legal wording.
- Confirm the final submission branch and repository URL.
