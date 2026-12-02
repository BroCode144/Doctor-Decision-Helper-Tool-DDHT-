# DDHT decision-support pipeline, version 2 (redesign)

Companion to `PIPELINE_REVIEW.md`, which holds the measured evidence. An editable diagram is in `DDHT_pipeline_v2.drawio` (open it at app.diagrams.net). This document answers two questions and proposes a
smaller design that can be built, tested and defended.

## 1. "Scikit-learn models → MedGemma → direct output" or "use Jev"?

They are not alternatives: they do different jobs at different points in the pipeline.

| | What it is | Good at | Not good at |
|---|---|---|---|
| **Scikit-learn models and published formulas** | Numeric models trained on outcome data | Probabilities you can measure: AUROC, calibration | Reading free text |
| **MedGemma (generative LLM)** | Writes text | Reading notes, explaining results in words | Producing or combining probabilities. In our test the LLM scored AUROC 0.56 on heart against 0.94 for logistic regression. |
| **Jev (Typesafe)** | A *non-generative* classifier: picks from labels you define, with scores | Turning text into a fixed choice, e.g. chest-pain type = "atypical angina" | It is a hosted service. The page found did not say it is open source, and it gives no accuracy or calibration figures. |
| **MedJev** ([GitHub, Apache-2.0](https://github.com/JunMa11/MedJev/wiki)) | The open-source version of the idea: Qwen3.5-0.8B fine-tuned with LoRA to fill predefined fields from clinical notes (yes/no, one of N options, ordered levels) | Running locally on a consumer GPU; filling model inputs from notes | It extracts fields; the page does not describe triage or specialty routing. No published accuracy numbers were found. Training needs a GPU with 16 GB or more. |

**Why "models → MedGemma → one direct answer" is the weaker design**

- **Different outcomes can't be merged.** The models predict different things in different populations: coronary
  disease on angiography in a 1980s referral group, kidney function, fibrosis. No principled way exists to merge them
  into one answer, and an LLM asked to do it will produce a confident-sounding number with nothing behind it.
- **The LLM would hide the measured part.** The doctor would lose the inputs, the published sources and the calibration
  that make the numbers trustworthy.
- **The LLM is the weakest part here.** It scored lowest in our tests.

**The right place for each**

```text
free text ──► MedJev / Jev        ──► fixed fields (smoker? chest-pain type? symptom present?) with a confidence
fields    ──► scikit-learn + formulas ──► measured numbers (each with inputs, source, limits)
numbers   ──► MedGemma / LLM      ──► a short explanation that may only restate them (checked automatically)
everything ──► the doctor decides
```

**If Jev is used as the dispatcher that decides which models run** (as in the original diagram): don't let it decide.
- A wrong routing decision silently hides a result the doctor needed.
- Running every eligible model costs milliseconds, so routing saves nothing.
- The eligibility gate (inputs present, inside training range) already selects models exactly.

Use Jev to **rank** the results instead. The most relevant card is shown first; the others
stay visible below; red flags are always on top. A ranking mistake then changes the order, never what the doctor can see.

So: use **MedJev (open source) at the front** to fill inputs from notes, if it tests well. Keep the **scikit-learn models
and formulas in the middle** for numbers. Use **MedGemma at the end** only to explain. Never let an LLM give the "direct
output".

## 2. Is the original 7-layer pipeline good?

**What is good about it:**

- deterministic red-flag rules first
- organ-specific models that can abstain
- an eligibility gate
- showing disagreements instead of averaging them
- doctor sign-off with override capture

**What is not good:**

1. **Too many parts for what can be tested.** It names about 15 components: Tesseract, Presidio, Llama Guard, MedGemma,
   SapBERT/QuickUMLS, Jev, XGBoost ×2, LightGBM ×2, TabPFN, BioMistral, LangGraph, Med42-70B, RxNorm, Qdrant and a
   model registry. Most have no data to evaluate them in this project, and some cannot run for free on a laptop
   (Med42-70B) or need licences (QuickUMLS needs a UMLS licence, TabPFN needs a Prior Labs key).
2. **Three of the four specialist models fail on evidence** (section 2 of the review): liver is weak, kidney is leaky,
   and the Pima model covers the wrong population and needs tests DDHT lacks.
3. **The algorithm choice is not the best one.** XGBoost/LightGBM lost to logistic regression on every dataset.
4. **LLMs are placed where numbers are needed:** test recommendation (L5) and final synthesis (L6).
5. **Nothing tests the whole pipeline end to end.** Each block has a metric, but no case set says whether the complete
   output helps a doctor.

**Thinking as the project owner** (a student project that must work, be free, run on a laptop, convince a TA and survive
questions): a smaller pipeline in which every part is measured beats a large one in which most parts are unmeasured.

## 3. Redesigned pipeline (v2)

```mermaid
flowchart TD
  subgraph S1[1. Intake]
    A1[Structured intake form<br/>vitals, symptom checklist,<br/>chest-pain type, smoking, allergies]
    A2[Uploaded reports and notes]
  end
  subgraph S2[2. Read]
    B1[Lab reports: regular expressions<br/>every value linked to its page]
    B2[Free-text notes: MedJev, open source<br/>fills the same fields as the form,<br/>low confidence goes to the doctor]
  end
  subgraph S3[3. Safety first]
    C1{Red-flag rules<br/>e.g. SpO2 below 90, systolic BP below 90,<br/>chest pain + sweating}
  end
  subgraph S4[4. Gate]
    D1{Inputs present?<br/>inside the training ranges?}
  end
  subgraph S5[5. Measured specialists]
    E1[Heart: logistic regression<br/>Cleveland, AUROC 0.83 / 0.90]
    E2[Formulas: PCE ASCVD, CKD-EPI eGFR,<br/>FIB-4, WHO anaemia, ADA ranges]
    E3[Medication safety:<br/>cited interaction rules]
    E4[Symptom wording match:<br/>bands only]
    E5[TabPFN challenger<br/>after licence]
  end
  subgraph S5b[6. Rank]
    R1[Relevance ranker: MedJev / Jev later<br/>orders the cards, never hides one]
  end
  subgraph S6[7. Show]
    F1[Side-by-side panel<br/>inputs, source, limits, drivers,<br/>disagreements flagged]
    F2[Short summary by LLM / MedGemma<br/>restates facts only, auto-checked]
  end
  subgraph S7[8. Decide and learn]
    G1[Doctor decides and signs<br/>agree / override + reason]
    G2[(Audit log + override log<br/>+ patient isolation)]
  end
  A1 --> C1
  A2 --> B1 & B2
  B1 & B2 --> D1
  A1 --> D1
  C1 -- urgent --> U[Alert the doctor now]
  C1 -- normal --> D1
  D1 -- run --> E1 & E2 & E3 & E4
  E1 -.- E5
  D1 -- missing --> M[Ask for the missing input]
  E1 & E2 & E3 & E4 --> R1 --> F1 --> F2 --> G1 --> G2
```

### What changed and why

| Original | v2 | Reason |
|---|---|---|
| OCR + Presidio + Llama Guard | Regex for lab reports; OCR only for scanned files; documents treated as data | Regex is exact for lab layouts. Llama Guard targets chat safety, not documents. |
| MedGemma extraction | **MedJev** for free-text fields, MedGemma optional | MedJev outputs fixed choices with scores, which is what model inputs need. MedGemma writes text. |
| SapBERT / QuickUMLS ontology | Unit conversion + feature mapping only | UMLS licence; not needed to compute the scores |
| Jev dispatcher decides which models run | **Every eligible model runs; Jev only ranks the results**; acuity from red-flag rules | A routing error would hide a result; ranking errors only change the order. Routing accuracy can't be measured without labelled cases. |
| XGBoost / LightGBM ×4 | **Logistic regression (heart) + published formulas** | Measured: best or tied AUROC and calibration; liver, kidney and Pima models failed |
| TabPFN | Kept as optional challenger | Needs a Prior Labs licence key |
| BioMistral test recommendation (value-of-information) | **"Missing input" prompts only** | No cost data for value-of-information; the project's own rule forbids AI ordering tests |
| LangGraph checkpoints | Database states (already in the app) | Same behaviour, nothing new to learn or break |
| Med42-70B synthesis | Existing LLM chain (or MedGemma 4B locally) **restating facts, auto-checked** | 70B can't run free; the check rejects invented numbers |
| Model registry / drift / retraining | **Override log** now; retraining later | Nothing to retrain on until real outcomes are recorded |
| *(none)* | **End-to-end case set** | 20–30 written vignettes with expected flags and scores, run as tests |

## 4. Status: built, to build, optional

**Built and tested in the app now:** report reading, trends, the eligibility gate (needs-input / not-applicable), heart
logistic regression, PCE, eGFR, FIB-4, anaemia, ADA ranges, medication safety, symptom match, checked LLM summary, audit,
patient isolation, doctor-entered inputs.

**To build next (recommended order):**

1. Intake form with vitals and a symptom checklist, plus **red-flag rules** (they need vitals).
2. **Doctor sign-off with agree / override + reason** on the Decision Support tab, stored in the audit and override log.
3. **End-to-end vignette tests.**
4. **Relevance ranking** of the cards (later, with Jev).
5. **MedJev trial:** fill chest-pain type and smoking from notes, and measure its accuracy on our vignettes before
   trusting it. It needs a GPU or a slow CPU run; not yet verified on this laptop.

**Optional:** TabPFN challenger (licence), MedGemma 4B as the local summary writer (Hugging Face terms).
