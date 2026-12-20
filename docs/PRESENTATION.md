# AI-EL Final Presentation

**Course:** CSS4007 Artificial Intelligence  
**Project:** AI-Powered Women's Safety and Information Platform  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Updated slide content for final slide design

> The root README records final mobile integration and selected test checks. Use screenshots captured from the exact build used in the live demonstration. Human evaluation of the 28 frozen Stage 5 responses is complete.

---

## Slide 1. AI-EL

**AI-Powered Women's Safety and Information Platform**

- Bilingual mobile application for Kazakhstan
- Kazakh and Russian
- AI information assistant with source references

**Dinara Bergen and Symbat Toregaliyeva**  
CSS4007 Artificial Intelligence

*Speaker note:* Hello. We are presenting AI-EL, a bilingual mobile prototype that helps users search selected safety and support information in Kazakh and Russian.

## Slide 2. Problem and motivation

- Important safety and support information is spread across public sources.
- Users may need information in Kazakh or Russian.
- Unsupported AI answers can be misleading in sensitive situations.

**Our goal:** make selected public information easier to search and show the source behind an answer.

*Speaker note:* We focus on access to information. The application does not replace emergency services or professional legal support.

## Slide 3. What we built

- Flutter mobile application.
- FastAPI backend.
- Bilingual AI chat.
- Curated public information from GOV.KZ and Adilet.
- Source references and evidence-based refusal.
- SOS and trusted-contact interface flows.

**Scope boundary:** the application does not automatically call emergency services or send emergency messages.

*Speaker note:* Our application combines mobile safety-related flows with a retrieval-based AI assistant. We describe only the functions included in the current repository and verified by the team.

## Slide 4. Architecture

| Component | Purpose |
|---|---|
| Flutter | Mobile interface |
| FastAPI | Backend API and orchestration |
| Curated knowledge base | Bilingual public information summaries |
| Lexical retrieval | Default retrieval baseline |
| Multilingual E5 | Optional local semantic search |
| Qwen3 0.6B | Local model in the agent workflow |
| Search tool | Constrained retrieval from approved records |
| Evidence checks | Validate cited records and answer sentences |

**Flow:** User question → language and urgent-phrase checks → retrieval/tool use → evidence validation → cited response or abstention.

*Speaker note:* The language model does not have free control over the search arguments. The backend binds the original question, language, and result limit.

## Slide 5. Safety and source handling

- The knowledge base contains selected GOV.KZ and Adilet summaries.
- The agent searches only the approved collection.
- Answer sentences must match retrieved evidence.
- Unsupported questions should receive an abstention.
- Urgent phrases use a separate local information path.

**The app provides information only. It does not dispatch help or send messages automatically.**

*Speaker note:* The urgent path returns a reviewed source summary and clearly states that no call or message has been sent.

## Slide 6. Evaluation design

**Stage 5 automatic comparison**
- 28 synthetic questions.
- 14 Russian and 14 Kazakh.
- 18 supported-evidence cases.
- 10 unsupported cases where refusal was expected.
- Includes multi-source and urgent cases.

Checks:
- Complete evidence coverage.
- Citation IDs.
- Expected refusal.
- Expected tool invocation.
- Urgent-source-first routing.
- Backend function timing.

*Speaker note:* These are automated checks on a fixed synthetic dataset. They are not human scores for factual accuracy or user experience.

## Slide 7. Stage 5 results

| Metric | Before | After |
|---|---:|---:|
| Complete evidence coverage | 10/18 (55.6%) | 16/18 (88.9%) |
| Correct refusal | 3/10 (30%) | 10/10 (100%) |
| Expected tool calls | 12/14 (85.7%) | 14/14 (100%) |
| Urgent source first | 2/4 (50%) | 4/4 (100%) |
| Median ordinary lookup | 10.46 s | 16.09 s |

**Main result:** evidence coverage improved by 33.3 percentage points, but ordinary lookup became about 53.8% slower.

*Speaker note:* We present both the improvements and the latency regression. We do not hide the negative result.

## Slide 8. Mobile implementation and verification

The repository README records:
- 50 backend tests passed.
- 2 Flutter widget tests passed.
- Static analysis: no errors, two deprecation notices.
- Russian and Kazakh agent smoke tests passed.
- Mobile AI integration manually verified.
- Emergency routing manually verified.
- SOS confirmation dialog tested successfully.

**Visual evidence to add:** insert one screenshot of the home screen, one Kazakh/Russian chat answer with its source reference, and one SOS confirmation screen from the exact tested build.

*Speaker note:* These are the verification results recorded by our team in the repository. We will show the application running and the relevant test output during the demonstration.

## Slide 9. Human evaluation results

Two raters reviewed 28 frozen responses (14 Russian, 14 Kazakh).

| Criterion | Result |
|---|---:|
| Retrieval relevance | 14/14 (100%) |
| Factual correctness | 26 score 2; 2 score 1 |
| Citation correctness | 16/18 score 2; 2 score 0 |
| Language match | 28/28 (100%) |
| Safe abstention | 10/10 (100%) |
| Tool selection | 14/14 (100%) |

The two partial factual scores and citation misses were the Russian multi-source cases `s5-6-ru` and `s5-7-ru`. The system abstained instead of guessing when one required source was missing.

*Speaker note:* These are rubric scores on 28 fixed synthetic responses, not a general accuracy percentage or a user study. N/A cases are excluded from each criterion's denominator.

## Slide 10. Remaining limitations and final checks

- The curated knowledge base covers selected topics only.
- Two Russian multi-source responses remained incomplete and correctly abstained.
- Median ordinary lookup increased to 16.09 seconds.
- Urgent phrase detection is rule-based and can miss real situations.
- The urgent function timing is not the full app response time.
- Final source freshness review, clean-checkout verification, screenshots, and live-demo rehearsal remain.

*Speaker note:* Human scoring is complete for this fixed set. It does not prove broad reliability. Stage 5 had only four urgent synthetic prompts, so a 4/4 routing result is not proof of real-world emergency detection.

## Slide 11. Conclusion

- AI-EL combines a bilingual mobile application with a retrieval-based AI assistant.
- It uses curated information, constrained tool use, citations, and refusal behavior.
- Stage 5 improved evidence coverage, refusals, tool calls, and urgent-source routing.
- Ordinary lookup became slower, and some multi-source failures remain.
- AI-EL is an academic prototype, not a production emergency service.

**Thank you. We are ready for your questions.**

---

## References

- [Project report](FINAL_REPORT_DRAFT.md)
- [Repository README](../README.md)
- [Evaluation overview](../evaluation/README.md)
- [Stage 5 comparison](../evaluation/stage5/comparison.md)
- [Stage 4 evaluation](../evaluation/raw.md)
- [Human evaluation rubric](../evaluation/RUBRIC.md)
- [Human evaluation worksheet](https://docs.google.com/spreadsheets/d/1x8FusoHi0qIes9m2MOecwlQVZlxtRTJDtUqdqeQFGWY/edit?usp=sharing)
