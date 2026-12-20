# AI-EL Final Presentation

**Course:** CSS4007 Artificial Intelligence  
**Project:** AI-Powered Women's Safety and Information Platform  
**Team:** Dinara Bergen and Symbat Toregaliyeva  
**Status:** Presentation draft for team review

> This deck is a slide-by-slide content plan. Add final mobile screenshots only after the team verifies the integrated application. Human evaluation is still pending.

---

## Slide 1. AI-EL

**AI-Powered Women's Safety and Information Platform**

- Bilingual information assistant for Kazakhstan
- Kazakh and Russian
- Source-grounded answers with a safe refusal option

**Presented by:** Dinara Bergen and Symbat Toregaliyeva  
**Course:** CSS4007 Artificial Intelligence

*Speaker note:* Hello. Today we are presenting AI-EL, our academic prototype for helping users find selected safety and support information in Kazakh and Russian.

---

## Slide 2. Problem and motivation

- Important safety and support information can be difficult to find quickly.
- Users may prefer to search in Kazakh or Russian.
- An AI answer without a reliable source can be misleading, especially for sensitive topics.

**Our focus:** make selected public information easier to find and show where each answer comes from.

*Speaker note:* We focused on information access. We did not try to replace emergency services, lawyers, or professional support workers.

---

## Slide 3. Project goal and scope

**Goal:** build a bilingual mobile prototype connected to an AI assistant that searches a curated collection of public information.

The prototype is designed to:
- answer questions covered by the knowledge base;
- provide source references;
- handle Kazakh and Russian questions;
- refuse when the available evidence is not enough;
- show emergency information for detected urgent phrases.

**Out of scope:** automatic emergency calls, automatic messages, and professional legal advice.

*Speaker note:* The system is informational. It does not contact emergency services on the user's behalf.

---

## Slide 4. System architecture

| Part | Responsibility |
|---|---|
| Flutter application | Mobile user interface |
| FastAPI backend | Request handling and AI/retrieval coordination |
| Curated knowledge base | Selected public information summaries and source metadata |
| Multilingual E5 | Semantic retrieval |
| Qwen3 0.6B | Local language model used in the agent workflow |
| Search tool and safety checks | Evidence retrieval, citation checks, and refusal rules |

**Answer flow:** question → language and urgency checks → knowledge search → evidence checks → cited answer or refusal.

*Speaker note:* The language model is not expected to answer from memory alone. It uses a constrained search tool, and the backend applies additional checks to the result.

---

## Slide 5. Data and safety approach

- The knowledge base contains selected summaries from public GOV.KZ and Adilet materials.
- The search is limited to the approved knowledge collection.
- Answers are expected to include references to retrieved sources.
- If evidence is insufficient, the system should refuse instead of inventing details.
- The urgent-information path is separate from ordinary answer generation.

**Important limitation:** source summaries and legal information must be reviewed for freshness. This prototype is not a legal authority or emergency dispatch service.

*Speaker note:* We use public information and synthetic test questions. We do not claim that the current collection covers every possible situation.

---

## Slide 6. Evaluation design

**Stage 5 automatic comparison**
- 28 synthetic questions: 14 Russian and 14 Kazakh.
- 18 supported-evidence cases.
- 10 unsupported cases where refusal was expected.
- Includes ordinary lookups, multi-source questions, and urgent cases.

The automated checks measure:
- complete evidence coverage and citation IDs;
- expected refusal behavior;
- expected tool invocation;
- urgent source routing;
- function execution time.

*Speaker note:* These are engineering checks on a fixed test set. They are not a human assessment of factual accuracy or user experience.

---

## Slide 7. Stage 5 results

| Metric | Before | After |
|---|---:|---:|
| Complete evidence coverage | 10/18 (55.6%) | 16/18 (88.9%) |
| Correct refusal | 3/10 (30%) | 10/10 (100%) |
| Expected tool calls | 12/14 (85.7%) | 14/14 (100%) |
| Urgent source first | 2/4 (50%) | 4/4 (100%) |
| Median ordinary lookup time | 10.46 s | 16.09 s |

**What changed**
- Evidence coverage improved by 33.3 percentage points.
- All 10 unsupported cases were refused in the after run.
- Ordinary lookup became slower by about 54%.

*Speaker note:* The results show a trade-off. Evidence coverage and refusal checks improved, but ordinary questions took longer. We should not hide this latency regression.

---

## Slide 8. Urgent path and interpretation

- Urgent source-first routing: 2/4 before, 4/4 after.
- Median urgent backend function time: 6.16 s before, about 0.0016 s after.
- This timing is measured inside a backend function.
- It does not include HTTP transport, mobile rendering, or real-world conditions.
- The urgent test set contains only four synthetic prompts.

**Interpretation:** this is a promising routing test, not proof of real-world emergency detection reliability.

*Speaker note:* We are careful about this metric. It does not mean that a user will receive help in 1.6 milliseconds, and the app does not send an emergency call.

---

## Slide 9. Limitations and next steps

**Current limitations**
- Small curated knowledge base.
- Some Russian multi-source questions remain incomplete.
- Ordinary lookup latency increased in Stage 5.
- Emergency phrase rules can miss situations or classify messages incorrectly.
- Human evaluation and final integrated app verification are pending.

**Next steps**
1. Freeze and verify the integrated mobile/backend version.
2. Complete independent two-rater human evaluation.
3. Review source freshness and failed multi-source cases.
4. Run final end-to-end checks and update the report.

*Speaker note:* We will only add human scores after both raters complete the rubric independently and disagreements are reviewed.

---

## Slide 10. Conclusion

- AI-EL demonstrates a bilingual retrieval-based assistant for selected public safety information.
- It connects answers to retrieved sources and supports refusal when evidence is missing.
- Stage 5 improved evidence coverage, refusal behavior, tool use, and urgent routing.
- The same comparison showed slower ordinary lookup time.
- The project remains an academic prototype with important validation work still pending.

**Thank you. We are ready for your questions.**

---

## Repository references

- [Final report draft](FINAL_REPORT_DRAFT.md)
- [Evaluation overview](../evaluation/README.md)
- [Stage 5 paired comparison](../evaluation/stage5/comparison.md)
- [Human evaluation rubric](../evaluation/RUBRIC.md)
- [Human evaluation worksheet](https://docs.google.com/spreadsheets/d/1x8FusoHi0qIes9m2MOecwlQVZlxtRTJDtUqdqeQFGWY/edit?usp=sharing)
