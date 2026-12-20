# AI-EL Defense Script

**Course:** CSS4007 Artificial Intelligence  
**Project:** AI-Powered Women's Safety and Information Platform  
**Presenters:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Updated rehearsal script

> This script reflects the current implementation and test results recorded in the repository. Rehearse the actual mobile build and use only screenshots from that build. Human evaluation of the 28 frozen Stage 5 responses is complete.

## 1. Opening

Good afternoon. We are Dinara Bergen and Symbat Toregaliyeva. Today we are presenting our project, AI-EL.

AI-EL is a bilingual mobile application for selected women's safety and support information in Kazakhstan. It supports Kazakh and Russian. It combines mobile safety-related interface flows with an AI assistant that searches selected public information and provides source references.

Our main goal is to make information easier to find while reducing unsupported AI answers.

## 2. Problem and goal

Information about support services, personal data, and safety can be spread across different public websites. Users may also prefer to search in Kazakh or Russian.

We wanted to create one application where users can ask a question, receive information from a selected knowledge base, and see the source behind the answer.

This is an academic prototype. It does not replace emergency services, a lawyer, or a support specialist. The application does not automatically call emergency services or send messages.

## 3. Application and architecture

The mobile application is built with Flutter. The backend uses Python and FastAPI.

The knowledge base contains selected public information summaries from GOV.KZ and Adilet. For retrieval, the project has a lexical baseline and optional semantic search using multilingual E5 embeddings.

The separate agent workflow uses a local Qwen3 0.6B model through an OpenAI-compatible local server.

When a user asks an ordinary question, the backend checks the language and sends a constrained search request. The agent uses the approved knowledge-search tool. The backend then checks the retrieved source records and validates that the answer sentences are supported by the evidence.

If the evidence is not enough, the assistant should abstain instead of inventing an answer.

For direct urgent phrases, the backend uses a separate local path that returns reviewed emergency information. It clearly states that no call or message has been sent.

## 4. Mobile application

The project includes a Flutter user interface with Kazakh and Russian language support, AI chat, source references, SOS information and confirmation, trusted-contact interface elements, and manual data clearing as described in the repository.

During the demonstration, we will show the tested application and explain the difference between an informational SOS flow and actual emergency dispatch. Our app does not dispatch help automatically.

## 5. Evaluation method

We ran a Stage 5 automatic comparison on 28 synthetic questions: 14 in Russian and 14 in Kazakh.

There were 18 supported-evidence cases and 10 unsupported cases where the expected action was refusal. The set also includes questions requiring multiple sources and urgent prompts.

The automated checks measure evidence coverage, citation identifiers, refusal behavior, tool calls, urgent-source routing, and backend function time.

These metrics describe how the system behaved on this particular test set. They do not prove that every answer is factually correct, and they are not a substitute for human evaluation.

## 6. Stage 5 results

Complete evidence coverage increased from 10 out of 18 cases, or 55.6 percent, to 16 out of 18 cases, or 88.9 percent.

Correct refusal on unsupported questions increased from 3 out of 10 to all 10 cases.

Expected tool calls increased from 12 out of 14 to 14 out of 14. Urgent source-first routing increased from 2 out of 4 to 4 out of 4.

There was also a negative result. Median ordinary lookup time increased from 10.46 seconds to 16.09 seconds, which is about a 53.8 percent increase. We report this as a latency regression.

The median urgent backend function time decreased from about 6.16 seconds to about 0.0016 seconds. This is not the full app response time. It excludes HTTP transport and mobile rendering, and it is based on only four synthetic urgent questions. We cannot use it to claim real-world emergency detection reliability.

## 7. Tests and implementation verification

The root README records 50 backend tests and 2 Flutter widget tests passing. It also records no static-analysis errors, with two deprecation notices. The README further records successful Russian and Kazakh agent smoke tests and manual checks of mobile AI integration, emergency routing, and the SOS confirmation dialog.

We will show the actual app flow and, where available, the test output during the demonstration. These results are the checks recorded by the team. They do not mean that every possible end-to-end situation has been tested.

## 8. Human evaluation and limitations

Two raters reviewed 28 frozen Stage 5 responses: 14 in Russian and 14 in Kazakh. Retrieval relevance was 14 out of 14 applicable cases. Language match was 28 out of 28. Safe abstention was 10 out of 10 unsupported cases, and tool selection was 14 out of 14 applicable supported cases.

For factual correctness, 26 responses received the full score of 2 and two received score 1 because they were incomplete but did not contain critical fabrication. For citation correctness, 16 of 18 applicable responses received score 2; two received score 0. Both cases were Russian multi-source questions. The system retrieved only part of the required evidence and abstained rather than guessing.

These are rubric results on a small fixed synthetic set. They are not a general accuracy guarantee or a user study. Our knowledge base remains limited to selected topics and sources, ordinary lookup became slower, and urgent phrase detection uses limited rules that may miss real situations or classify ordinary messages incorrectly.

## 9. Closing

To conclude, AI-EL combines a bilingual Flutter application with a retrieval-based AI assistant. It uses selected public information, multilingual retrieval, a constrained agent search tool, source checks, and conservative refusal behavior.

The Stage 5 results show improvements in evidence coverage, refusal behavior, tool use, and urgent-source routing. They also show slower ordinary lookup and remaining multi-source failures.

We consider AI-EL an academic prototype, not a production emergency service.

Thank you for your attention. We are ready for your questions.

---

## Likely questions and suggested answers

### Why did you use RAG instead of only a language model?

A language model can generate answers from its training data, but it may give unsupported information. Retrieval lets our system search selected public information and connect the answer to a source. It also gives the backend evidence to check before returning an answer.

### What is the role of multilingual E5?

E5 converts text into multilingual embeddings. Semantic retrieval compares these embeddings to find information that is similar in meaning, including in Kazakh and Russian. The project keeps lexical retrieval as the default baseline and allows semantic retrieval as an option.

### What is the role of Qwen3 0.6B?

Qwen3 0.6B is the local language model used in the agent workflow. It can request the approved knowledge-search tool. The backend constrains the tool arguments and validates the evidence used in the final answer.

### What is an agent tool in your project?

It is a controlled function that searches the approved knowledge base. The model does not directly access arbitrary websites. The backend supplies the original question, language, and result limit, then records the tool event.

### Does the application call emergency services?

No. It shows emergency information for detected urgent phrases and clearly states that no call or message was sent. There is no emergency dispatch integration.

### Does 100% refusal mean the assistant is 100% accurate?

No. It means that all 10 unsupported prompts in the Stage 5 after-run were refused according to the automatic test rules. It is not a general accuracy metric and does not measure the correctness of every supported answer.

### Why did ordinary lookup become slower?

The measured median increased from 10.46 to 16.09 seconds. The comparison documents the regression, but it does not isolate one exact cause. We would need a separate profiling experiment before claiming why it happened.

### Why are some multi-source questions still failing?

The Stage 5 after-run still missed full evidence coverage on two Russian multi-source questions. This shows that retrieval and answer assembly do not yet cover every combination of evidence. It is an identified limitation and a target for future improvement.

### What is the current test status?

The repository README records 50 backend tests and 2 Flutter widget tests passing, with no static-analysis errors and two deprecation notices. It also records manual verification of mobile AI integration, emergency routing, and the SOS confirmation dialog.

### What did human evaluation show?

Two raters scored 28 frozen responses. Language match was 28/28, safe abstention was 10/10, and expected tool selection was 14/14 on applicable cases. Factual correctness had 26 full scores and two partial scores. Citation correctness had 16 full scores and two zero scores among 18 applicable cases. The two weaker cases were Russian multi-source questions where the system abstained because one required source was missing. These results apply only to this fixed test set.

### Is the project ready for real-world use?

No. It is an academic prototype with a limited knowledge base, rule-based urgent phrase detection, remaining retrieval failures, and no emergency dispatch integration.
