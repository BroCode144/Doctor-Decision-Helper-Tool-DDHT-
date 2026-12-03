#!/usr/bin/env bash
# Usage: run_helper.sh WHO SRC_BACKEND NAMES_FILE — runs only the listed mutants in a separate copy + DB (second worker for a big file).
who=$1; src=$2; names=$3; sfx=${4:-2}; ROOT="$(cd "$(dirname "$0")"; pwd)"
b=$ROOT/backend_${who}${sfx}; db=ddht_mutation_$(echo $who | tr A-Z a-z)${sfx}
rsync -a --exclude .venv --exclude mutants $src/ $b/ && ln -sfn $ROOT/backend/.venv $b/.venv
createdb $db 2>/dev/null
cd $b && export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES TEST_DATABASE_URL="postgresql+psycopg://$(whoami)@localhost:5432/$db" NO_COLOR=1 PYTHONPATH="$ROOT/chroma_stub"
echo "START helper $who $(wc -l < $names) mutants $(date +%H:%M)"
.venv/bin/mutmut run --max-children 1 $(cat $names) > $ROOT/results/logs/${who}_helper${sfx}.log 2>&1
echo "DONE helper $who exit=$? $(date +%H:%M)"
