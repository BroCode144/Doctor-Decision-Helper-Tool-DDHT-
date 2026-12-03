# Black-box testing: Decision Support pipeline

Black-box testing means checking the app from outside. We give it an input and compare its output with the answer we expected. We never look at the code. All the patients here are **fictional**.

## Files

| File | What it is |
|---|---|
| `blackbox_cases.csv` | **The dataset.** 72 test cases, each with its input and expected output. Open it in Excel or Sheets. |
| `blackbox_cases.json` | The same cases in a form the runner can read. |
| `build_dataset.py` | Makes the dataset. It works out every expected answer from the **published formulas** (ADA, WHO, CKD-EPI 2021, FIB-4, ACC/AHA Pooled Cohort Equations, drug labels) without using any app code, so it acts as an independent "answer key". |
| `results.csv` | What the app actually answered for each case, with PASS/FAIL. |
| `results_summary.md` | Pass rate by area and technique, plus the failed cases. |
| Runner: `full-system/backend/tests/blackbox_decision_support.py` | Sends each case to the real API (`POST /decision-support/patients/{id}/analyze`) and writes the two results files. |

## How the cases were chosen

| Technique | Idea | Example |
|---|---|---|
| Equivalence class | One typical value from each group | Hb 10.9 in a woman means moderate anaemia |
| Boundary value | Values on and next to each cut-off, where bugs usually are | HbA1c 5.6 / 5.7 / 6.4 / 6.5 |
| Published example | The guideline's own worked example | Pooled Cohort Equations, age 55: 2.1% / 3.0% / 5.3% / 6.1% |
| Missing input | Leave something out. It should ask, not guess | No smoking status means the app asks for it |
| Invalid input | Impossible values should be rejected | BP 300 gives HTTP 422; Hb 2.5 is not scored |
| Security | The wrong user should be refused | A patient calling the doctor-only endpoint gets 403 |
| Metamorphic | Change one input and check which way the answer moves. Used for the trained model, where there is no exact right answer | More blocked vessels should raise the CAD probability |
| Invariance / repeatability | Changing something irrelevant, or asking twice, gives the same answer | A new name gives identical scores |

## How to run

```bash
cd full-system/backend
python3 ../../testing/2_system_testing/decision_support_blackbox/build_dataset.py
.venv/bin/python -m pytest tests/blackbox_decision_support.py -q
```

It uses the **test** database (`ddht_test`) and never touches the real one. A normal `pytest` run skips this file, because its name does not start with `test_`.

## Metrics we report

- **Pass rate:** passed ÷ total, overall and per area. First run on 2 Dec 2026: **71 of 72 (99%)**.
- **Coverage:** every decision-support card is covered (ASCVD, CAD model, eGFR, FIB-4, anaemia, blood sugar, medicine safety), plus input checks and access.
- **Defects found:** listed below.

The trained heart model is also measured on its dataset (AUROC, accuracy, calibration in `heart_model_card.json`). That is model evaluation, which is separate from this black-box test.

## Finding from the first run

**MET-14 failed.** We expected the **full** heart model (the one with exercise-test results) to give a 70-year-old a higher probability than a 45-year-old. Instead it went down, from 4.7% to 3.5%.

- **Why:** in the 303-patient training data, age adds little once the exercise-test results are known. Those results carry the age effect, so the fitted age weight came out slightly negative. The simpler clinic model behaves as expected (MET-08 passes).
- **Is it a bug?** It is not a coding error. It is a **limitation of the model**, caused by the small dataset, and black-box testing is the kind of test that finds this.
- **Suggested action:** mention it in the model card's limits, or constrain the age weight so it cannot be negative when the model is retrained. Leave the test failing until the team decides, so the finding is not hidden.

## Combined dataset: designed cases + realistic Indian patients

`combined_cases.csv` keeps all 72 designed cases above and adds **100 realistic fictional Indian patients** from
`datasets/synthetic_india` (one of every condition in turn: dengue, CKD, alcoholic liver disease, anaemia...). Each
realistic patient brings real-looking lab patterns (low platelets in dengue, high creatinine in CKD, AST > ALT in
alcohol-related liver disease) and gets **five expected answers** from the same published formulas: eGFR, anaemia,
FIB-4, HbA1c (or "asks for it" when no sugar test was done) and ASCVD (or "not scored" outside age 40-79).

- Extra columns: `Source` (designed / synthetic_india), `Location`, and the patient's hidden true condition and urgency.
  Those two are context for the reader only: they are never sent to the app or checked.
- When a value sits right on a category cut-off (e.g. FIB-4 1.31), only the number is checked, not the category, so
  rounding can't cause a false failure.
- Total cholesterol and HDL are drawn in `build_combined.py` (the synthetic dataset has no lipids).

```bash
python3 build_combined.py                     # --n 300 for more realistic patients
cd ../../../full-system/backend
BLACKBOX_DATASET=combined .venv/bin/python -m pytest tests/blackbox_decision_support.py -q
```

Results go to `results_combined.csv` and `results_combined_summary.md` (the 72-case files are left alone).
First run, 2 Dec 2026: **171 of 172 passed**. All 100 realistic patients (500 expected answers) passed; the only
failure is still MET-14.
