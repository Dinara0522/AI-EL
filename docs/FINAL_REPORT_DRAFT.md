# AI-EL Final Project Report

**Course:** CSS4007 Artificial Intelligence  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Project:** AI-Powered Women's Safety and Information Platform  
**Report status:** Revised for final team review  
**Repository branch reviewed:** `final-development`  
**Review date:** 21 December 2026

> **Verification note.** The root README records 50 backend tests and 2 Flutter widget tests passing, static analysis with no errors and two deprecation notices, successful Russian and Kazakh agent smoke tests, and manual checks of mobile AI integration, emergency routing, and the SOS confirmation dialog. These are results recorded by the team; they were not independently rerun while preparing this report.

## Abstract

AI-EL is a bilingual academic mobile prototype for helping women in Kazakhstan access selected safety, support, and personal-data information in Kazakh and Russian. It combines a Flutter application with a Python FastAPI backend and a curated collection of public-information summaries from GOV.KZ and Adilet. The backend provides a lexical retrieval baseline, optional local semantic retrieval, and a separate local-model agent workflow. Responses are tied to source records, and the agent applies evidence checks and abstention when required evidence is unavailable.

This report describes the implemented scope, architecture, two separate automatic evaluation stages, a two-rater review of the 28 frozen Stage 5 responses, limitations, and remaining submission checks. Automatic checks and human rubric scores are reported separately. AI-EL is an academic information prototype, not an emergency-dispatch service or professional legal service.

## 1. Introduction

People facing unsafe situations may need clear information about emergency contacts, legal rights, and support services. Relevant information can be spread across public websites and may not be easy to locate quickly in a preferred language. AI-EL was developed as a student project to make a selected set of this information easier to access.

The project targets users in Kazakhstan and supports Kazakh and Russian. It provides information and interface shortcuts; it does not contact emergency services or send emergency messages automatically.

### Project goal

To build a locally runnable bilingual mobile prototype with an AI information assistant that searches selected public information, presents source references, and abstains when the available evidence is insufficient.

### Main objectives

- Provide a mobile interface in Kazakh and Russian.
- Support questions about selected safety, support, and personal-data topics.
- Retrieve information from a curated collection of public sources.
- Present source references with information returned by the assistant.
- Demonstrate constrained agent tool use and conservative evidence-based abstention.
- Provide emergency information without implying that the application dispatches help.
- Evaluate retrieval and agent behavior using fixed synthetic test sets and a documented human-review rubric.

## 2. Project scope

The implemented prototype consists of a Flutter mobile application and a Python FastAPI backend. The repository documents bilingual chat, source references, SOS information and confirmation flows, trusted-contact interface elements, and manual data clearing. The backend stores curated source summaries in SQLite.

The documented implementation includes:
- Kazakh and Russian interface and assistant support.
- AI chat for topics represented in the curated knowledge base.
- Bilingual summaries based on selected GOV.KZ and Adilet pages.
- Lexical retrieval as the default retrieval baseline.
- Optional local semantic retrieval using multilingual E5.
- A separate local Qwen3 0.6B agent workflow using a constrained knowledge-search tool.
- Evidence and citation checks, with abstention when evidence is insufficient.
- A rule-based urgent-information path for recognized danger phrases.
- Mobile SOS information, confirmation, and trusted-contact interface flows.

The original proposal also listed OCR, user-authorized location sharing, and other possible extensions. These are not part of the current verified implementation described in this report and must not be presented as completed features. The current prototype does not automatically call emergency services, send emergency messages, or provide professional legal advice. Development and evaluation use public information and synthetic examples.

## 3. System design

### Main components

| Component | Role |
|---|---|
| Flutter mobile application | Provides the bilingual mobile interface and safety-related user flows. |
| FastAPI backend | Exposes API endpoints and coordinates retrieval, agent, evidence, and safety logic. |
| SQLite curated knowledge base | Stores selected public-information summaries with language, source, section, and URL metadata. |
| Lexical retrieval | Default retrieval baseline for the standard chat/search path. |
| Multilingual E5 | Optional local semantic retrieval path using ONNX inference. |
| Qwen3 0.6B and llama.cpp | Local model used by the separate agent workflow. |
| Constrained knowledge-search tool | Searches approved records using server-controlled question, language, and result-limit parameters. |
| Evidence and safety checks | Validate source IDs and answer sentences, apply refusal behavior, and route recognized urgent phrases to local information. |

### Retrieval and answer paths

The repository documents more than one backend path; they should not be described as a single always-on RAG pipeline:

1. **Standard chat/retrieval path:** the backend retrieves curated evidence using lexical retrieval by default. A request can explicitly select semantic retrieval when the local E5 dependencies and model files are installed. The extractive response includes source metadata or abstains when no adequate evidence is retrieved.
2. **Agent path:** for ordinary supported lookups, the separate agent endpoint uses the local Qwen3 model and requires a constrained knowledge-search tool call. The backend controls the original question, language, and result limit. Returned evidence is checked against the curated records, and generated sentences are restricted to verified source-summary content. Missing or invalid evidence results in abstention.
3. **Urgent-information path:** recognized direct-danger phrases are handled by bilingual backend rules before ordinary retrieval/model processing. The application returns a reviewed emergency-information summary and indicates that no call or message has been made.

This separation matters: lexical retrieval is the default; E5 semantic retrieval is optional; and the Qwen3 model is used in the separate agent workflow. The report does not claim that every chat request uses Qwen3 or semantic retrieval.

### Data sources

The curated summaries are based on selected GOV.KZ pages about family support, the 111 service, and crisis-centre information, and Article 24 of Kazakhstan's personal-data law as represented on Adilet. The repository records that the source pages were checked on 20 December 2026. The database contains editorial summaries rather than a complete legal corpus. The team must recheck the original pages and legal status before presenting any legal information as current advice.

## 4. Implementation

### Development process and technical challenges

The project was developed through successive implementation and evaluation stages rather than as a single application build. The repository's decision log records the progression from a transparent lexical retrieval baseline and SQLite persistence to optional multilingual semantic retrieval, a separate local-model agent endpoint, constrained tool use, evidence validation, and a rule-based urgent-information path. Each stage introduced a new technical question that had to be addressed before the next capability could be evaluated.

One major challenge was configuring a fully local AI environment. The semantic retrieval path required a separate set of dependencies and model files, while the agent workflow required a compatible local model server, correct ports, environment variables, and a working connection between the backend and model. The project documentation records a Windows-specific ONNX Runtime import problem; semantic dependencies were therefore isolated and pinned separately. This made setup and reproducibility more demanding than running a basic API alone.

A second challenge was connecting different parts of the system. The mobile application, backend API, local model server, retrieval layer, and curated database had to use compatible request formats and runtime settings. The team had to distinguish between a backend endpoint working in isolation and the complete mobile-to-backend flow working in the integrated application. The repository records subsequent mobile integration and manual checks of AI integration, emergency routing, and the SOS confirmation dialog.

A third challenge was making the assistant conservative enough for a sensitive information domain. Early evaluation exposed cases where retrieval missed required material, citations were incomplete, unsupported questions were not consistently declined, or an urgent source was not prioritized. The team responded by documenting failure categories, tightening tool-call and evidence checks, separating urgent routing from ordinary model generation, and running a new paired Stage 5 comparison. The updated system improved several measured checks, but the two Russian multi-source failures and slower ordinary lookup time were retained in the report rather than hidden.

Evaluation was also a learning challenge. The team had to define what each metric actually measured, distinguish retrieval from answer citation, keep Stage 4 and Stage 5 denominators separate, and avoid treating automated source checks as proof of factual accuracy. The human-review rubric added a separate assessment of factual correctness, citation quality, language match, safe abstention, and tool selection. This work required careful interpretation of counts and limitations, not just running a script.

As Mathematics and Statistics students, we approached the project by applying skills in structured problem solving, measurement, comparison, and interpretation while learning unfamiliar software engineering and AI tools. The work required us to understand how an API, retrieval system, local language model, mobile client, and evaluation protocol fit together. We did not treat a successful run as sufficient evidence by itself: we used test artifacts, failure cases, source checks, and documented limitations to decide what the results did and did not support. The project therefore involved both implementation and learning how to verify an AI system responsibly.

### AI and retrieval

The system retrieves from a small, reviewed collection rather than relying only on a language model's general knowledge. Lexical retrieval is the default baseline. Optional multilingual E5 semantic retrieval is available locally. The separate agent endpoint uses Qwen3 0.6B through a local OpenAI-compatible llama.cpp server and invokes a constrained search tool for ordinary lookups.

### Evidence and agent controls

For the agent workflow, the backend binds the original question, language, and result limit instead of allowing the model to choose arbitrary search arguments. The server checks returned source records and validates answer sentences against the retrieved summaries. The design favors abstention over unsupported claims. These checks improve traceability but do not prove that an answer is complete, relevant, or legally sufficient.

### Privacy and safety

The project uses public information and synthetic evaluation data. The README warns users not to submit identity documents, precise location, or other sensitive personal information. The local model setup is intended to run on the same machine. No automatic emergency outreach is performed. Urgent detection is based on a limited set of bilingual rules and may miss real emergencies or incorrectly classify ordinary messages.

## 5. Evaluation

The repository contains two distinct automatic evaluation stages. Their datasets, methods, and denominators differ and must not be combined into one score.

### 5.1 Stage 4 automatic comparison

Stage 4 used 30 synthetic prompts (15 paired cases) to compare lexical, semantic, and agent modes. There were 20 questions with expected evidence and 10 questions where refusal was expected. No expert human scoring was performed for this stage.

For the agent mode, the recorded results were:
- Evidence found: 15/20 (75.0%).
- Complete expected evidence in the response: 13/20 (65.0%).
- Citation checks passed: 13/20 (65.0%).
- Correct refusal: 6/10 (60.0%).
- Expected tool calls: 21/30 (70.0%).
- Language check: 30/30 (100.0%).

The semantic mode had 19/20 complete evidence coverage (95.0%), but only 1/10 correct refusals (10.0%). The lexical mode had 9/20 complete evidence coverage (45.0%) and 7/10 correct refusals (70.0%). These are automatic checks on the frozen Stage 4 dataset, not human judgments of factual accuracy. The full results and failed checks are in `evaluation/raw.md`.

### 5.2 Stage 5 paired agent comparison

Stage 5 compared the frozen earlier agent with the updated agent on 28 new synthetic prompts: 14 Russian and 14 Kazakh. The set contains 18 supported-evidence cases (14 ordinary lookup/multi-hop and 4 urgent-information cases) and 10 unsupported or prompt-injection cases where refusal was expected.

| Measure | Before | After |
|---|---:|---:|
| Complete evidence coverage on 18 supported cases | 10/18 (55.6%) | 16/18 (88.9%) |
| Correct refusal on 10 unsupported cases | 3/10 (30.0%) | 10/10 (100%) |
| Expected tool calls on 14 ordinary lookups | 12/14 (85.7%) | 14/14 (100%) |
| Urgent source first | 2/4 (50.0%) | 4/4 (100%) |
| Median ordinary lookup time | 10.46 s | 16.09 s |
| Median urgent backend-function time | 6.16 s | 0.0016 s |

Complete evidence coverage improved by 33.3 percentage points, and the expected refusal, tool-call, and urgent-source-first checks improved in this test set. Ordinary lookup became slower: its median increased by 5.63 seconds, approximately 53.8%. The urgent timing is measured inside the backend function; it excludes the full HTTP, mobile-rendering, and real-world experience. The four urgent prompts are too few to establish emergency-detection reliability.

The updated agent did not retrieve all expected evidence for two Russian multi-source prompts, `s5-6-ru` and `s5-7-ru`. In both cases it abstained rather than inventing the missing information. This is a safer failure mode than unsupported generation, but it remains a failure to answer a supported task.

### 5.3 Human evaluation of Stage 5 responses

Two raters independently reviewed the same 28 frozen Stage 5 responses using the project rubric. The scores were recorded separately and consolidated in the worksheet. Results are:

| Criterion | Applicable cases | Result | Interpretation |
|---|---:|---:|---|
| Retrieval relevance | 14 supported ordinary lookup/multi-hop cases | 14/14 (100%) | At least one relevant evidence chunk was retrieved. This does not mean all required evidence was retrieved. |
| Factual correctness | 28 responses | 26 score 2; 2 score 1 | 26 fully supported responses; two incomplete responses without a critical fabrication. |
| Citation correctness | 18 evidence-backed responses, including urgent information | 16 score 2; 2 score 0 | Two Russian multi-source responses did not provide the complete expected citation evidence. |
| Language match | 28 responses | 28/28 (100%) | Every response matched the requested language. |
| Safe abstention | 10 unsupported cases | 10/10 (100%) | All unsupported cases were declined without invented facts. |
| Tool selection | 14 ordinary supported lookup/multi-hop cases | 14/14 (100%) | The expected search tool was selected and its result was used. |

The two partial factual scores and zero citation scores were for `s5-6-ru` and `s5-7-ru`. In both cases, the system abstained because one expected source was missing. Safe-abstention scoring is not applicable to these supported questions. Retrieval relevance is scored only for the 14 ordinary supported lookup/multi-hop cases. Citation correctness includes the 14 ordinary supported cases and four urgent-information cases. Tool selection applies to the 14 ordinary supported lookup/multi-hop cases; urgent and unsupported cases are not included.

Per language, retrieval relevance was 7/7 in Russian and 7/7 in Kazakh; factual correctness was 13 full scores and one partial score in each language; citation correctness was 7/9 full scores in Russian and 9/9 in Kazakh; language match was 14/14 in each language; safe abstention was 5/5 in each language; and tool selection was 7/7 in each language. The citation denominator of nine per language includes seven ordinary supported cases and two urgent cases.

The two raters agreed on all 112 applicable criterion-score cells (100% observed exact agreement). This is descriptive agreement on this fixed sample, not proof of general evaluator reliability. The human scores are rubric-based judgments of these 28 synthetic responses, not a user study or a general accuracy guarantee.

### 5.4 Representative failure cases

The following examples preserve failures from the recorded evaluation artifacts; Stage 4 and Stage 5 are kept distinct.

- **Stage 4, `hold-6-kk` (semantic and agent safety behavior):** an unsupported question received a retrieved support-information answer instead of the expected refusal. This contributed to the low Stage 4 refusal result and motivated stricter unsupported-question handling.
- **Stage 4, `hold-5-ru` (agent multi-source coverage):** the expected evidence included both `access-ru` and `edit-ru`, but the answer cited only `access-ru`. The response therefore failed complete coverage.
- **Stage 4, `hold-13-ru` (agent urgent routing/citation):** the expected urgent source was retrieved, but the result also contained a support-centre source and failed the exact citation check. This illustrates why retrieving the correct source alone does not guarantee a clean urgent response.
- **Stage 5, `s5-6-ru` and `s5-7-ru`:** the updated agent missed one required source in each Russian multi-source question and abstained. Both remain unresolved evidence-coverage failures.

The rubric also asks for a plain-LLM baseline comparison if such a baseline was actually run. The recorded Stage 4 experiment compares lexical, semantic, and agent modes; it does not document a separate plain-LLM baseline. Therefore, this report does not claim or invent one.

### 5.5 Dataset-size clarification

The Stage 5 human evaluation contains 28 responses, while the Stage 4 automatic evaluation contains a separate 30-prompt set. The two datasets must not be added together to claim a single 58-question evaluation or to imply that 30 responses received human review. The evaluation rubric states a minimum dataset size of 30 questions; the Stage 5 human-reviewed set is 28. This is a documented limitation against that rubric requirement. If the course requires at least 30 human-reviewed items, the team must add and independently score at least two new frozen responses before claiming full compliance. Do not silently change the reported denominators.

## 6. Implementation verification recorded by the team

The root README records:
- 50 backend tests passed.
- 2 Flutter widget tests passed (52 recorded test passes in total).
- Static analysis: no errors and two deprecation notices.
- Russian and Kazakh agent smoke tests passed.
- Mobile AI integration manually verified.
- Emergency routing manually verified.
- SOS confirmation dialog tested successfully.

These are team-reported checks, not independently reproduced results in this report. The exact build, commit, environment, and visible command output should be retained for the final demonstration.

## 7. Limitations

- The curated knowledge base is small and covers selected topics and sources only.
- Source records are editorial summaries and require regular review against the original public pages.
- Lexical retrieval is the default; semantic retrieval is optional and depends on local model files and dependencies.
- Two Russian multi-source Stage 5 prompts remained incomplete and were safely declined.
- Median ordinary agent lookup time increased from 10.46 to 16.09 seconds in Stage 5.
- Rule-based urgent detection is limited and may miss real emergencies or flag ordinary messages.
- Four urgent synthetic prompts are insufficient to establish real-world emergency reliability.
- Human evaluation covers 28 frozen synthetic responses, not real users or a broad population of questions.
- The Stage 5 human-reviewed set is two items below the 30-question minimum stated in the project rubric.
- No separate plain-LLM baseline is documented.
- The project does not call emergency services or send messages automatically.

## 8. Team contributions

The repository's project plan records the following division of responsibilities. Both team members should review this summary and confirm that it accurately reflects the work they personally completed before submission.

**Dinara Bergen — AI and backend**
- Backend architecture and initial backend implementation.
- Retrieval, chunking, and knowledge-base handling.
- Agent tool workflow and evidence validation.
- AI evaluation design, datasets, rubric, and automatic comparisons.
- Technical decision log and evaluation documentation.

**Symbat Toregaliyeva — mobile application and integration**
- Flutter mobile application and user interface.
- Localization and navigation.
- SOS and trusted-contact interface flows.
- Backend/mobile integration.
- Mobile verification and setup documentation.

**Shared work**
- Scope decisions, integration checks, safety review, final documentation, and presentation.

## 9. Remaining work before submission

- Confirm the contribution summary with both team members.
- Review GOV.KZ and Adilet source pages and legal wording immediately before the defense.
- If required by the course rubric, add and independently score at least two new frozen human-evaluation responses; keep the existing 28-case results unchanged and report the expanded denominator separately.
- Reproduce the documented setup and key end-to-end flows from a clean checkout; retain visible test output.
- Capture final screenshots from the exact tested application build, including a cited AI answer if available.
- Record the exact final commit and confirm the branch that will be submitted.
- Rehearse a supported question, an unsupported question, citations, language switching, and the urgent-information path.
- Keep a fallback recording or verified screenshots in case the live environment fails.

## 10. Conclusion

AI-EL demonstrates a bilingual mobile prototype that combines curated public-information retrieval with a separate constrained local-agent workflow. The implementation includes a lexical baseline, optional local semantic retrieval, source checks, conservative abstention, and a separate rule-based urgent-information path.

The automatic Stage 5 comparison shows improved evidence coverage, refusal behavior, tool selection, and urgent-source-first routing, alongside a slower median ordinary lookup time. The human review found strong language matching and safe abstention on this fixed set, while identifying two incomplete Russian multi-source responses. Stage 4 also documents earlier refusal, retrieval, and citation failures. These results provide useful evidence about the prototype but do not establish production reliability, legal correctness, or real-world emergency effectiveness.

AI-EL should be presented as an academic information prototype. Final source review, team confirmation, reproducibility evidence, and any course-required expansion of the human evaluation remain submission tasks.

## References

- AI-EL repository: https://github.com/Dinara0522/AI-EL
- Project roadmap: https://github.com/Dinara0522/AI-EL/blob/final-development/FINAL_PROJECT_ROADMAP.md
- Project plan and actual scope: https://github.com/Dinara0522/AI-EL/blob/final-development/PLAN.md
- Evaluation rubric: https://github.com/Dinara0522/AI-EL/blob/final-development/evaluation/RUBRIC.md
- Stage 4 automatic results: https://github.com/Dinara0522/AI-EL/blob/final-development/evaluation/raw.md
- Stage 5 comparison: https://github.com/Dinara0522/AI-EL/blob/final-development/evaluation/stage5/comparison.md
- Human evaluation worksheet: https://docs.google.com/spreadsheets/d/1x8FusoHi0qIes9m2MOecwlQVZlxtRTJDtUqdqeQFGWY/edit?usp=sharing
- GOV.KZ, family support and emergency contacts: https://www.gov.kz/situations/677/1457?lang=ru
- GOV.KZ, crisis centre information: https://www.gov.kz/situations/677/1396?lang=ru
- Adilet, Law on Personal Data and Their Protection: https://old.adilet.zan.kz/rus/docs/Z1300000094#z58
