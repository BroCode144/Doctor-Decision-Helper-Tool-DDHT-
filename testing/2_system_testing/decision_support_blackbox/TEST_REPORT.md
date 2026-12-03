# Decision Support testing report

Run on 2 December 2026 against the test database (`ddht_test`). All patients are fictional. This report has two parts
that answer different questions. Keep them separate when quoting numbers.

| Part | Question | Metric |
|---|---|---|
| 1. Black-box correctness | Does the app calculate correctly? | Pass rate against an answer key built from published formulas |
| 2. Screening performance | Does the pipeline flag the patients who are ill? | Confusion matrix, sensitivity, specificity, F1, AUROC, against each patient's hidden condition |

Model performance on real data (the heart model's AUROC and calibration on UCI Cleveland) is a third, separate
result. It is in `heart_model_card.json`, not here.

---

## Part 1: Black-box correctness: 171 of 172 passed (99.4%)

- **Cases:** 72 hand-designed + 100 realistic synthetic Indian patients (`DDHT_decision_support_blackbox_FINAL.csv`).
- **Answer key:** `build_dataset.py`. It uses ADA, WHO, CKD-EPI 2021, FIB-4, the ACC/AHA Pooled Cohort Equations and drug labels, and no app code.
- **Techniques:**
  - boundary values;
  - equivalence classes;
  - published worked examples;
  - missing input;
  - invalid input;
  - security;
  - metamorphic ("change one thing"), invariance and repeatability;
  - realistic population.

| Area | Passed / total |
|---|---|
| Blood sugar (HbA1c, fasting glucose, missing) | 9 / 9 |
| Anaemia (WHO) | 8 / 8 |
| Kidney (eGFR) | 7 / 7 |
| Liver (FIB-4) | 6 / 6 |
| Heart risk (ASCVD) | 16 / 16 |
| Heart model (CAD) | 11 / 12 |
| Medicine safety | 7 / 7 |
| Input checks and access | 5 / 5 |
| Whole pipeline | 2 / 2 |
| Realistic synthetic patients (500 expected answers) | 100 / 100 |

**Coverage:** every decision-support card is tested (ASCVD, CAD model, eGFR, FIB-4, anaemia, blood sugar, medicine
safety), plus input validation and access control.

**Defect found: MET-14.**
- With exercise-test results included, raising the age from 45 to 70 *lowered* the heart model's risk, from 4.7% to 3.5%.
- **Cause:** with only 303 training patients, the fitted age weight came out slightly negative.
- **Is it a bug?** It is a model limitation, not a coding error. The test is left failing on purpose until the team decides how to handle it.

Details: `results_combined.csv`, `results_combined_summary.md`.

---

## Part 2: Screening performance on synthetic patients

### Setup

- **Truth:** each of the 100 synthetic patients' hidden condition. It is never sent to the app.
- **Prediction:** whether the app's answer raises the matching flag.
- **Whole pipeline:**
  - **predicted positive:** any flag is raised;
  - **truly positive:** the patient has any condition these scores cover.

| Check | TP | FP | FN | TN | Accuracy | Sensitivity | Specificity | Precision | F1 | AUROC |
|---|---|---|---|---|---|---|---|---|---|---|
| Kidney (eGFR < 60) vs chronic kidney disease | 5 | 2 | 0 | 93 | 0.98 | 1.00 | 0.98 | 0.71 | 0.83 | 1.00 |
| Anaemia (WHO, any) vs iron-deficiency anaemia | 4 | 32 | 0 | 64 | 0.68 | 1.00 | 0.67 | 0.11 | 0.20 | 0.96 |
| Liver (FIB-4 not low) vs liver disease | 11 | 29 | 3 | 57 | 0.68 | 0.79 | 0.66 | 0.28 | 0.41 | 0.82 |
| Diabetes (HbA1c ≥ 6.5) vs diabetes | 27 | 0 | 0 | 73 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Heart (ASCVD ≥ 7.5%) vs acute coronary syndrome | 2 | 34 | 3 | 61 | 0.63 | 0.40 | 0.64 | 0.06 | 0.10 | 0.54 |
| **Whole pipeline** | **45** | **35** | **4** | **16** | **0.61** | **0.92** | **0.31** | **0.56** | **0.70** | n/a |

NPV, balanced accuracy, MCC and the 95% range for sensitivity are in `pipeline_classification_metrics.csv`.
Re-run with `python3 pipeline_metrics.py DDHT_decision_support_blackbox_FINAL.csv pipeline_classification_metrics.csv`.

### Reading it

- **High sensitivity (0.92), low specificity (0.31).**
  - The pipeline behaves like a screening aid: it rarely misses an ill patient but raises many flags.
  - That fits "AI suggests, the doctor decides".
- **Many "false positives" are true findings under a narrow label.**
  - Most anaemia flags are real anaemia caused by kidney disease, malaria or TB.
  - Dengue and malaria raise liver enzymes and lower platelets, which pushes FIB-4 up.
- **The heart result is near chance (0.54), as expected.** ASCVD estimates 10-year risk; it is not a test for a heart attack happening now.

### Limits (state these whenever the numbers are quoted)

1. **The labels are synthetic.**
   - The generator sets lab values from the condition, so the perfect diabetes and kidney scores echo its rules.
   - They are not evidence of real-world accuracy.
2. **The samples are small:** about 4–5 true cases per condition. For example, kidney sensitivity 1.00 has a 95% range of 0.57–1.00.
3. **The results depend on which flag counts as "positive".** A different choice gives different numbers.

**One line for the viva:** pass rate shows the system calculates correctly. The confusion-matrix metrics show how well
the pipeline screens, on synthetic cases. Real-world accuracy needs real labelled cases, which the planned evaluation
store will collect.
