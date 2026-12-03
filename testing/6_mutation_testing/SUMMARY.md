# DDHT mutation testing: summary

Tool: mutmut 3.10 (Python) on the FastAPI backend, pytest + PostgreSQL test database, one mutant at a time. Each member's own module was mutated and tested only with that member's own test files.

Mutation score = killed / (killed + survived + no tests). Timeouts count as caught and are left out of the score.

## Results

| Member | Group | File (`backend/app/modules/…`) | Mutants tested | Killed | Survived | Score (first run) | Score with added tests |
|---|---|---|---|---|---|---|---|
| Anmol | 1 | `records/router.py` | 91 | 47 | 36 | 56.6% | **97.6%** |
| Sahil | 1 | `records/consent.py` | 324 | 226 | 96 | 70.2% | – |
| Ram | 1 | `shared/access_control.py` | 312 | 305 | 7 | 97.8% | – |
| Sriram | 2 | `decision_support/scores.py` | 444 | 364 | 80 | 82.0% | – |
| Parth | 2 | `booking/intake_engine.py` | 2259 | 1151 | 1018 | 53.1% | – |
| Yash | 2 | `booking/questionnaire.py` | 763 | 415 | 345 | 54.6% | **93.2%** |
| Alvitha | 3 | `doctors/doctor_mail.py` | 141 | 86 | 55 | 61.0% | **94.3%** |
| Nena | 3 | `core/security.py` | 63 | 63 | 0 | 100.0% | – |
| Harsh | 3 | `appointments/service.py` | 1331 | 746 | 583 | 56.1% | **92.6%** (at least; 522 of 583 survivors re-checked) |

**First run overall:** 3403 killed, 2220 survived → **60.5%**

## Improving the low scores

The survivors showed where tests checked *that* something happened but not *what* it produced (email text, question labels, the consent screen's doctor list, appointment fields). New tests were written for those spots (`new_tests/`):

| Member | New test file(s) | Before → after |
|---|---|---|
| Anmol | `test_mutation_anmol.py` (7 tests) | 56.6% → 97.6% |
| Yash | `test_mutation_yash.py` (33 tests) | 54.6% → 93.2% |
| Alvitha | `test_mutation_alvitha.py` | 61.0% → 94.3% |
| Harsh | `test_mutation_harsh_1/2/3.py` (96 tests) | 56.1% → **92.6%** (at least; 522 of 583 first-run survivors re-checked, 485 now killed) |

All new tests pass on the unchanged code. The 'after' scores were confirmed by re-running every first-run survivor directly with plain pytest (mutmut's forked runner wrongly reported some database-test mutants as killed, so its own re-run numbers were not used).

Some survivors are *equivalent mutants* (the change cannot alter behaviour, e.g. `dr`→`DR` in a case-insensitive regex); no test can kill them. They are listed in the new test files' headers.
