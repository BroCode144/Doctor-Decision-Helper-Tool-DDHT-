"""Run mutmut's mutants one pytest process each (no fork).

mutmut 3 normally forks a worker per mutant. On macOS that worker crashes (every mutant
shows as "segfault"), so this script does the same job without forking: it sets
MUTANT_UNDER_TEST=<mutant name> and runs pytest in backend/mutants/.
  pytest fails  -> mutant KILLED   (tests caught the change)
  pytest passes -> mutant SURVIVED (tests missed it)
  too slow      -> TIMEOUT         (counted as killed, like mutmut does)

Usage (after `mutmut run` has created backend/mutants/):
  python run_mutants.py <name> -k "<pytest -k expression>" <test files...>
"""

import argparse
import os
import subprocess
import time
import queue
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
BACKEND = (HERE / "../../full-system/backend").resolve()
PY = str(BACKEND / ".venv/bin/python")
MUTMUT = str(BACKEND / ".venv/bin/mutmut")


def mutant_names() -> list[str]:
    out = subprocess.run([MUTMUT, "results", "--all", "true"], cwd=BACKEND, capture_output=True, text=True).stdout
    return [line.split(":")[0].strip() for line in out.splitlines() if ": " in line]


# Each parallel worker gets its own copy of the test database (ddht_test_m1..m6,
# made with `createdb -T ddht_test ddht_test_mN`), so tests that use the database
# can run side by side without "duplicate key" errors.
_dbs: "queue.Queue[str]" = queue.Queue()
_local = threading.local()


def _db_url() -> str:
    if not hasattr(_local, "db"):
        _local.db = _dbs.get()
    return f"postgresql+psycopg://{os.environ.get('USER', 'postgres')}@localhost:5432/{_local.db}"


def run_one(name: str, tests: list[str], k: str | None, timeout: int) -> str:
    cmd = [PY, "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider", *tests]
    if k:
        cmd += ["-k", k]
    env = {**os.environ, "MUTANT_UNDER_TEST": name, "TEST_DATABASE_URL": _db_url()}
    try:
        r = subprocess.run(cmd, cwd=BACKEND / "mutants", env=env, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "timeout"
    return "killed" if r.returncode != 0 else "survived"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", help="short name for the output files, e.g. scores")
    ap.add_argument("tests", nargs="+")
    ap.add_argument("-k", default=None)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=60)
    a = ap.parse_args()
    for i in range(1, a.jobs + 2):  # +1 for the forced-failure check
        _dbs.put(f"ddht_test_m{i}")

    # sanity check: with every mutated function forced to fail, the tests must fail
    check = ThreadPoolExecutor(1).submit(run_one, "fail", a.tests, a.k, a.timeout).result()
    if check != "killed":
        raise SystemExit("The tests do not reach the mutated file (forced failure did not fail). Check the test files / -k.")

    names = mutant_names()
    start = time.time()
    with ThreadPoolExecutor(a.jobs) as pool:
        results = list(pool.map(lambda n: (n, run_one(n, a.tests, a.k, a.timeout)), names))
    secs = round(time.time() - start)

    counts = {s: sum(1 for _, r in results if r == s) for s in ("killed", "survived", "timeout")}
    total = len(results)
    score = 100 * (counts["killed"] + counts["timeout"]) / total if total else 0

    (HERE / f"{a.name}_mutant_results.txt").write_text("".join(f"{n}: {r}\n" for n, r in results))
    with open(HERE / f"{a.name}_survivors.txt", "w") as f:
        for n, r in results:
            if r == "survived":
                diff = subprocess.run([MUTMUT, "show", n], cwd=BACKEND, capture_output=True, text=True).stdout
                f.write(f"===== {n}\n{diff}\n")

    summary = (f"Tests:    {' '.join(a.tests)}" + (f"  (-k \"{a.k}\")" if a.k else "") + "\n"
               f"Mutants:  {total}\nKilled:   {counts['killed']}\nTimeout:  {counts['timeout']} (counted as killed)\n"
               f"Survived: {counts['survived']}\nScore:    {score:.1f} %\nTime:     {secs}s\n")
    (HERE / f"{a.name}_summary.txt").write_text(summary)
    print(summary)


if __name__ == "__main__":
    main()
