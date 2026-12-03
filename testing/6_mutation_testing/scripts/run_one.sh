#!/usr/bin/env bash
# Usage: run_one.sh WHO BACKEND_DIR DB_NAME [skip_run]
# Runs mutmut on WHO's file in its own backend copy and its own test database, then re-checks crashes and writes the report.
who=$1; bdir=$2; db=$3; skip=$4
ROOT="$(cd "$(dirname "$0")"; pwd)"; cd "$bdir"
OUT=$ROOT/results; mkdir -p $OUT/logs
export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES TEST_DATABASE_URL="postgresql+psycopg://$(whoami)@localhost:5432/$db" NO_COLOR=1 PYTHONPATH="$ROOT/chroma_stub"
path=$(python3 -c "import re;s=open('$ROOT/make_reports.py').read();print(re.search(r'\(\"$who\", \d, \"([^\"]+)\"',s).group(1))")
if [ -z "$skip" ]; then
  tests=$(python3 -c "import json;print('\n'.join('    tests/'+t for t in json.load(open('$ROOT/tests_by_person.json'))['$who']))")
  printf "[mutmut]\nsource_paths = app/\nonly_mutate = %s\nalso_copy =\n    alembic/\n    alembic.ini\n    pytest.ini\n    .env\npytest_add_cli_args_test_selection =\n%s\n" "$path" "$tests" > setup.cfg
  rm -rf mutants
  echo "START $who $path $(date +%H:%M)"
  .venv/bin/mutmut run --max-children 1 > $OUT/logs/$who.log 2>&1
  echo "DONE $who exit=$? $(date +%H:%M)"
fi
.venv/bin/python $ROOT/verify_crashes.py $path $who >> $OUT/logs/$who.log 2>&1
.venv/bin/python $ROOT/make_reports.py $OUT "3 Dec 2026, mutmut 3.10, own tests only" $who > /dev/null 2>&1 && echo "REPORT $who $(grep -m1 -o '\*\*[0-9.]*%\*\*' $OUT/${who}_mutation_report.md)" || echo "REPORT FAILED $who"
