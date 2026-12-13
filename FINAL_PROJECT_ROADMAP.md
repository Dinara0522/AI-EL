# AI-EL — Final Project Execution Roadmap

**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Course:** CSS4007 Artificial Intelligence  
**Repository:** https://github.com/Dinara0522/AI-EL

## 1. Objective

Deliver a working, locally runnable academic prototype of AI-EL: a bilingual (Kazakh/Russian) women's safety information and support application for Kazakhstan. The prototype must demonstrate real implementation, a substantive RAG-based AI feature, at least one working agent tool, reproducible evaluation, privacy-aware SOS/trusted-contact flows, and honest limitations.

This roadmap does not claim that any listed feature is already implemented.

## 2. Definition of Done

The project is ready for final demonstration when all of the following are true:

- A reviewer can follow the README and run the backend and mobile/demo client from a clean checkout.
- The user can switch between Kazakh and Russian.
- The user can ask a question in either language and receive an answer grounded in retrieved official documents.
- Answers display source title, issuing body, relevant section/page where available, source URL, and last-checked date.
- The assistant says when the knowledge base does not support an answer; it does not invent laws, phone numbers, shelters, or procedures.
- At least one agent tool is actually invoked and its tool call/result is observable in logs or the UI.
- SOS/trusted-contact interactions are user-initiated and clearly distinguish a local shortcut/demo from a message actually delivered.
- A fixed bilingual evaluation set contains at least 30 questions, with expected evidence/answer criteria and recorded results.
- Tests cover normal input, unsupported questions, retrieval failure, malformed input, and API errors.
- API keys are read from environment variables; no secrets or real sensitive user data are committed.
- Documentation, agent logs, team contributions, and demo script reflect the implementation that exists.

## 3. Recommended MVP Scope

### Must-have
1. Backend API (Python + FastAPI).
2. Curated official-source knowledge base (initially gov.kz and Adilet).
3. Document ingestion and chunking with metadata.
4. Embedding and vector retrieval (start with a simple local vector index such as FAISS; keep the interface replaceable).
5. RAG answer generation with citations and an explicit insufficient-evidence response.
6. At least one real agent tool, e.g. search the indexed legal/support documents with filters and return the top evidence.
7. Bilingual user interface/chat experience.
8. Safe SOS/trusted contact demo: call/message shortcuts or a confirmation screen; no claim of automatic emergency dispatch.
9. Evaluation runner and 30+ test cases.

### Stretch only after MVP
- OCR for a user-selected synthetic/sample document.
- Safety-plan/checklist generation grounded in sources.
- Additional source connectors or map-based resource discovery.

Do not spend MVP time on GPS background tracking, hidden/disguised access, real notification delivery, production authentication, or a full PostgreSQL deployment unless the core flow is already stable. Any location sharing must be explicit, visible, and permission-based.

## 4. Proposed Architecture

- Client: Flutter/Dart as originally planned. If Flutter environment becomes a blocker, agree as a team on a lightweight web demo rather than leaving the product non-runnable.
- Backend: Python, FastAPI, Pydantic.
- Ingestion: fetch/curate public documents; preserve URL, title, publisher, language, publication/effective date when available, and retrieval/check date.
- Retrieval: embeddings plus local FAISS index initially; source metadata stored alongside chunks.
- Generation: LLM API behind a provider interface. API key via environment variable only.
- Agent: a small explicit tool-calling loop with a narrow tool such as search_official_knowledge(query, language, topic); validate tool inputs and log invocation/result.
- Evaluation: deterministic test runner that records question, language, expected evidence, retrieved documents, answer, citation correctness, relevance, factuality, abstention and latency.

## 5. Work Breakdown

### Dinara — AI/backend/evaluation
- Implement backend API and configuration.
- Build source ingestion, metadata schema, chunking, embeddings, retrieval.
- Implement cited RAG response and insufficient-evidence behavior.
- Implement and demonstrate one agent tool.
- Create 30+ bilingual test cases and evaluation runner/report.
- Review legal content and record source freshness/version.
- Maintain agent logs and technical decisions.

### Symbat — mobile/interface/integration
- Implement bilingual screens and navigation.
- Build chat interface and API integration.
- Implement SOS/trusted-contact user flow and safe messaging/call shortcuts.
- Handle location permission only for an explicit user action, if included.
- Add loading, offline/error, and no-results states.
- Run functional tests and prepare screenshots/demo walkthrough.

### Both
- Agree on API contracts and MVP scope before parallel changes.
- Review each other's pull requests/commits.
- Run end-to-end tests on a clean checkout.
- Prepare presentation, demo script, limitations, and Q&A.

## 6. Evaluation Protocol

Use at least 30 fixed questions, balanced across Kazakh and Russian. Include:
- Direct factual questions whose answers appear in the indexed sources.
- Questions requiring retrieval from more than one source/chunk.
- Questions about procedures and available support resources.
- Out-of-scope or unsupported questions where the correct action is to abstain.
- Paraphrases and spelling variations.

For each question, record:
- Retrieval relevance: whether top-k evidence supports the question.
- Citation correctness: whether each cited source actually supports its associated claim.
- Factual correctness: human rubric against the source, not model confidence.
- Language appropriateness: whether the answer matches the user's language.
- Safe abstention: whether unsupported claims are declined.
- Tool correctness: whether the right tool is called with valid arguments.

Report numerator/denominator and examples of failures. Do not invent a target score or report unrun tests as passed. Where possible, compare RAG+tool mode with a plain LLM baseline on the same questions.

## 7. Data and Safety Rules

- Prefer primary government/legal sources and retain source URL and checked date.
- Verify current legal validity/effective date before representing a legal rule as current.
- The app is informational, not emergency dispatch or legal representation.
- For imminent danger, show verified official emergency channels and encourage contacting the relevant service directly; clearly label all information with its source.
- Do not store chat histories or location by default.
- Never send location or messages without explicit user action and permission.
- Test only with public information and synthetic examples.
- Never commit .env, access tokens, private documents, or real survivor data.

## 8. Agentic Coding Evidence

For meaningful Codex/Claude Code sessions:
1. Record the task and relevant context.
2. Keep the prompt/agent transcript with secrets removed in agent-logs/.
3. Record changes the agent proposed, tests run, failures, and human review.
4. Update DECISIONS.md when an architecture or scope decision changes.
5. Students must understand and review every merged change.

## 9. Final Demo Sequence

1. Explain the problem and target users.
2. Switch the interface between Kazakh and Russian.
3. Ask a supported question; show the retrieved official source and citation.
4. Ask an unsupported question; show safe abstention.
5. Demonstrate the agent tool call and retrieved evidence.
6. Demonstrate SOS/trusted-contact shortcut without implying an emergency message was delivered.
7. Show evaluation dataset, measured results, and one limitation.
8. Show repository, tests, setup instructions, and agentic-development evidence.

## 10. Final Submission Checklist

- [ ] Runnable source code and clear README setup
- [ ] Working mobile or agreed demo client
- [ ] Working backend and RAG
- [ ] Visible source citations and abstention
- [ ] At least one working agent tool
- [ ] Bilingual test set (30+ questions)
- [ ] Reproducible evaluation report with actual results
- [ ] Functional and error-path tests
- [ ] Privacy/security review and no committed secrets
- [ ] Updated DECISIONS.md and sanitized agent logs
- [ ] Final demo script and presentation
- [ ] Individual contribution evidence for both teammates
