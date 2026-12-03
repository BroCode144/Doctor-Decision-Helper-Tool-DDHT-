"""Write README.md + SUMMARY.md for DDHT/testing/6_mutation_testing from the final results."""
import json
from pathlib import Path

M = Path(__file__).parent
D = Path(__file__).resolve().parent.parent  # testing/6_mutation_testing


def score(meta):
    c = json.load(open(meta))["exit_code_by_key"]
    vals = [v for v in c.values() if v is not None]
    k = sum(v in (1, 3) for v in vals); s = sum(v in (0, 5, 33) for v in vals); t = sum(v in (36, 24, -24, 152, 255) for v in vals)
    return len(vals), k, s, t, round(100 * k / (k + s), 1)


FILES = [("Anmol", 1, "records/router.py"), ("Sahil", 1, "records/consent.py"), ("Ram", 1, "shared/access_control.py"),
         ("Sriram", 2, "decision_support/scores.py"), ("Parth", 2, "booking/intake_engine.py"),
         ("Yash", 2, "booking/questionnaire.py"), ("Alvitha", 3, "doctors/doctor_mail.py"),
         ("Nena", 3, "core/security.py"), ("Harsh", 3, "appointments/service.py")]
before = {w: score(M / "results/raw" / f"{w}.meta.json") for w, *_ in FILES}
after = {w: score(M / "results/raw" / f"{w}_v2.meta.json") for w in ("Anmol", "Yash", "Alvitha")}

# Harsh: first-run survivors re-checked with the new tests (as far as time allowed)
hr = [json.loads(l)["c"] for l in (M / "verify_Harsh_v2.jsonl").read_text().splitlines() if l.strip()]
h_n, h_k = len(hr), sum(c == 1 for c in hr)
h_total_surv = before["Harsh"][2]
h_full = h_n >= h_total_surv
hb = before["Harsh"]
if h_full:
    h_after = round(100 * (hb[1] + h_k) / (hb[1] + hb[2]), 1)

lines = ["# DDHT mutation testing: summary", "",
         "Tool: mutmut 3.10 (Python) on the FastAPI backend, pytest + PostgreSQL test database, one mutant at a time. "
         "Each member's own module was mutated and tested only with that member's own test files.", "",
         "Mutation score = killed / (killed + survived + no tests). Timeouts count as caught and are left out of the score.", "",
         "## Results", "",
         "| Member | Group | File (`backend/app/modules/…`) | Mutants tested | Killed | Survived | Score (first run) | Score with added tests |",
         "|---|---|---|---|---|---|---|---|"]
for w, g, f in FILES:
    n, k, s, t, sc = before[w]
    if w in after:
        a = f"**{after[w][4]}%**"
    elif w == "Harsh":
        a = f"**{h_after}%**" if h_full else f"see note ({h_k} of {h_n} re-checked survivors now killed)"
    else:
        a = "–"
    lines.append(f"| {w} | {g} | `{f}` | {n} | {k} | {s} | {sc}% | {a} |")
tk = sum(before[w][1] for w, *_ in FILES); ts = sum(before[w][2] for w, *_ in FILES)
lines += ["", f"**First run overall:** {tk} killed, {ts} survived → **{round(100*tk/(tk+ts),1)}%**", "",
          "## Improving the low scores", "",
          "The survivors showed where tests checked *that* something happened but not *what* it produced "
          "(email text, question labels, the consent screen's doctor list, appointment fields). "
          "New tests were written for those spots (`new_tests/`):", "",
          "| Member | New test file(s) | Before → after |", "|---|---|---|",
          f"| Anmol | `test_mutation_anmol.py` (7 tests) | {before['Anmol'][4]}% → {after['Anmol'][4]}% |",
          f"| Yash | `test_mutation_yash.py` (33 tests) | {before['Yash'][4]}% → {after['Yash'][4]}% |",
          f"| Alvitha | `test_mutation_alvitha.py` | {before['Alvitha'][4]}% → {after['Alvitha'][4]}% |",
          (f"| Harsh | `test_mutation_harsh_1/2/3.py` (96 tests) | {hb[4]}% → {h_after}% |" if h_full else
           f"| Harsh | `test_mutation_harsh_1/2/3.py` (96 tests) | {hb[4]}% first run; {h_n} of his {h_total_surv} surviving mutants re-checked with the new tests so far, {h_k} of them ({round(100*h_k/h_n)}%) are now killed |"),
          "", "All new tests pass on the unchanged code. The 'after' scores were confirmed by re-running every first-run "
          "survivor directly with plain pytest (mutmut's forked runner wrongly reported some database-test mutants as killed, "
          "so its own re-run numbers were not used).", "",
          "Some survivors are *equivalent mutants* (the change cannot alter behaviour, e.g. `dr`→`DR` in a case-insensitive "
          "regex); no test can kill them. They are listed in the new test files' headers.", ""]
(D / "SUMMARY.md").write_text("\n".join(lines))

readme = ["# 6. Mutation testing", "",
          "See **SUMMARY.md** for the results table.", "",
          "## Folder", "",
          "| Path | What |", "|---|---|",
          "| `SUMMARY.md` | Scores for all 9 members, before and after the added tests |",
          "| `reports/before/<Member>_mutation_report.md` | First run: score, where the survivors are, and the diff of every surviving mutant |",
          "| `reports/after/<Member>_after_new_tests.md` | Same file re-tested with the added tests |",
          "| `new_tests/` | The added tests (copy into `full-system/backend/tests/` to use them) |",
          "| `scripts/` | How the runs were done (below) |",
          "| `earlier_trial_full_suite/` | An earlier trial on `decision_support/scores.py` using the whole test suite instead of own tests only |", "",
          "## How it was run", "",
          "1. `scripts/run_one.sh <Member> <backend copy> <test db>` writes a mutmut `setup.cfg` that mutates only that member's "
          "file and runs only that member's tests (`scripts/tests_by_person.json`), runs `mutmut run --max-children 1`, "
          "re-checks crashed mutants with plain pytest (`verify_crashes.py`) and writes the report (`make_reports.py`).",
          "2. Big files were split across several backend copies, each with its own test database (`run_helper.sh` runs a list "
          "of mutants; `finalize_split.py` merges the results).",
          "3. `scripts/chroma_stub/` replaces the Chroma vector-store client during mutation runs only: the real client crashes "
          "in forked processes on macOS, which mutmut uses for every mutant.", ""]
(D / "README.md").write_text("\n".join(readme))
print("written; Harsh full:", h_full, h_n, h_k)
