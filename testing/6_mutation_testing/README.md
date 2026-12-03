# 6. Mutation testing

See **SUMMARY.md** for the results table.

## Folder

| Path | What |
|---|---|
| `SUMMARY.md` | Scores for all 9 members, before and after the added tests |
| `reports/before/<Member>_mutation_report.md` | First run: score, where the survivors are, and the diff of every surviving mutant |
| `reports/after/<Member>_after_new_tests.md` | Same file re-tested with the added tests |
| `new_tests/` | The added tests (copy into `full-system/backend/tests/` to use them) |
| `scripts/` | How the runs were done (below) |
| `earlier_trial_full_suite/` | An earlier trial on `decision_support/scores.py` using the whole test suite instead of own tests only |

## How it was run

1. `scripts/run_one.sh <Member> <backend copy> <test db>` writes a mutmut `setup.cfg` that mutates only that member's file and runs only that member's tests (`scripts/tests_by_person.json`), runs `mutmut run --max-children 1`, re-checks crashed mutants with plain pytest (`verify_crashes.py`) and writes the report (`make_reports.py`).
2. Big files were split across several backend copies, each with its own test database (`run_helper.sh` runs a list of mutants; `finalize_split.py` merges the results).
3. `scripts/chroma_stub/` replaces the Chroma vector-store client during mutation runs only: the real client crashes in forked processes on macOS, which mutmut uses for every mutant.
