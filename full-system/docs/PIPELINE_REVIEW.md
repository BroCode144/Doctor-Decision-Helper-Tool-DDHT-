# Review of the DDHT probability pipeline (draw.io diagram, 1 Nov 2026)

This reviews the 7-layer pipeline in `Untitled Diagram.drawio.pdf` against what we could actually measure. All numbers
below come from scripts in `ml/` that anyone can re-run:

- `benchmark_models.py`: 7 algorithms × 5 datasets
- `llm_vs_models.py`: the LLM against the trained models
- `train_heart_model.py`: the cardiac model that was put into the app

## 1. Verdict in one paragraph

The overall shape is sound and matches good practice:

- deterministic red-flag rules first
- organ-specific tabular models that can abstain
- an eligibility gate
- a reconciler that surfaces disagreement instead of averaging it away
- a doctor sign-off that captures overrides

But the evidence does not support three choices in the diagram:

1. **XGBoost and LightGBM are not the best algorithms on these datasets.** Plain logistic regression matched or beat
   them everywhere.
2. **Two of the four specialist models (liver and kidney) are not usable as drawn.** The liver data gives weak
   predictions. The kidney data is leaky, so its near-perfect score means nothing.
3. **An LLM is not a substitute for the tabular models.** It lost clearly on heart and liver.

"Jev", the dispatcher, could not be identified as an existing model. It needs labelled training data that does not
exist yet.

## 2. Benchmark: which algorithm is best? (SKM-1, 2a, 2b, 3)

Same protocol for every cell:

- exact duplicates removed
- repeated stratified 5-fold cross-validation (5 repeats = 25 fits)
- metrics on out-of-fold predictions only
- pre-processing fitted inside each fold
- "Calibrated" = sigmoid calibration, as in the diagram
- default-ish settings, the same for every dataset (no per-dataset tuning)

UCI's own dataset pages list no reference performance (the "Baseline Model Performance" section is empty), so these
numbers are the evidence.

AUROC (0.5 = coin flip, 1.0 = perfect), mean of 25 fits:

| Dataset (diagram block) | n | Majority baseline acc. | Logistic regression | Random forest | XGBoost | LightGBM | Calibrated XGBoost | Calibrated LightGBM |
|---|---|---|---|---|---|---|---|---|
| Heart, Cleveland (SKM-1) | 303 | 54.1% | **0.904** (acc 84.0%) | **0.904** | 0.884 | 0.878 | 0.888 | 0.892 |
| Liver, ILPD (SKM-2a) | 570 | 71.2% | **0.751** (acc 72.1%) | 0.729 | 0.718 | 0.721 | 0.722 | 0.731 |
| Diabetes, Pima (SKM-2b) | 768 | 65.1% | **0.833** (acc 76.7%) | **0.833** | 0.824 | 0.812 | 0.823 | 0.819 |
| Kidney, UCI CKD, all inputs (SKM-3) | 400 | 62.5% | 1.000 | 1.000 | 0.999 | 1.000 | 0.998 | 1.000 |
| Kidney, without creatinine/urea/albumin/specific gravity | 400 | 62.5% | 0.992 | 0.993 | 0.990 | 0.994 | 0.983 | 0.993 |

Calibration error (lower is better) was lowest for logistic regression or random forest on heart, liver and diabetes.
Uncalibrated LightGBM was the worst calibrated on every dataset.

**What this means for each block**

- **SKM-1, heart (Cleveland): keep it, using logistic regression.** It is good: AUROC 0.90 with exercise-test and scan
  inputs, and 0.83 with clinic-visit inputs only (age, sex, chest-pain type, BP, cholesterol, fasting sugar, resting
  ECG). It is well calibrated: "70%" really meant about 70% observed. **This is now in the app** (Decision Support tab).
  Caveats:
  - The outcome is angiographic coronary disease in a 1980s referral population.
  - "No chest pain" *raises* the estimate in this data (a referral-pattern quirk).
- **SKM-2a, liver (ILPD): drop it.** AUROC 0.75, and its accuracy (72.1%) is barely above guessing "liver disease" for
  everyone (71.2%). An earlier held-out analysis showed:
  - 42% accuracy for women
  - "male" was one of the strongest inputs (a known bias in this dataset)

  Use FIB-4 (already in the app) instead.
- **SKM-2b, diabetes (Pima): don't use it as a general model.** AUROC 0.83, but:
  - it covers only Pima Indian women
  - it needs a 2-hour glucose tolerance test (without it AUROC falls to 0.76)
  - it needs a "pedigree function" score no clinic records

  The ADA HbA1c/fasting-glucose ranges already in the app fit DDHT's data.
- **SKM-3, kidney (UCI CKD): drop it.** Near-perfect scores even after removing the variables that define CKD. That
  pattern is what a 2026 systematic review describes for this dataset: missingness and closely related lab values give
  the answer away, and the controls appear much healthier than real patients. A score of 0.99 here tells you nothing
  about real patients. Use eGFR (CKD-EPI 2021, already in the app).
- **SKM-Zero, TabPFN: good idea, not run.** TabPFN installed, but its weights require an account at Prior Labs and
  accepting their licence (an API key). The project owner can do that. On 300–800-row datasets it is a sensible
  challenger.

## 3. Can an LLM (MedGemma) replace the tabular models?

For each dataset, 40 patients (stratified, fixed) were scored zero-shot by the LLM and compared with the models'
out-of-fold predictions for the **same** patients.

MedGemma could not be run: its weights need the account owner to accept Google's terms on Hugging Face. The LLM used
was the app's configured chain. Free-tier rate limits switched the provider between batches, so answers came from a mix
of gpt-oss-120b, Qwen 3.8 27B and Gemini 2.5 Flash. All of these are much larger than MedGemma 4B.

| Dataset | LLM AUROC / accuracy | Logistic regression AUROC / accuracy | XGBoost AUROC / accuracy |
|---|---|---|---|
| Heart | **0.56** / 60% | 0.94 / 90% | 0.88 / 80% |
| Liver | 0.68 / 62% | 0.81 / 72% | 0.78 / 72% |
| Diabetes | 0.88 / 85% | 0.92 / 75% | 0.87 / 78% |
| Kidney, all inputs | 0.99 / 80% | 1.00 / 100% | 1.00 / 97% |
| Kidney, leak-controlled | 1.00 / 72% | 0.995 / 95% | 1.00 / 100% |

With 40 patients each number is noisy (roughly ±0.1 AUROC), but the pattern is clear:

- **The LLM was far worse on heart and worse on liver.**
- **Its probabilities were poorly placed:** on the kidney data its ranking was fine but its accuracy was much lower.
- **Expected for MedGemma 4B:** a 4B model is unlikely to do better than these much larger models.

So the diagram is right to keep MedGemma for **reading text** (L1 extraction, SKM-G, the blind cross-check) and **not**
for the probabilities.

## 4. Layer-by-layer review

| Layer | Verdict | Why / what to change |
|---|---|---|
| **L0 Ingestion & privacy gate** (Tesseract OCR, Presidio PHI masking, Llama Guard) | Keep, simplify | OCR and PHI masking are worth it before any external model. Llama Guard is designed for chat safety; for documents, "treat document text as data, never as instructions" plus schema-constrained output (L1) is the real injection defence. The app already does this. |
| **L1 Structured extraction** (MedGemma-4B + Outlines) | Keep, with a deterministic first pass | Schema-constrained output is right. Use regular expressions first for well-formatted lab reports. The app's parser reads every demo report this way, with zero hallucination risk. Use MedGemma only for free text, and show every extracted value with its source for the doctor to confirm. |
| **L1.5 Terminology adapter** (SapBERT / QuickUMLS) | Keep the unit and feature part; defer ontology | Unit conversion and the missingness mask are essential (already in `labs.py`). Full SNOMED/LOINC/ICD coding is large; QuickUMLS needs a UMLS licence. Use it only if you need interoperability. |
| **L2a Red-flag rules** | Keep, top priority | Deterministic and auditable. DDHT does not capture vitals (SpO2, HR) yet, so add a vitals form or these rules have no input. |
| **L2b Dispatcher "Jev"** | **Unverified: needs clarification** | "Jev" could not be identified as an existing model or library. A calibrated multi-label classifier for specialty and acuity needs labelled cases (symptoms → specialty, acuity 1–5), and no such dataset was found. For now, route by eligibility (which inputs exist) plus the red-flag rules. If Jev is a specific project, send its link and it can be evaluated the same way. |
| **Acuity = max(rules, Jev)** | Keep | Conservative and simple. |
| **Eligibility gate** (RUN / PARTIAL / ABSTAIN) | Keep, add range checks | Implemented in the app's cards as `ok / needs_input / not_applicable`, including age ranges from the training data. Add an out-of-distribution check: values outside the training ranges trigger ABSTAIN. |
| **SKM-1 heart** | Keep, as logistic regression | Section 2. Now in the app. |
| **SKM-2a liver, SKM-3 kidney** | Replace with formulas | Section 2. FIB-4 and eGFR are already in the app. |
| **SKM-2b diabetes** | Replace with ADA ranges for now | Section 2. |
| **SKM-Zero TabPFN** | Keep as challenger once licensed | Report its score next to logistic regression; disagreement is a signal. |
| **SKM-G MedGemma + guideline RAG** | Keep, as a list of things to consider | Text output, not probabilities. Label it "candidates to consider" with sources. |
| **Blind can't-miss cross-check** (MedGemma) | Keep, as a checklist | Better as a fixed, clinician-curated can't-miss list per symptom (deterministic) with MedGemma as an extra prompt. An LLM alone can miss or invent. |
| **L4 Reconciler + SHAP** | Keep | Do not average probabilities from different models: they predict different outcomes in different populations. Show them side by side (the diagram says "unranked", which is right). For logistic regression, each input's contribution is exact; SHAP is not needed. The app's heart card shows these. |
| **L5 Test recommendation** (BioMistral/MedGemma + LOINC, value-of-information) | Change: suggestions only | Value-of-information needs calibrated probabilities **and** costs and benefits for each test. An LLM cannot supply those reliably. Safer version: list the inputs a score is missing (the app already does this, e.g. "creatinine needed for eGFR") and let the doctor order. Your own master prompt says the AI must not order tests. |
| **LangGraph checkpoint / event trigger** | Optional | Simple database states (requested → results uploaded → re-run) cover this without a new framework. The app already recalculates when a new report is uploaded. |
| **L6 Synthesis** (Med42-70B + RxNorm) | Keep the idea, change the model | A 70B model cannot run on a laptop, and hosted Med42 is not free. The app's version uses your existing LLM chain to *restate computed facts only*, with a check that rejects any invented number. Use RxNorm for drug names; drug interactions come from a cited rule table. |
| **L7 Physician governance** | Keep | Doctor sign-off and override capture are what make this defensible. |
| **Foundation**: WORM audit, RLS + Qdrant, model registry, feedback store | Keep audit and isolation; scale down the rest | The audit log and patient isolation already exist (Postgres + Chroma with patient filtering; switching to Qdrant is optional). A model registry and drift monitoring only matter once real patient outcomes exist. Overrides can be logged now, but there is nothing to retrain on until outcomes are recorded. |

## 5. Refined pipeline

```mermaid
flowchart TD
  A[Raw inputs: reports, notes, intake form, vitals] --> B[L0 OCR + PHI masking<br/>documents are data, never instructions]
  B --> C[L1 Extraction<br/>regex for lab reports → MedGemma for free text<br/>every value shown with its source]
  C --> D[L1.5 Units + feature vectors + missingness]
  D --> E{L2a Red-flag rules<br/>deterministic}
  E -- URGENT --> X[Emergency alert to doctor]
  E -- NORMAL --> F{Eligibility gate<br/>inputs present? inside training ranges?}
  F -->|RUN| G1[Cardiac: logistic regression<br/>Cleveland, AUROC 0.83 / 0.90]
  F -->|RUN| G2[Published formulas<br/>PCE 10-yr ASCVD, CKD-EPI eGFR, FIB-4,<br/>WHO anaemia, ADA glucose ranges]
  F -->|RUN| G3[Medication safety<br/>cited interaction rules]
  F -->|RUN| G4[Symptom wording match<br/>bands, not probabilities]
  F -->|ABSTAIN| H[Ask the doctor for the missing input]
  G1 & G2 & G3 & G4 --> I[L4 Side-by-side panel<br/>each result with inputs, source, limits, drivers<br/>disagreements flagged, never averaged]
  I --> J[L6 Short written summary<br/>LLM restates facts only; rejected if it adds a number]
  J --> K[L7 Doctor decides, signs, can override<br/>override + reason logged]
  K --> L[(Audit log, patient isolation)]
  G1 -. challenger, when licensed .- T[TabPFN]
```

Removed or moved, and why:

- liver and kidney ML models: weak or leaky
- Pima model: wrong population and inputs DDHT lacks
- LLM-driven test ordering: no cost data, and it conflicts with the project's rule
- 70B synthesis: not runnable for free

Added: an out-of-range ABSTAIN check, a vitals intake (needed by the red-flag rules), and the published formulas as
first-class "specialists".

## 6. What is now in the app

- Decision Support tab: findings and trends, PCE, **cardiac logistic regression (SKM-1)**, eGFR, FIB-4, anaemia,
  glucose ranges, medication safety, symptom wording match, and a checked LLM summary.
- Video calls were removed. Appointments are booked, then marked Completed or No-show by the doctor.

## 7. Still needs the project owner

1. Accept TabPFN's licence (Prior Labs account), and MedGemma's terms on Hugging Face, if you want those compared too.
2. Say what "Jev" is (a link), so it can be evaluated.
3. Real evaluation needs real, consented, de-identified cases. Every number here comes from public research datasets.

## 8. Larger public datasets (tested 1 Nov 2026, `ml/benchmark_more.py`)

Protocol as in section 2: stratified 5-fold cross-validation (5 repeats for small data), out-of-fold metrics, majority baseline.
The metric is AUROC. Accuracy is misleading on unbalanced data: on NHANES heart disease, guessing "no" for everyone is
already 88% accurate.

| Dataset | n | Logistic regression | Random forest | XGBoost | LightGBM | Verdict |
|---|---|---|---|---|---|---|
| Cardiovascular disease, 70k exams (OpenML #45547) | 69,976 | 0.792 | 0.802 | **0.803** | 0.801 | Good size and clinic inputs, but **licence unknown, origin undocumented** |
| CDC Diabetes Health Indicators, BRFSS (UCI #891) | 229,474 | 0.807 | 0.813 | **0.817** | **0.817** | Self-reported survey answers; needs a questionnaire DDHT does not have |
| HCV liver data (UCI #571) | 608 | 0.968 | 0.981 | 0.983 | **0.990** | Too good to trust: healthy blood donors vs diagnosed hepatitis patients (spectrum bias) |
| NHANES 2017-18, diabetes **without** glucose/HbA1c | 5,018 | 0.818 | 0.823 | **0.828** | 0.822 | **Recommended:** measured data, public, honest outcome |
| NHANES 2017-18, kidney disease **without** creatinine/urine albumin | 4,827 | 0.796 | **0.804** | 0.800 | 0.793 | **Recommended:** same reasons |
| NHANES 2017-18, past heart disease/stroke (cross-sectional) | 5,459 | **0.841** | 0.835 | 0.829 | 0.823 | History, not future risk; the doctor usually knows it already |

Boosting (XGBoost/LightGBM) helps only on the very large datasets, and only by about 0.01 AUROC. On the smaller sets,
logistic regression is as good or better. The data decides the accuracy, not the algorithm.
