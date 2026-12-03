#!/usr/bin/env bash
# Mutation testing for ONE backend file (mutmut 3 + our no-fork runner).
#
# Usage:
#   ./run_mutation.sh <short name> <file to mutate> "<pytest -k expression or empty>" <test file> [more test files...]
# Example:
#   ./run_mutation.sh scores app/modules/decision_support/scores.py "pce or egfr or fib4 or anaemia or hba1c or glucose" \
#       tests/test_decision_support.py tests/test_decision_support_more.py
#
# Paths are relative to full-system/backend. Results go next to this script:
#   <name>_summary.txt, <name>_mutant_results.txt, <name>_survivors.txt
#
# Why it is done this way:
#  - mutmut copies the code into backend/mutants/ and changes only the target file there.
#    Every other app file is copied too, but NOT the target (or the original would overwrite
#    the mutated copy and nothing would really be tested).
#  - mutmut's own runner forks a worker per mutant, and on macOS every worker crashes
#    ("segfault"). So mutmut is only used to MAKE the mutants; run_mutants.py then runs
#    pytest once per mutant (MUTANT_UNDER_TEST=<mutant>) without forking.
#  - The tests share a Postgres test database, so each parallel worker uses its own copy
#    (ddht_test_m1..m7, made from ddht_test with `createdb -T ddht_test ddht_test_mN`).
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
BACKEND="$(cd "$HERE/../../full-system/backend" && pwd)"
NAME="${1:?short name}"; TARGET="${2:?file to mutate}"; K="${3-}"; shift 3
[ "$#" -ge 1 ] || { echo "give at least one test file"; exit 1; }

cd "$BACKEND"
[ -f "$TARGET" ] || { echo "not found: $TARGET"; exit 1; }
.venv/bin/python -m pip show mutmut >/dev/null 2>&1 || .venv/bin/pip install -q "mutmut==3.3.1"
for i in 1 2 3 4 5 6 7; do psql -lqt | cut -d'|' -f1 | grep -qw "ddht_test_m$i" || createdb -T ddht_test "ddht_test_m$i"; done

# --- setup.cfg: mutate only TARGET, copy everything else -------------------
DIR="$(dirname "$TARGET")"
{
  echo "[mutmut]"
  echo "paths_to_mutate = $TARGET"
  echo "tests_dir ="
  for t in "$@"; do echo "    $t"; done
  echo "also_copy ="
  echo "    .env"
  p="$DIR"
  while [ "$p" != "." ]; do
    parent="$(dirname "$p")"
    [ "$parent" = "." ] && break
    for e in "$parent"/*; do
      b="$(basename "$e")"
      [ "$b" = "__pycache__" ] && continue
      case "$p" in "$e"|"$e"/*) continue ;; esac
      echo "    $e"
    done
    p="$parent"
  done
  for e in "$DIR"/*; do
    b="$(basename "$e")"
    [ "$b" = "__pycache__" ] || [ "$e" = "$TARGET" ] || echo "    $e"
  done
} | awk '!seen[$0]++' > setup.cfg

# --- 1. make the mutants (mutmut's own run step crashes on macOS; that is expected) ---
rm -rf mutants
.venv/bin/mutmut run --max-children 1 "__no_such_mutant__" > /dev/null 2>&1 || true

# --- 2. run them -----------------------------------------------------------------------
ARGS=("$NAME" "$@")
[ -n "$K" ] && ARGS+=(-k "$K")
.venv/bin/python "$HERE/run_mutants.py" "${ARGS[@]}"
{ echo "File:     $TARGET"; cat "$HERE/${NAME}_summary.txt"; } > "$HERE/${NAME}_summary.tmp" && mv "$HERE/${NAME}_summary.tmp" "$HERE/${NAME}_summary.txt"
