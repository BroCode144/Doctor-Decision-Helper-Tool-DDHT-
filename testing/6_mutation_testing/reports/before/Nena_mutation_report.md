# Mutation testing report: Nena (Group 3)

**File under test:** `full-system/backend/app/core/security.py`  
**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  
**Tests used:** `tests/test_auth_and_roles.py`, `tests/test_email_verification_more.py`, `tests/test_password_reset.py`  
**Run:** 3 Dec 2026, mutmut 3.10, own tests only

## Result

| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |
|---|---|---|---|---|---|---|
| 63 | 63 | 0 | 0 | 0 | 0 | **100.0%** |

Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.
Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.

Every mutant was killed.
