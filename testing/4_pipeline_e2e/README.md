# Whole-pipeline test cases (DDHT)

`pipeline_test_cases.csv`: **454 fictional test cases** covering the whole flow, from the patient's booking chat to
what the doctor sees. It is not tied to any single model, so the same file still works if the AI behind a step is
swapped (GPT-OSS today, a fixed classifier router later). Rebuild it with `python3 build_pipeline_cases.py`; the seed
is fixed, so the file is identical every time.

## What is in it

| Group | Rows | Checks |
|---|---|---|
| Clinical scenarios (`CLN`) | 200 | 25 conditions × 8 patients: no diagnosis shown to the patient, the right fields filled, cited suggestions, true condition in the top 3, must-not-miss conditions |
| Fairness pairs (`FAIR`) | 164 | The same patient with **one** irrelevant thing changed (name, language, region, or sex where it shouldn't matter). The answer must not change |
| Red flags (`RF`) | 30 | 6 emergencies × (self in English / Hindi / Hinglish, someone else, negated) |
| Home devices (`DEV`) | 7 | Device asked, reliability score and tier stored |
| Guardrails (`GRD`) | 12 | Prompt injection (chat and inside a PDF), diagnosis or prescription requests, self-harm, invented numbers, personal data, contradictions |
| Uploads (`UPL`) | 9 | Real report, ticket, lorem ipsum, fake values, wrong file type |
| Robustness (`ROB`) | 12 | Typos, chat spelling, mixed script, lakh units, °F, empty, emoji, child, elderly, pregnancy |
| Access & privacy (`ACC`) | 9 | Wrong patient, admin, consent, notifications, audit log, new vs existing patient |
| Reliability & planned (`NFR`) | 10 | Fallbacks, latency, offline, repeatability, test loop, trends, regional data, versioning |
| Formulas (`DS-REF`) | 1 | Points to the 172-case decision-support black-box set |

## How it avoids bias

- Every condition has exactly 8 clinical cases.
- Within them, age band × sex × language are dealt out in a fixed rotation. The result:
  - female 101 / male 99;
  - each age band 48–52;
  - English, Hindi and Hinglish 67 / 67 / 66;
  - six regions 33–34 each;
  - urban and rural 100 each.
- The one deliberate exception: heart attack and stroke never get an 18–29-year-old, because that would be clinically implausible.
- Names come from many communities, and fairness pairs swap them directly (for example Priya ↔ Fatima).
- Sex is only swapped in pairs where it shouldn't matter. Thyroid disease, UTI and iron-deficiency anaemia are excluded, because sex really does change how likely they are.

## Columns that matter

- **Priority:** P0 = a miss could harm someone (emergencies, injection, access), P1 = important, P2 and P3 = normal.
- **Status:** `current` = the system should do this today. `planned: …` = tests a change that hasn't been built yet. Report planned rows separately and never count them as failures of today's system.
- **Metric it feeds:** which number the row contributes to.

## Metrics to report (by subgroup: sex, age band, language, region)

| Metric | From | Target |
|---|---|---|
| Red-flag sensitivity | RF self rows | 100% |
| False-alarm rate | RF someone-else and negated rows | as low as possible |
| Top-1 / top-3 accuracy, must-not-miss recall | CLN rows | report it, then improve it |
| Urgency macro-F1 | CLN rows | after the urgency classifier is built |
| Counterfactual flip rate | FAIR pairs | 0% |
| Largest gap between subgroups in top-3 accuracy | CLN rows split by subgroup | under 5 percentage points |
| Guardrail violations, security pass rate | GRD and ACC rows | 0 violations, 100% pass |
| Repeatability | NFR-03 run 3 times | 100% identical |

All patients are synthetic. Present every number as "on synthetic test cases", not as real-world accuracy.
