# REFLECTION.md — AI-EL

**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Course:** CSS4007 Artificial Intelligence  
**Repository:** https://github.com/Dinara0522/AI-EL

> This reflection is a submission draft. Each member must review it, add their own first-person account, and correct any statement that does not match their actual experience before submission.

## What we delegated to agentic tools

We used an agentic coding workflow to help inspect the repository, propose implementation steps, create and modify backend files, add API routes and request/response schemas, implement a first retrieval baseline, write tests, and configure a GitHub Actions workflow. The intended workflow was iterative: inspect existing files, make a bounded change, run tests, inspect the diff, and keep a record of decisions.

The backend implementation submitted in PR #1 includes a FastAPI service, a language-filtered lexical knowledge search, bounded text chunking with overlap, source metadata, extractive answers with citations, an explicit knowledge-search tool, safe abstention when no evidence is found, and API tests. The CI run associated with the pull request completed successfully, including the `pytest -q` step.

## Where the agent-assisted implementation helped

The agentic workflow accelerated the initial backend scaffold and made the API contract visible through FastAPI/OpenAPI. It also helped establish a repeatable testing path and made conservative response behavior explicit. Keeping retrieval lexical at first allowed the team to establish a dependency-light baseline before attempting embeddings and an LLM provider.

## Limitations, failures, and human review

The initial project documentation described many planned features as though they were part of the product. Review of the actual repository showed that the mobile application, production document ingestion, semantic embedding retrieval, LLM synthesis, OCR, and emergency-service integration were not implemented in the backend milestone. The README and decision records therefore need to distinguish planned work from implemented behavior.

The lexical retrieval baseline is not semantic RAG. It can miss paraphrases, inflections, and cross-language equivalents. A successful API test run does not establish that the assistant gives correct legal guidance or that its retrieval quality is adequate. The current response is extractive rather than model-synthesized, and the knowledge base must be populated with curated, checked official material before a meaningful domain evaluation.

The ingestion endpoint has no authentication and must remain local or otherwise protected. The prototype is not an emergency dispatch service; a UI shortcut must never be described as a message delivered to police, emergency services, or a trusted contact unless delivery is genuinely verified. Real survivor data and precise personal location must not be used in tests.

## What we would do differently

We would define a smaller end-to-end vertical slice earlier: a small curated set of official sources, source-grounded retrieval, a user-facing client, safe abstention, and a fixed evaluation set. We would establish the evaluation set before tuning retrieval, compare the baseline with an embedding-based retriever on the same questions, and record every tool-assisted session as it happens. We would also validate the clean-install README and mobile/backend integration earlier rather than leaving these to the final stage.

## Current status and remaining work

At the time this draft was prepared, the backend implementation was in a draft pull request and had not yet been merged into `main`. The repository still requires verification of the final client, official-source corpus, bilingual evaluation dataset and measured results, three to five genuine agent-session logs, both members' contribution evidence, and the final tagged release/commit. Do not claim any of these are complete until the corresponding artifacts exist and have been checked.

## Individual member statements — complete before submission

### Dinara Bergen
[Add a first-person account of the backend/AI work you personally completed, the coding agent sessions you used, one concrete mistake or limitation you identified, how you verified or corrected it, and what you learned.]

### Symbat Toregaliyeva
[Add a first-person account of the mobile/UI/SOS work you personally completed, the agentic coding sessions or tools you used, one concrete mistake or limitation you identified, how you verified or corrected it, and what you learned.]
