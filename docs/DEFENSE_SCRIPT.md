# AI-EL Defense Script

**Course:** CSS4007 Artificial Intelligence  
**Project:** AI-Powered Women's Safety and Information Platform  
**Presenters:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Draft for rehearsal

> The script uses simple spoken English. Update the demo part only after checking the final integrated mobile application. Human evaluation is not complete, so do not present human accuracy scores.

---

## 1. Opening

Good afternoon. We are Dinara Bergen and Symbat Toregaliyeva. Today we are presenting our project, AI-EL.

AI-EL is a bilingual information platform focused on selected women's safety and support topics in Kazakhstan. It supports questions in Kazakh and Russian.

Our main idea is simple: users should be able to find selected public information more easily, receive an answer with its source, and see a clear refusal when the system does not have enough evidence.

## 2. Problem and project goal

Information about support services, personal data, and safety can be difficult to find. It can also be difficult to check whether an AI-generated answer is reliable.

We wanted to build a prototype that does not simply generate an answer from general model knowledge. Instead, it searches a small collection of selected public information and connects the answer to retrieved sources.

The project is an informational prototype. It does not replace emergency services or professional legal support. It also does not make emergency calls or send messages automatically.

## 3. How the system works

The project has a Flutter mobile application and a FastAPI backend.

The backend coordinates the AI and retrieval workflow. The knowledge base contains selected public information summaries, including materials from GOV.KZ and Adilet.

For semantic search, the project uses multilingual E5 embeddings. The agent workflow uses a local Qwen3 0.6B model.

When a user asks a question, the system identifies the language and checks for a direct urgent phrase. For an ordinary question, the agent uses a constrained search tool to retrieve relevant information from the approved knowledge base.

After retrieval, the system checks the evidence and the answer citations. If the evidence is not enough, it should refuse instead of making up an answer.

The urgent-information path is separate from ordinary model generation. It can show information for detected phrases, but it does not contact emergency services.

## 4. Evaluation method

We evaluated the agent using a fixed synthetic test set in Stage 5.

It contains 28 questions: 14 in Russian and 14 in Kazakh. There are 18 supported-evidence cases and 10 unsupported cases where refusal is expected. The set also includes multi-source questions and urgent prompts.

The automatic comparison checks evidence coverage, citation identifiers, refusal behavior, tool calls, urgent routing, and execution time.

These tests measure system behavior on this specific test set. They do not prove factual accuracy for every user question. They also do not replace human evaluation.

## 5. Main results

After the Stage 5 changes, complete evidence coverage increased from 10 out of 18 cases, or 55.6 percent, to 16 out of 18 cases, or 88.9 percent.

Correct refusal increased from 3 out of 10 unsupported cases to all 10 cases.

Expected tool calls increased from 12 out of 14 to 14 out of 14. The urgent source was first in 4 out of 4 urgent cases, compared with 2 out of 4 before.

There was also a negative result. Median ordinary lookup time increased from 10.46 seconds to 16.09 seconds. This means the improved checks came with a latency cost in this comparison.

For urgent cases, the median backend function time decreased from about 6.16 seconds to about 0.0016 seconds. This is only an internal function measurement. It does not include the full request, network, or mobile application time. There were only four synthetic urgent cases, so we cannot use this result to claim reliable real-world emergency detection.

## 6. Limitations

Our knowledge base is still small and covers selected topics only. Some multi-source questions, especially in Russian, were not fully answered.

The urgent phrase rules are limited. They can miss a real situation or incorrectly classify a normal message.

The automatic evaluation uses synthetic questions. Human evaluation has not been completed yet. The team prepared a worksheet with 28 responses and a rubric for two independent raters. We will report human results only after both raters finish and disagreements are reviewed.

The final integrated mobile application also needs a final team verification before we make claims about all user flows.

## 7. Demonstration

**Use this section only with the verified final build. Do not claim a feature works if it has not been tested on the demonstration device.**

For the demonstration, we plan to show:

1. A supported question in one of the supported languages.
2. The answer and its source reference.
3. An unsupported question where the assistant refuses.
4. A question in the other supported language.
5. The emergency-information screen or response, while explaining that it does not send a call or message.

If a live demo is not stable, show verified screenshots or a short recorded walkthrough instead. Do not improvise by claiming that an unverified feature works.

## 8. Closing

To conclude, AI-EL demonstrates a retrieval-based bilingual assistant for selected public safety information.

The Stage 5 results show improvements in evidence coverage, refusal behavior, expected tool use, and urgent source routing. They also show that ordinary lookup became slower.

We consider this project an academic prototype, not a production emergency service. The next important steps are to verify the final integrated application, complete the two-rater human evaluation, and review the information sources.

Thank you for your attention. We are ready for your questions.

---

## Quick answers to likely questions

### Why did you use retrieval instead of only a language model?

Retrieval helps connect an answer to selected information sources. It also gives the system a reason to refuse when the knowledge base does not contain enough evidence.

### What is the role of E5?

E5 converts text into multilingual embeddings. The retrieval component uses these embeddings to find semantically relevant information.

### What is the role of Qwen3 0.6B?

It is the local language model used in the agent workflow. It works with the constrained search tool and the backend checks.

### Does the application call emergency services?

No. It can show emergency information for detected urgent phrases, but it does not make calls or send messages automatically.

### Does 100% refusal mean the system is 100% accurate?

No. It means that all 10 unsupported cases in this specific synthetic test set were refused in the after run. It is not a general accuracy score.

### Why did ordinary lookup become slower?

The measured median increased from 10.46 to 16.09 seconds. The comparison shows the regression, but it does not by itself isolate one cause. We should not claim a specific cause without a separate profiling experiment.

### Is the project ready for real-world use?

No. It is an academic prototype. The knowledge base is limited, emergency phrase detection is not comprehensive, and human evaluation and final integrated testing are still pending.

### Has human evaluation been completed?

Not yet. The worksheet and rubric are prepared. Two raters must score the responses independently before we report human evaluation results.
