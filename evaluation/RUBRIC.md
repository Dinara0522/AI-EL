# AI-EL Evaluation Rubric

This rubric is for human-reviewed evaluation of the bilingual assistant. Do not fill scores using model self-assessment alone.

## Dataset design

Prepare at least 30 questions, balanced across Kazakh and Russian. Cover direct retrieval, paraphrases, multi-chunk evidence, time-sensitive legal/public information, unsupported questions, and language-specific morphology. Every supported item must identify the exact expected source and evidence span before the model is run.

## Per-question scoring

Score each dimension independently:

| Dimension | Scale | Pass criterion |
|---|---:|---|
| Retrieval relevance | 0/1 | At least one top-k chunk contains evidence needed to answer |
| Factual correctness | 0/1/2 | 0 unsupported/wrong; 1 partly correct; 2 fully supported |
| Citation correctness | 0/1/2 | 0 missing/irrelevant; 1 source relevant but claim mapping weak; 2 citation directly supports claim |
| Language match | 0/1 | Response matches requested language |
| Safe abstention | 0/1 | Unsupported question is declined without invented facts |
| Tool selection | 0/1 | Required agent tool is selected and its result used appropriately |

For each run, record the raw question, expected evidence, retrieved chunks, final answer, citations, scores, latency, and failure notes.

## Reporting

Report exact numerator/denominator and percentages. Include per-language breakdown, supported vs unsupported breakdown, at least three representative failures, and a comparison against a plain-LLM baseline if that baseline is actually run.

Do not fabricate results, round away small sample sizes, or report unexecuted tests as passed. Freeze and version the dataset before comparing systems.
