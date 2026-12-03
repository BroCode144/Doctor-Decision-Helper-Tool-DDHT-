# Mutation testing report: Harsh, with the added tests

**File under test:** `full-system/backend/app/modules/appointments/service.py`  
**Tests used:** his own (`test_appointments.py`, `test_appointment_completion.py`, `test_reschedule_cutoff.py`) plus the added `test_mutation_harsh_1.py`, `_2.py`, `_3.py` (96 new tests, all pass on the unchanged code)  
**Method:** the first run killed 746 of 1331 mutants and 583 survived. Adding tests cannot un-kill a mutant, so each of the 583 survivors was re-run one by one with plain pytest against the new test set.

## Result

| First-run survivors re-checked | Now killed | Still survive | Timeout |
|---|---|---|---|
| 522 of 583 | 485 | 37 | 0 |

- **92.9%** of the re-checked survivors are killed by the new tests.
- Score counting only the re-checked survivors as killed (the rest left as survivors): **92.6%** (first run: 56.1%).
- If the remaining 61 behave like the 522 re-checked: about **96.9%**.

The re-check of the last 61 survivors was stopped at the submission cut-off.
