"""Re-check mutants that mutmut recorded with a crash code (e.g. -5 = signal 5).
Each one is run directly with pytest (the person's own tests, stop at first failure):
pytest fails -> killed (exit 1), pytest passes -> survived (exit 0). Updates the .meta in mutants/.
Usage (from backend/): python ../verify_crashes.py <path/of/target.py> <person>
"""
import json, os, subprocess, sys
from pathlib import Path

target, who = sys.argv[1], sys.argv[2]
tests = ["tests/" + t for t in json.load(open(Path(__file__).parent / "tests_by_person.json"))[who]]
meta_p = Path("mutants") / (target + ".meta")
meta = json.loads(meta_p.read_text())
codes = meta["exit_code_by_key"]
odd = [k for k, v in codes.items() if v not in (0, 1, 3, 5, 33, 34, 36, 24, -24, 152, 255, None)]
env = dict(os.environ, MUTANT_UNDER_TEST="")
fixed = {"killed": 0, "survived": 0}
for k in odd:
    env["MUTANT_UNDER_TEST"] = k
    try:
        r = subprocess.run([str(Path(".venv/bin/python").resolve()), "-m", "pytest", "-x", "-q", "-p", "no:cacheprovider", *tests],
                           cwd="mutants", env=env, capture_output=True, text=True, timeout=300)
        rc = r.returncode
    except subprocess.TimeoutExpired:
        rc = 36
    codes[k] = 0 if rc == 0 else (36 if rc == 36 else 1)
    fixed["survived" if rc == 0 else "killed"] += 1
meta_p.write_text(json.dumps(meta, indent=4))
print(f"{who}: re-checked {len(odd)} crashed mutants directly -> {fixed}")
