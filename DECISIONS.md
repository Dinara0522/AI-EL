# DECISIONS.md - AI-EL

This document records important project decisions, their rationale, and changes made during development.

## Decision 1: Project Scope

**Decision:** Develop AI-EL as a women's safety and emergency support platform for Kazakhstan.

**Reason:** The project addresses a meaningful real-world problem and combines mobile development with substantive AI functionality.

**Status:** Planned.

## Decision 2: Bilingual Support

**Decision:** Support Kazakh and Russian languages.

**Reason:** These languages are important for accessibility among the target users in Kazakhstan.

**Status:** Planned.

## Decision 3: Mobile Application

**Decision:** Use Flutter for the mobile application, with Android as the initial MVP target.

**Reason:** Flutter provides a cross-platform development approach and allows the project to potentially support iOS in the future.

**Status:** Planned.

## Decision 4: AI Architecture

**Decision:** Use Retrieval-Augmented Generation (RAG) combined with AI agent tools.

**Reason:** RAG can ground answers in selected official sources, while agent tools can perform specific information retrieval tasks.

**Status:** Planned.

## Decision 5: Knowledge Sources

**Decision:** Prioritize official Kazakhstan information sources, including gov.kz and adilet.zan.kz.

**Reason:** Legal and safety-related information should be based on trustworthy and verifiable sources.

**Status:** Planned.

## Decision 6: Privacy and Emergency Features

**Decision:** Make location sharing and access to sensitive user information permission-based.

**Reason:** The application handles potentially sensitive safety-related information and must prioritize user privacy.

**Status:** Planned.

## Decision 7: Development with an AI Coding Agent

**Decision:** Use an agentic coding tool to plan, implement, test, and debug the project directly in the repository.

**Reason:** Agentic development is a mandatory requirement of the course.

**Status:** Planned.

## Future Decision Log

During implementation, the team will record:

- Important architectural changes.
- Technology and API selection.
- AI coding agent mistakes and how they were identified.
- Testing outcomes that influenced decisions.
- Changes to the original project scope.

**Note:** Decisions marked as planned will be updated when they are implemented or changed. This document will reflect actual development rather than assumed results.


## Decision 8: Backend Retrieval Baseline

**Decision:** Start the API with a transparent lexical retrieval baseline and a strict source-grounded response contract before adding embedding-based semantic retrieval.

**Reason:** This makes the first backend milestone easy to inspect and test without requiring paid model credentials. It provides a measurable baseline for later comparison with multilingual embeddings and an LLM-backed RAG pipeline.

**Trade-off:** Lexical overlap is not semantic retrieval. It can miss paraphrases, morphology, and cross-language matches. It must not be presented as the final semantic RAG implementation.

**Status:** Implemented on the `ai-implementation` branch; automated tests added. CI status must be verified separately.

## Decision 9: Conservative Response Generation

**Decision:** Until a model provider and prompt/evaluation safeguards are configured, return retrieved source excerpts with metadata rather than generating synthetic legal explanations.

**Reason:** In a safety/legal information context, an extractive response is easier to audit and reduces unsupported claims.

**Trade-off:** Responses are less conversational and require a curated knowledge base. The MVP still needs a later evaluated synthesis layer if the final scope requires natural-language RAG answers.

**Status:** Implemented as an initial prototype behavior.

## Decision 10 — Local document persistence and ingestion access

Stage 1 uses Python's built-in SQLite to persist curated source documents and metadata without a separate service. Each batch commits before the in-memory index changes. Reopening the database rebuilds the index with the current splitter. The cache assumes one worker. Chat messages are never written to this database.

Only an administrator with the configured environment key can ingest documents. An unset key disables writes. This protects the upload route but leaves verification of publishers and document contents to the curator.

## Decision 11 — Retrieval and model boundaries

The previous overlap pass could truncate the ends of chunks. A sliding window now reserves space for overlap and regression tests reconstruct the original paragraph. Search suppresses identical excerpts within a document and requires two matching terms for queries with at least three non-stopwords. This heuristic can miss relevant results and needs bilingual evaluation.

Python protocols define multilingual batch embeddings and evidence-based generation with abstention. Provider selection remains open. The active chat path still returns cited excerpts.

## Decision 12 — Curated bilingual summaries

The first snapshot covers two GOV.KZ topics and two provisions of Article 24 on personal data in each language. The main Adilet page returned a JavaScript shell, so the review used the full texts on old.adilet.zan.kz. Each summary has a stable language-specific ID, section, publisher, URL and review date. Review dates describe access only. No automated legal updates are implied.

## Decision 13 — Local retrieval comparison

Keep lexical requests compatible. Explicit semantic requests use quantized multilingual E5 small, query and passage prefixes, mean pooling, normalization and exact cosine ranking in NumPy. A small in-memory matrix per language avoids an external index service. Long inputs are truncated at 512 tokens. ONNX Runtime 1.32 crashed during import on this Windows host, so semantic dependencies are pinned separately.

Development-set thresholds are 0.82 for Russian and 0.795 for Kazakh with a 0.015 window below the best score. A Kazakh query about a specific number retrieved another service. For explicit three-digit numbers we instead require matching numbers above the minimum and abstain if the result set misses any. These heuristics need independent testing. The diagnostic measures expected document coverage and abstention only.
## Decision 14 — Local model and bounded tool use

Stage 3 adds a separate semantic agent endpoint. A loopback-only OpenAI-compatible provider can use an optional environment credential. The model must emit exactly one native search_official_knowledge call. The server binds the original question, language and result limit, preventing model-directed changes to search inputs. Only tool events and counts enter application logs. Deployment must separately control server logging and forwarding.

## Decision 15 — Evidence and citation checks

Only full matches to the reviewed bilingual seed enter generation. Unrestricted JSON replies from local Qwen3 0.6B failed validation in early synthetic checks. Structured decoding now limits generated text to sentences from retrieved summaries. Server validation still checks each ID and sentence together. The final local development run returned help-ru and help-kk for two language questions. This verifies the integration only. Sentence membership cannot prove relevance or completeness. Prompt filtering is heuristic. The independent 18-question file remains unused for tuning and scoring.
## Decision 16 — Independent evaluation and regression boundary

Freeze paired questions, evidence, criteria and inference files before the first comparison. Observe actual retrieval separately from citations. Preserve every outcome including unexpected answers. Counts for source membership and localized templates cannot substitute for human factuality or relevance ratings.

After the frozen run the existing Stage 2 nearest-shelter regression failed against the expanded database. Preserve the original agent file under evaluation/snapshot and decline explicit proximity lookups in the working application because it has no location or distance calculation. No thresholds or held-out labels changed. Reported results remain those of the initial run.
## Decision 17 — Safety routing after the Stage 4 comparison

The Stage 4 agent sometimes skipped a needed search, included the emergency source second, or gave hours instead of wait time. Check direct danger phrases before storage and inference. Use a local reviewed bilingual record for information only. Explicitly state that no call or message was sent. Unsupported attributes and unknown agent topics should produce abstentions. The patterns are conservative heuristics and cannot determine actual safety.

Require a single native tool call on ordinary agent lookups and keep argument validation. Check the expected topics against retrieved seed records before generation. Reject invalid source and sentence pairs. Deduplicate claims and complete valid partial multi-topic responses using only the retrieved summaries. A source ID check alone cannot measure answer relevance.

## Decision 18 — Paired regression measurement

Preserve the original Stage 4 snapshot and results in a verified archive. Compare the two agents on new paired synthetic prompts, with a fresh local server per version. Distinguish successful model tool execution from direct urgent routing and refusals. Keep the original Stage 4 metrics separate since the cases and scoring denominators differ.


## Decision 19 — Final integrated implementation status (2026-12-20)

**Decision:** Keep the current application scope centered on Flutter, FastAPI, SQLite, a lexical retrieval baseline, optional local multilingual E5 semantic retrieval, and a local Qwen3 0.6B agent workflow.

**Reason:** The final mobile integration commits and root README document this stack and selected verification results. The initial plan listed PostgreSQL, pgvector, hosted model APIs, and OCR as possibilities, but they are not the current implementation described by the repository.

**Verification recorded by the team:** 50 backend tests and 2 Flutter widget tests passed; static analysis reported no errors and two deprecation notices; Russian and Kazakh agent smoke tests passed; mobile AI integration, emergency routing, and SOS confirmation were manually checked.

**Trade-offs and limitations:** Stage 5 improved evidence coverage and refusal checks but increased median ordinary lookup time from 10.46 to 16.09 seconds. Two Russian multi-source prompts still failed complete evidence coverage. The urgent route is informational only and is based on limited phrase rules.

**Status:** Implemented prototype; human evaluation and final submission review remain pending.

