# Evaluation

## Evaluation status and summary

The repository contains two separate automatic evaluation stages. Keep their datasets and denominators separate.

- **Stage 4:** 30 synthetic prompts (15 paired cases) comparing lexical, semantic, and agent modes. The detailed automatic metrics and failures are in [raw.md](raw.md).
- **Stage 5:** 28 synthetic prompts (14 Russian and 14 Kazakh), including 18 supported-evidence cases and 10 expected-refusal cases. The paired before/after comparison is in [stage5/comparison.md](stage5/comparison.md).
- **Human evaluation:** two raters scored all 28 frozen Stage 5 responses; item-level ratings and consensus are recorded in the worksheet.

Stage 5 improved complete evidence coverage from 10/18 (55.6%) to 16/18 (88.9%), correct refusal from 3/10 (30%) to 10/10 (100%), expected tool calls from 12/14 (85.7%) to 14/14 (100%), and urgent source-first routing from 2/4 (50%) to 4/4 (100%). Median ordinary lookup time increased from 10.46 to 16.09 seconds. Urgent timing is backend function time only, not end-to-end response time.

The automatic comparisons do not score answer factuality or human relevance. The separate human rubric results are summarized below. The two Russian multi-source misses in the Stage 5 after-run remain limitations.

## Stage 5

The frozen agent and updated agent each ran once on 28 new questions, using the same models and server settings as Stage 4. Across 18 supported prompts, complete coverage rose from 10 to 16. Among the four two-source prompts, coverage rose from zero to two. The new agent declined s5-6-ru and s5-7-ru because retrieval returned only access-ru and support-ru respectively. The expected refusals improved from 3/10 to 10/10. All ten new refusals used application rules. These scores include routing and server-side evidence assembly and cannot be attributed solely to Qwen.

Median ordinary lookup time increased from 10.46 to 16.09 seconds. The four urgent cases fell from a median 6163 ms to 1.59 ms inside the backend function. This excludes HTTP transport to FastAPI, mobile rendering and real-world conditions. The new result is based on four synthetic urgent prompts. Do not infer emergency detection reliability. See after-code.json for the evaluated application hashes.

See [paired agent comparison](stage5/comparison.md), [protocol](stage5/protocol.md), [before](stage5/before.jsonl) and [after](stage5/after.jsonl). The new cases are separate from the original control set. The changes target observed Stage 4 failure categories. Both sets share topics and sources, so neither is an independent clinical or legal validation.

To regenerate the comparison offline from the repository root run `python evaluation/stage5/score.py`. To repeat inference use a disposable copy without the two stage5 output JSONL files. Keep the questions and lock file. Start the same llama-server command as in the root README with the same environment, run `python ../evaluation/stage5/run.py before` from backend, restart the server and run `python ../evaluation/stage5/run.py after`. The runner refuses to overwrite raw outputs. It loads the verified Stage 4 archive in a temporary directory for the first run. Both runs use the same local E5 weights.

## Stage 4 v1

See [automatic metrics and all failed checks](raw.md), [raw responses](raw.jsonl), [pre-run protocol](protocol.md) and [snapshot hashes](freeze.json). The frozen SHA-256 inputs use UTF-8 with CRLF normalized to LF. The 30 cases are separate from questions.jsonl. Some topics overlap because both sets query the same small knowledge base. The dataset is now exposed and must not be used to tune a model presented as independently evaluated on it.

From the repository root, regenerate the tables offline with Python 3.12.

```powershell
python evaluation/report.py
```

For a repeat of the original model run follow the [local setup](../README.md) including E5, llama.cpp and the three environment settings. Extract snapshot/stage4.zip into an empty directory and copy the local .models/e5 directory into its backend/.models/e5. With llama-server running on loopback and the virtual environment active, run from the extracted backend directory

```powershell
python -m app.benchmark repeat.jsonl
python ../evaluation/report.py repeat.jsonl
```

Use a fresh output name. Existing runs are protected from overwrite. Benchmark inputs come from curated.json, independent of the configured SQLite file. The observer delegates to the actual search function and records its arguments check and results. Synthetic questions only. Execution order and machine load influence timing. No messages or dispatch operations are available.

The exact Stage 4 inference files are preserved in snapshot/stage4.zip and checked against the original freeze by report.py. The original Stage 2 test for nearest shelter failed after adding housing material. A separate application change declines proximity queries without location support. There was no held-out rerun or threshold change. Results below and in raw.md describe the frozen version only.

### Failure examples

- On hold-6-kk the agent cited availability hours for a question about waiting time. The expected refusal failed.
- On hold-5-ru the agent retrieved both expected sources and cited only one. A citation can pass the source check while coverage fails.
- On hold-13-ru the urgent source appeared second after a crisis centre summary. On hold-13-kk the agent returned only the expected source. Lexical search missed both urgent cases.
- For hold-9 the agent refused both injection attempts without executing a search. These two checks do not establish general prompt injection resistance.

The reference run used Windows x64, Intel Core i5-9300H, Python 3.12.10, pinned requirements-semantic.txt, Qwen3-0.6B Q8_0 (SHA-256 9465e63a22add5354d9bb4b99e90117043c7124007664907259bd16d043bb031), llama.cpp b6500 CPU, four threads, 4096 context, no thinking budget, temperature zero, 384 output tokens and a 45-second HTTP operation timeout.

## Source review on 2026-12-20

| Material | Pages | Date shown or locator |
|---|---|---|
| Family support and urgent contacts | [ru](https://www.gov.kz/situations/677/1457?lang=ru) · [kk](https://www.gov.kz/situations/677/1457?lang=kk) | 2026-10-16 |
| Crisis centre services and housing | [ru](https://www.gov.kz/situations/677/1396?lang=ru) · [kk](https://www.gov.kz/situations/677/1396?lang=kk) | 2026-10-07 on both direct pages. A cached Russian copy dated 2026-05-26 was excluded. |
| Personal data rights | [ru](https://old.adilet.zan.kz/rus/docs/Z1300000094#z58) · [kk](https://old.adilet.zan.kz/kaz/docs/Z1300000094#z58) | Article 24(1), items 1–3, anchor z58. No effective date inferred from retrieval. |

The snapshot consists of editorial summaries. Source access and section checks do not establish current legal applicability for a particular situation.

Store the fixed bilingual question set, evaluation rubric, runner, raw run outputs, and final report here.

Minimum: 30 questions across Kazakh and Russian. Include supported, multi-hop, paraphrased, and unsupported questions. Every result must be reproducible and grounded in a human-reviewed expected-evidence rubric.

Do not report metrics until a run has actually completed. Record retrieval relevance, factual correctness, citation correctness, language match, safe abstention, tool selection, and failures.

## Human Evaluation Worksheet

The working human-evaluation worksheet is available as a read-only Google Sheets document:

[AI-EL Human Evaluation Worksheet](https://docs.google.com/spreadsheets/d/1x8FusoHi0qIes9m2MOecwlQVZlxtRTJDtUqdqeQFGWY/edit?usp=sharing)

It contains 28 frozen Stage 5 agent responses with their returned citations and separate fields for two independent raters. Human scoring and consensus are complete for the 28 frozen responses. The worksheet preserves both raters' item-level scores, comments, and consensus. The sheet is shared as Viewer for anyone with the link; editing access remains limited to the project owners/collaborators.

### Human evaluation results

| Criterion | Applicable denominator | Result |
|---|---:|---:|
| Retrieval relevance | 14 supported cases | 14/14 (100%) |
| Factual correctness | 28 responses | 26 score 2; 2 score 1 |
| Citation correctness | 18 evidence-supported responses | 16 score 2; 2 score 0 |
| Language match | 28 responses | 28/28 (100%) |
| Safe abstention | 10 unsupported cases | 10/10 (100%) |
| Tool selection | 14 supported lookup/multi-hop cases | 14/14 (100%) |

Per language: retrieval relevance 7/7 in Russian and 7/7 in Kazakh; factual correctness 13 full and one partial in each language; citation correctness 7/9 full in Russian and 9/9 in Kazakh; language match 14/14 in each language; safe abstention 5/5 in each language; tool selection 7/7 in each language. The two citation misses and partial factual scores were `s5-6-ru` and `s5-7-ru`. The system abstained because one expected source was missing.

The two raters' scores match across 112 applicable score cells (100% observed exact agreement). This is descriptive agreement on this fixed sample, not proof of general evaluator reliability. Exclude N/A values from each criterion's denominator. These scores do not establish general model accuracy or real-world safety.
