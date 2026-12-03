"""Re-check, with plain pytest (no mutmut fork runner), every mutant that SURVIVED the first run, against the new
test set. Adding tests can only kill more mutants, so the first run's killed mutants stay killed.
Usage (from M/): python verify_parallel.py WHO_V2 BACKEND_V2 FIRST_RUN_META TARGET_PATH WORKERS"""
import json, os, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

who, bdir, first_meta, path, nw = sys.argv[1], Path(sys.argv[2]).resolve(), sys.argv[3], sys.argv[4], int(sys.argv[5])
ROOT = Path(__file__).parent.resolve()
first = json.load(open(first_meta))["exit_code_by_key"]
todo = [k for k, v in first.items() if v in (0, 5, 33)]
log = ROOT / f"verify_{who}.jsonl"
prev = {}
if log.exists():
    for line in log.read_text().splitlines():
        if line.strip():
            d = json.loads(line); prev[d["k"]] = d["c"]
todo_all = todo
todo = [k for k in todo if k not in prev]
stats = json.load(open(bdir / "mutants" / "mutmut-stats.json"))["tests_by_mangled_function_name"]
user = os.environ.get("USER") or subprocess.run(["whoami"], capture_output=True, text=True).stdout.strip()
dbs = [f"ddht_verify_{who.lower()}_{i}" for i in range(nw)]
for d in dbs:
    subprocess.run(["createdb", d], capture_output=True)
free = list(dbs); lock = threading.Lock(); res = {}; done = [0]


def run(k):
    with lock:
        db = free.pop()
    try:
        fn = k.rsplit("__mutmut_", 1)[0]
        tests = sorted(stats.get(fn, []))
        if not tests:
            return k, 33
        env = dict(os.environ, MUTANT_UNDER_TEST=k, PYTHONPATH=str(ROOT / "chroma_stub"),
                   TEST_DATABASE_URL=f"postgresql+psycopg://{user}@localhost:5432/{db}",
                   OBJC_DISABLE_INITIALIZE_FORK_SAFETY="YES")
        try:
            r = subprocess.run([str(bdir / ".venv/bin/python"), "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider",
                                "-W", "ignore", *tests], cwd=bdir / "mutants", env=env, capture_output=True, timeout=600)
            return k, (0 if r.returncode == 0 else 1)
        except subprocess.TimeoutExpired:
            return k, 36
    finally:
        with lock:
            free.append(db); done[0] += 1
            if done[0] % 25 == 0:
                print(f"{who}: {done[0]}/{len(todo)}", flush=True)


with ThreadPoolExecutor(nw) as ex:
    for k, c in ex.map(run, todo):
        res[k] = c
        with open(log, "a") as fh:
            fh.write(json.dumps({"k": k, "c": c}) + "\n")
res.update(prev)
todo = todo_all
final = {k: (1 if v in (1, 3) else v) for k, v in first.items()}
final.update(res)
mp = bdir / "mutants" / (path + ".meta")
meta = json.load(open(mp)); meta["exit_code_by_key"] = final
mp.write_text(json.dumps(meta, indent=4))
k = sum(v == 1 for v in final.values()); s = sum(v in (0, 5, 33) for v in final.values())
print(f"VERIFIED {who}: re-checked {len(todo)} first-run survivors -> killed {sum(v==1 for v in res.values())}, "
      f"still survive {sum(v in (0,33) for v in res.values())}; score {round(100*k/(k+s),1)}%", flush=True)
