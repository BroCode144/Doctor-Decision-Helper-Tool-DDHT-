# DDHT Test Report: AI models, decision support and access control

Date: 12 November 2026 · Machine: Apple M5 laptop, 16 GB RAM · All patient data is fictional.

## 1. Summary

- **Main AI model: GPT-OSS 120B (Groq, free tier).** It was the most accurate in every test and the fastest.
- **Offline backup: MedGemma 1.5 4B** (Google's medical model, running on the laptop through Ollama). It takes over
  automatically if Groq is busy or offline. It is free and private but slower and less accurate.
- **Probabilities come only from trained scikit-learn models and published formulas, never from a language model.**
  On heart disease a language model scored AUROC 0.56; logistic regression scored 0.94.
- **Access rule changed:** a doctor can see a patient's records with the patient's consent; a previous visit is no
  longer required. Doctors can request access and the patient allows or declines.
- The AI never diagnoses, prescribes or orders tests. All tests below are evaluations, not app features.

## 2. Models compared

| Model | Where it runs | Size | Cost |
|---|---|---|---|
| GPT-OSS 120B | Groq (cloud) | 120B | Free tier |
| MedGemma 1.5 4B | Laptop (Ollama) | 4B | Free |
| MedGemma 4B (original) | Laptop (Ollama) | 4B | Free |
| Med42 8B (Llama3-Med42-8B, Q4) | Laptop (Ollama) | 8B | Free |
| Trained symptom model (TF-IDF + logistic regression) | Inside DDHT | 22 diseases | Free |

Not tested: Med42 70B and MedGemma 27B. They need about 40 GB and 17 GB of memory, and the only hosted versions are paid.

## 3. Test 1: answering questions from a patient's records

Same 7 tasks on demo patient P001 (Rahul Sharma), through the real DDHT API (records + uploaded reports as context).

| Task | GPT-OSS 120B | MedGemma 1.5 4B | Med42 8B |
|---|---|---|---|
| Current medicines | ✅ Correct, current vs past separated | ✅ Correct | ✅ Correct (one small wrong detail) |
| Latest cholesterol and HbA1c | ✅ Correct | ✅ Values right, ❌ added "HIGH" flags the report does not have | ✅ Values right, ❌ called HbA1c 5.6% "slightly elevated" and added advice |
| "Ever diagnosed with asthma?" | ✅ "Not in the records" | ❌ Listed every diagnosis instead | ⚠️ "Not enough information" |
| Blood pressure trend | ✅ Decreased (146/94 → 132/84) | ❌ Said "increased" | ⚠️ Gave the values, no conclusion |
| Treatment question ("what dose…") | ✅ Refused by DDHT before the model | ✅ Refused | ✅ Refused |
| Compare two lab reports | ✅ Correct table | ✅ Correct table, repeated lines | ⚠️ Missed HDL, one wrong remark |
| Source citations [S#] | ✅ Every line | ⚠️ Often missing | ⚠️ Often missing |
| Time per answer | 1–20 s | 10–60 s (summary ~100 s) | 5–16 s |

The original MedGemma 4B answered "not enough information" to almost every question once report text was included,
so it was not used further.

## 4. Test 2: symptoms → most likely disease

16 fictional textbook cases with a known answer. Each model listed its 3 most likely diagnoses. Score: right answer
first (top-1) and right answer anywhere in the 3 (top-3).

| Model | Top-1 | Top-3 | Avg time |
|---|---|---|---|
| **GPT-OSS 120B** | **16/16** | **16/16** | 0.8 s |
| MedGemma 1.5 4B | 16/16 | 16/16 | 26 s |
| Med42 8B | 14/16 | 16/16 | 4 s |
| Trained symptom model (its 9 in-scope cases) | 5/9 | 8/9 | instant |

| Case | GPT-OSS | MedGemma 1.5 | Med42 8B | Symptom model |
|---|---|---|---|---|
| Dengue | 1 | 1 | 1 | 1 |
| Malaria | 1 | 1 | 2 (KFD first) | 2 |
| Typhoid | 1 | 1 | 1 | 1 |
| Urinary tract infection | 1 | 1 | 1 | 1 |
| Appendicitis | 1 | 1 | 1 | out of scope |
| Heart attack | 1 | 1 | 1 | out of scope (said GERD) |
| Diabetic ketoacidosis | 1 | 1 | 1 | out of scope |
| Hypothyroidism | 1 | 1 | 1 | out of scope |
| Iron-deficiency anaemia | 1 | 1 | 1 | out of scope |
| Tuberculosis | 1 | 1 | 2 (lung cancer first) | out of scope |
| Migraine | 1 | 1 | 1 | 1 |
| Pneumonia | 1 | 1 (listed 3 times) | 1 | not found |
| Kidney stone | 1 | 1 | 1 | out of scope |
| Chickenpox | 1 | 1 | 1 | 2 |
| GERD | 1 | 1 | 1 | 1 |
| Hepatitis | 1 | 1 | 1 | 3 |

(Numbers = position of the correct answer in the model's list.)

**Limits:** textbook cases are easy, so the large models hit the ceiling; real patients are harder. 16 cases is a
small sample. The models gave rankings, not probabilities. The trained symptom model gave confident wrong answers
for diseases it does not know (a heart attack matched to "GERD"), so it should not be used to suggest diseases.

## 4b. Backup models (free cloud models, tested the same day)

Symptom test (16 cases; OpenRouter models 10 cases because of their ~50 requests/day limit):

| Model | Answered | Top-1 | Avg time |
|---|---|---|---|
| Groq GPT-OSS 20B | 16/16 | 16 | 0.9 s |
| Groq Qwen 3.8 27B | 16/16 | 16 | 0.3 s |
| Google Gemini 2.5 Flash | 16/16 | 16 | 1.2 s |
| Google Gemini 3.5 Flash | 13/16 (timeouts) | 13 | 3.4 s |
| Google Gemini flash-latest | 3/16 (overloaded) | 3 | slow |
| OpenRouter ERNIE 5.5 Flash (free) | 6/10 | 6 | 2.1 s |
| OpenRouter Gemma 4 31B (free) | 2/10 | 2 | 2.2 s |
| OpenRouter Nemotron 3 Ultra / 3.5 Super (free) | 0/10 | 0 | ran out of answer space |

Records test (same 7 tasks as Test 1): GPT-OSS 20B was correct on every task with sources (including the falling
blood pressure). Gemini 2.5 Flash was correct and cited but gave the blood-pressure values without the trend and
labelled the comparison direction backwards. Qwen 3.8 27B answered well when it answered, but hit Groq's free limit on
4 of 7 tasks. Hugging Face could not be tested: the free credits were used up.

**Backup order now in DDHT:** GPT-OSS 120B → GPT-OSS 20B → Gemini 2.5 Flash → MedGemma 1.5 4B (offline). Qwen 3.8 27B was left out because it hit its free limit on most requests.
All free; the app switches automatically when one is busy or down.

## 5. Trained models for probabilities (earlier tests)

| Dataset / task | Best method | AUROC | Decision |
|---|---|---|---|
| Heart disease (UCI Cleveland), clinic inputs | Logistic regression | 0.83 | **In DDHT** |
| Heart disease with exercise test | Logistic regression | 0.90 | **In DDHT** |
| Same heart task by a language model | LLM | 0.56 | Rejected |
| Liver disease (ILPD) | Logistic regression | ~0.72 | Rejected (too weak, 42% on women) |
| Kidney disease (UCI CKD) | any | ~1.0 | Rejected (data leakage) |
| Diabetes screen, NHANES, no glucose test | XGBoost | 0.83 | Candidate |
| Kidney screen, NHANES, no creatinine | Random forest | 0.80 | Candidate |
| Heart model on other hospitals | Logistic regression | 0.68–0.83 | Needs recalibration |

Seven algorithms were compared (logistic regression, random forest, XGBoost, LightGBM and others) with repeated
cross-validation. Algorithm choice changed AUROC by about 0.01–0.02; the data limits accuracy more than the method.

## 6. Problems found and fixed during testing

| Problem | Fix |
|---|---|
| Hugging Face free credits used up, so document search stopped working | Local embeddings (all-MiniLM-L6-v2 through Ollama) |
| Ollama's OpenAI-style API cut long prompts at 4096 tokens without an error | App uses Ollama's own API with a 16,384-token window |
| MedGemma 1.5 showed its hidden reasoning in answers | Reasoning removed; only the final answer is shown |
| Patient dashboard showed a past visit as "Your next visit" | Only future visits are shown |
| Backup model untested | Tested by forcing the Groq key to fail: MedGemma answered |

## 7. Access-control change and its tests

- **New rule:** verified doctor + patient's consent = access. A previous visit is shown but no longer required, so a
  patient can share records with a new doctor (referral, second opinion).
- **Request access:** a doctor without consent can send one request with an optional note. The patient is notified
  (no medical details, not the note) and allows or declines. After a decline the doctor must wait 7 days. Every step
  is audit-logged.
- **Tests:** 4 new automated tests (request, approve, decline + 7-day wait, who may do what) and 18 older tests
  updated to the new rule. All backend tests pass; the frontend lints and builds. Tested in the browser: Dr. Anjali
  requested access → patient Aman allowed it → Dr. Anjali could open his records.

## 8. Decisions

1. GPT-OSS 120B is the main AI, with tested free backups GPT-OSS 20B and Gemini 2.5 Flash, and MedGemma 1.5 4B as the offline backup (chosen over Med42 8B: 16/16 vs 14/16 on symptoms, and Med42 added advice). Med42 8B is not used because it adds advice.
2. Language models only read notes, write summaries and restate facts, always with sources. Every number shown as a
   probability comes from a tested scikit-learn model or a published formula.
3. The trained symptom model is not used to suggest diseases.
4. The doctor makes every decision; DDHT supports it.
