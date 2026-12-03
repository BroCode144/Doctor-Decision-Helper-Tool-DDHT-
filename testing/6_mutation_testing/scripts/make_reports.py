"""Collect mutmut 3 results per target file and write one Markdown report per person + a combined summary.
Run from the backend copy:  ../.venv... python ../make_reports.py <out_dir> [label]
"""
import json, re, subprocess, sys
from collections import Counter
from pathlib import Path

TARGETS = [
    ("Anmol", 1, "app/modules/records/router.py"),
    ("Sahil", 1, "app/modules/records/consent.py"),
    ("Ram", 1, "app/shared/access_control.py"),
    ("Sriram", 2, "app/modules/decision_support/scores.py"),
    ("Parth", 2, "app/modules/booking/intake_engine.py"),
    ("Yash", 2, "app/modules/booking/questionnaire.py"),
    ("Alvitha", 3, "app/modules/doctors/doctor_mail.py"),
    ("Nena", 3, "app/core/security.py"),
    ("Harsh", 3, "app/modules/appointments/service.py"),
    ("Anmol_v2", 1, "app/modules/records/router.py"),
    ("Yash_v2", 2, "app/modules/booking/questionnaire.py"),
    ("Alvitha_v2", 3, "app/modules/doctors/doctor_mail.py"),
    ("Harsh_v2", 3, "app/modules/appointments/service.py"),
]
STATUS = {1: "killed", 3: "killed", 0: "survived", 5: "no tests", 33: "no tests", 34: "skipped", 36: "timeout",
          -24: "timeout", 24: "timeout", 152: "timeout", 255: "timeout", None: "not checked", 37: "killed"}

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
label = sys.argv[2] if len(sys.argv) > 2 else ""
only = sys.argv[3] if len(sys.argv) > 3 else None
TESTS = json.loads((Path(__file__).parent / "tests_by_person.json").read_text())
mutmut = str(Path(".venv/bin/mutmut").resolve())


def show(name):
    r = subprocess.run([mutmut, "show", name], capture_output=True, text=True)
    return r.stdout.strip()


rows = []
for who, g, path in TARGETS:
    saved = out / "raw" / f"{who}.meta.json"
    meta = Path("mutants") / (path + ".meta")
    if only == who and meta.exists():
        saved.parent.mkdir(exist_ok=True); saved.write_text(meta.read_text())
    meta = saved
    if not meta.exists():
        rows.append((who, g, path, None)); continue
    codes = json.loads(meta.read_text())["exit_code_by_key"]
    st = {k: STATUS.get(v, "suspicious") for k, v in codes.items()}
    c = Counter(st.values())
    killed, survived = c["killed"], c["survived"] + c["no tests"]
    score = round(100 * killed / (killed + survived), 1) if killed + survived else None
    rows.append((who, g, path, (len(st), c, score)))
    surv = sorted(k for k, v in st.items() if v in ("survived", "no tests"))
    by_func = Counter(re.sub(r"__mutmut_\d+$", "", k.split(".")[-1]).removeprefix("x_").replace("ǁ", ".") for k in surv)
    md = [f"# Mutation testing report: {who} (Group {g})", "",
          f"**File under test:** `full-system/backend/{path}`  ", "**Tool:** mutmut 3.10 (Python), pytest + PostgreSQL test database, one mutant at a time  ",
          "**Tests used:** " + ", ".join(f"`tests/{t}`" for t in TESTS[who]) + "  ",
          f"**Run:** {label}", "",
          "## Result", "", "| Mutants | Killed | Survived | No tests | Timeout | Other | **Mutation score** |", "|---|---|---|---|---|---|---|",
          f"| {len(st)} | {c['killed']} | {c['survived']} | {c['no tests']} | {c['timeout']} | {len(st)-c['killed']-c['survived']-c['no tests']-c['timeout']} | **{score}%** |", "",
          "Mutation score = killed / (killed + survived + no tests). Timeouts are counted as caught (the mutant broke the program) and left out of the score.",
          "Mutants that crashed mutmut's own test runner (for example by breaking the app at import time) were re-run one by one with plain pytest and the same tests, and counted as killed only when pytest failed.", ""]
    if surv:
        md += ["## Where the survivors are", "", "| Function | Surviving mutants |", "|---|---|"]
        md += [f"| `{f}` | {n} |" for f, n in by_func.most_common()]
        md += ["", "## Every surviving mutant (the change mutmut made and no test noticed)", ""]
        for k in surv:
            md += [f"### `{k.split('.')[-1]}` ({st[k]})", "", "```diff", show(k), "```", ""]
    else:
        md += ["Every mutant was killed.", ""]
    if only == who:
        (out / f"{who}_mutation_report.md").write_text("\n".join(md))

s = ["# DDHT combined mutation testing summary", "", f"Run: {label}", "",
     "| Person | Group | File | Mutants | Killed | Survived | No tests | Timeout | Score |", "|---|---|---|---|---|---|---|---|---|"]
for who, g, path, r in rows:
    if r is None:
        s.append(f"| {who} | {g} | `{path}` | not run | | | | | |"); continue
    n, c, score = r
    s.append(f"| {who} | {g} | `{path}` | {n} | {c['killed']} | {c['survived']} | {c['no tests']} | {c['timeout']} | **{score}%** |")
tk = sum(r[1]["killed"] for *_, r in rows if r); ts = sum(r[1]["survived"] + r[1]["no tests"] for *_, r in rows if r)
s += ["", f"**Overall:** {tk} killed, {ts} survived → **{round(100*tk/(tk+ts),1) if tk+ts else '-'}%**", ""]
(out / "SUMMARY.md").write_text("\n".join(s))
print("\n".join(s))
