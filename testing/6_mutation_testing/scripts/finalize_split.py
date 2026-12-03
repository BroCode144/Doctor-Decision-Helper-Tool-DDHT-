"""Wait until main run + helper run together cover every mutant of WHO's file, then stop both, merge results into
the main meta and run the crash re-check + report. Usage: finalize_split.py WHO MAIN_BACKEND DB PID_TO_STOP...
(PIDs: wrapper first, then the main mutmut.)"""
import json, os, signal, subprocess, sys, time
from pathlib import Path
who, main, db, *pids = sys.argv[1:]
ROOT = Path(__file__).parent
path = {"Yash": "app/modules/booking/questionnaire.py", "Harsh": "app/modules/appointments/service.py", "Parth": "app/modules/booking/intake_engine.py", "Harsh_v2": "app/modules/appointments/service.py"}[who]
mm = Path(main) / "mutants" / (path + ".meta")
hms = [d / "mutants" / (path + ".meta") for d in sorted(ROOT.glob(f"backend_{who}[0-9]"))]
def load(p):
    try: return json.loads(p.read_text())
    except Exception: return None
while True:
    a, bs = load(mm), [load(h) for h in hms]
    if a and all(bs):
        ca, cbs = a["exit_code_by_key"], [b["exit_code_by_key"] for b in bs]
        left = [k for k in ca if ca[k] is None and all(cb.get(k) is None for cb in cbs)]
        if not left: break
    time.sleep(20)
print(f"COVERED {who} {time.strftime('%H:%M')}", flush=True)
for p in pids:
    try: os.kill(int(p), signal.SIGTERM)
    except ProcessLookupError: pass
time.sleep(5)
a = load(mm); ca = a["exit_code_by_key"]
for h in hms:
    for k, v in load(h)["exit_code_by_key"].items():
        if ca.get(k) is None and v is not None: ca[k] = v
mm.write_text(json.dumps(a, indent=4))
print(f"MERGED {who}: {sum(v is None for v in ca.values())} unchecked left", flush=True)
subprocess.run([str(ROOT / "run_one.sh"), who, main, db, "skip"])
