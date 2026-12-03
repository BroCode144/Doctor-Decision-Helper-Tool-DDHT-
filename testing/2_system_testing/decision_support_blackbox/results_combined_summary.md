# Decision Support black-box results

Run on 2026-12-02 against the test database. All patients are fictional.

**171 of 172 passed (99%).**

| Area | Passed | Total |
|---|---|---|
| Blood sugar (HbA1c) | 4 | 4 |
| Blood sugar (fasting glucose) | 4 | 4 |
| Blood sugar | 1 | 1 |
| Anaemia (WHO) | 8 | 8 |
| Kidney (eGFR) | 7 | 7 |
| Liver (FIB-4) | 6 | 6 |
| Heart risk (ASCVD) | 16 | 16 |
| Heart model (CAD) | 11 | 12 |
| Medicine safety | 7 | 7 |
| Input checks | 3 | 3 |
| Access | 2 | 2 |
| Whole pipeline | 2 | 2 |
| Realistic patient (synthetic India) | 100 | 100 |

| Technique | Passed | Total |
|---|---|---|
| Boundary value | 17 | 17 |
| Missing input | 4 | 4 |
| Equivalence class | 24 | 24 |
| Invalid input | 6 | 6 |
| Published example | 4 | 4 |
| Security | 1 | 1 |
| Metamorphic | 13 | 14 |
| Metamorphic (invariance) | 1 | 1 |
| Metamorphic (repeatability) | 1 | 1 |
| Realistic population | 100 | 100 |

## Failed cases

- **MET-14** Full model: age 45 becomes 70: result goes UP. Actual: 4.7 -> 3.5. (expected changed > base)
