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
