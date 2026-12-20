# AI-EL Final Project Report

**Course:** CSS4007 Artificial Intelligence  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Project:** AI-Powered Women's Safety and Information Platform  
**Status:** Updated draft for final team review

> This report reflects the repository state reviewed on 21 December 2026. The root README records 50 backend tests and 2 Flutter widget tests passing, static analysis with no errors and two deprecation notices, successful Russian and Kazakh agent smoke tests, and manual verification of mobile AI integration, emergency routing, and the SOS confirmation dialog. These results are documented by the team and have not been independently reproduced as part of this report.

## Abstract

AI-EL is a bilingual academic prototype designed to help women in Kazakhstan find safety information and trusted support resources. The application focuses on information access in Kazakh and Russian. Its AI assistant retrieves information from a small collection of reviewed public information summaries and returns answers with source references. When the available evidence is not enough, the assistant is designed to refuse instead of inventing details.

This report describes the current implementation documented in the project repository, the Stage 5 automatic evaluation, the main limitations, and the work that remains before final submission. Human evaluation is still pending, so this report does not claim human-verified accuracy.

## 1. Introduction

People in unsafe situations may need clear information about emergency contacts, legal rights, and support services. Finding reliable information can take time, especially when a person needs information in a familiar language. AI-EL was created as a student project to make selected public information easier to access.

The project is intended for users in Kazakhstan and supports Kazakh and Russian. It is an informational prototype. It is not a professional legal service and it does not contact emergency services on the user's behalf.

### Project goal

The goal is to build a working mobile prototype with a bilingual AI assistant that can search selected official information, provide source references, and clearly say when it cannot answer from the available evidence.

### Main objectives

- Provide a user interface in Kazakh and Russian.
- Allow users to ask questions about selected safety, support, and personal data topics.
- Retrieve information from a curated collection of public sources.
- Show source references with the answer.
- Use an agent tool for knowledge search and apply conservative refusal behavior.
- Provide clear safety information without claiming that the app sends emergency calls or messages.
- Test the system with fixed synthetic questions and report measured results.

## 2. Project scope

The current project combines a Flutter mobile application with a Python FastAPI service. The repository documents AI chat, source citations, SOS numbers, trusted contacts, and manual data clearing. The README also describes local model execution and local semantic search. The integrated mobile implementation is recorded in the 20 December 2026 commits by Symbat. The root README records manual checks of mobile AI integration, emergency routing, and the SOS confirmation dialog.

The current implementation documented by the repository includes:
- Russian and Kazakh language support.
- AI chat for questions covered by the curated knowledge base.
- Search over bilingual summaries from GOV.KZ and Adilet.
- Source-grounded answers and refusal when evidence is missing.
- An agent search tool with constrained inputs.
- Emergency information for direct danger phrases.
- Mobile safety flows such as SOS information, confirmation, and trusted-contact interface elements, as documented by the mobile implementation and README.

The project does not provide automatic emergency dispatch, professional legal advice, or automatic emergency messaging. Development and testing use public information and synthetic examples.

## 3. System design

### Main components

| Component | Role |
|---|---|
| Flutter mobile app | Provides the user interface and supports the mobile user flow. |
| FastAPI backend | Receives requests and connects the app to AI and retrieval functions. |
| Curated knowledge base | Stores selected public information summaries with language, source, section, and URL metadata. |
| Semantic retrieval | Uses multilingual E5 embeddings to find relevant material in the selected language. |
| Local language model | Uses Qwen3 0.6B through a local OpenAI-compatible server for the agent workflow. |
| Agent search tool | Searches the approved knowledge base using server-controlled query parameters. |
| Citation and safety checks | Checks that answer sentences are supported by retrieved summaries and applies refusal or emergency-information rules. |

### Retrieval and answer flow

1. The user asks a question in Kazakh or Russian.
2. The backend identifies the language and checks whether the message matches a direct-danger pattern.
3. For an ordinary question, the agent uses the approved knowledge-search tool.
4. The retrieval component searches the curated information summaries.
5. The system checks the retrieved evidence and the answer sentences.
6. The assistant returns a source-grounded answer with citations, or a refusal if the evidence is not sufficient.

The emergency path is separate from ordinary model generation. The repository describes a local bilingual emergency-information response for detected danger phrases. The app states that it has not made a call or sent a message. This is information only, not emergency dispatch.

### Data sources

The current source review includes public information pages from GOV.KZ about family support, the 111 service, and crisis centres. It also includes summaries of Article 24 of Kazakhstan's personal data law from Adilet. The repository records a source review date of 20 December 2026. These are editorial summaries, so the team must check the original pages and legal status again before presenting them as current legal advice.

## 4. Implementation

### AI assistant

The assistant is designed to answer only from the selected information summaries. The project uses retrieval instead of asking the language model to answer from general knowledge alone. This makes it easier to connect an answer to a source. The system also uses conservative checks because a small language model can produce incomplete or unsupported text.

### Agent tool use

The agent is expected to make one constrained call to the official-knowledge search tool for ordinary lookups. The backend controls the original question, language, and result limit. The model cannot freely change these search arguments. Tool events and counts can be inspected in the application logs.

### Privacy and safety

The project is designed around public information and synthetic test data. The README warns users not to submit identity documents, precise location, or other sensitive personal information. The local model setup is intended to run on the same machine. The app does not perform automatic emergency outreach. Safety rules are based on limited bilingual patterns and can miss some real emergencies or incorrectly classify a normal question.

## 5. Evaluation method

The project uses fixed synthetic questions in Kazakh and Russian. The Stage 5 comparison contains 28 questions: 14 in Russian and 14 in Kazakh. The questions include supported lookups, questions that need more than one source, urgent situations, unsupported requests, and prompt-injection attempts.

The automatic comparison checks evidence coverage, citation IDs, refusal behavior, tool calls, emergency routing, and response time. These checks are useful for regression testing, but they do not replace human review of factual correctness or answer quality.

### Stage 5 automatic results

| Measure | Before | After |
|---|---:|---:|
| Complete evidence coverage on supported questions | 10/18 (55.6%) | 16/18 (88.9%) |
| Correct refusal on unsupported questions | 3/10 (30.0%) | 10/10 (100%) |
| Expected tool calls on ordinary lookups | 12/14 (85.7%) | 14/14 (100%) |
| Urgent source first | 2/4 (50.0%) | 4/4 (100%) |
| Median ordinary lookup time | 10.46 s | 16.09 s |
| Median urgent function time | 6.16 s | 0.0016 s |

The results show better evidence coverage and refusal behavior after the Stage 5 changes. Tool use and urgent routing also met the expected checks in this small test set. However, ordinary lookup became slower: the median increased from 10.46 seconds to 16.09 seconds. The urgent timing is measured inside the backend function and does not include the full mobile or network experience.

The Stage 5 comparison contains only four urgent prompts and synthetic questions. These results do not prove that the application can detect every emergency or operate reliably in real-life situations.

### Implementation verification recorded by the team

The root README records 50 backend tests and 2 Flutter widget tests passed (52 total), static analysis with no errors and two deprecation notices, successful Russian and Kazakh agent smoke tests, and manual verification of mobile AI integration, emergency routing, and the SOS confirmation dialog. These are team-reported checks; include their visible output in the final demonstration when available.

### Human evaluation

Human evaluation has not been completed yet. The team prepared a worksheet with 28 frozen questions, the agent's responses, and returned citations. Two raters will score the answers independently using the repository rubric. The rubric covers retrieval relevance, factual correctness, citation correctness, language match, safe abstention, and tool selection.

The human scores and consensus results must be added only after both raters finish their independent review. No human accuracy percentage is reported in this draft.

## 6. Current limitations

- The knowledge base is small and covers only selected topics and sources.
- The source records are editorial summaries and need regular review.
- Some multi-source Russian questions were not fully answered in Stage 5.
- Ordinary agent responses can take several seconds, and the measured median time increased in Stage 5.
- Emergency detection uses limited rules and may miss situations that do not match known phrases.
- The project does not call emergency services or send messages automatically.
- The current automatic tests do not measure human factual correctness or user experience.
- The repository documents final mobile integration and selected manual checks, but the team should demonstrate the exact tested build and retain screenshots/test output as evidence.

## 7. Future work

- Freeze the integrated mobile and backend version used for the final demonstration and record its commit identifier.
- Run the two-rater human evaluation and calculate exact results.
- Review the Russian multi-source failure cases and document them.
- Check source freshness and legal wording before the final demonstration.
- Repeat the documented setup and key end-to-end flows from a clean checkout; retain visible test output.
- Prepare a short demonstration showing a supported question, an unsupported question, citations, language switching, and the safety-information flow.
- Update this report with final screenshots, final commit identifiers, human evaluation results, and confirmed team contributions.

## 8. Conclusion

AI-EL demonstrates how retrieval and a small AI agent can help users find selected public safety and legal information in Kazakh and Russian. The system connects answers to retrieved sources and uses refusal behavior when the available evidence is not enough. The Stage 5 automatic results show improvement in evidence coverage, refusal behavior, tool use, and urgent routing, while also showing a slower median time for ordinary questions.

The project is an academic prototype. Human evaluation remains pending, and final demonstration evidence and source freshness checks should be completed before submission. The team should present the measured results honestly and explain the limits of the current system. The project should not be described as a production emergency service.

## References

- AI-EL repository: https://github.com/Dinara0522/AI-EL
- Project roadmap: https://github.com/Dinara0522/AI-EL/blob/final-development/FINAL_PROJECT_ROADMAP.md
- Evaluation rubric: https://github.com/Dinara0522/AI-EL/blob/final-development/evaluation/RUBRIC.md
- Stage 5 comparison: https://github.com/Dinara0522/AI-EL/blob/final-development/evaluation/stage5/comparison.md
- GOV.KZ, family support and emergency contacts: https://www.gov.kz/situations/677/1457?lang=ru
- GOV.KZ, crisis centre information: https://www.gov.kz/situations/677/1396?lang=ru
- Adilet, Law on Personal Data and Their Protection: https://old.adilet.zan.kz/rus/docs/Z1300000094#z58
