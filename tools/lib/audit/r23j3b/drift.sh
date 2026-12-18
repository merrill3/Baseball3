#!/bin/bash
# R2.3j3b: one drift run (docs/overhaul/phase2-r23.md section 2): both ladders (seed 1), seasontest seeds 1-3, the engine cache
# (seeds 1-3) and its run ledger, then `driftcheck.js make`. drift.sh NAME -> tools/lib/audit/r23j3b/out/NAME/ (run.json and the parts).
# Plays today's js/ and tune.js (no tweak). The cache goes to $SCR/NAME-cache and is deleted after the ledger.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; O=tools/lib/audit/r23j3b/out/$NAME; SCR=${SCR:-/tmp/j3b}; E=$SCR/$NAME-cache; mkdir -p $O $SCR
node tools/batladder.js --links=both --json=$O/bat.json > $O/bat.txt 2>&1 &
node tools/pitchladder.js --json=$O/pitch.json > $O/pitch.txt 2>&1 &
(node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$E > $O/cache.txt 2>&1 && \
 node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$O/ledger.json > $O/ledger.txt 2>&1 && rm -rf $E) &
for s in 1 2 3; do node tools/seasontest.js --seed=$s --json=$O/season$s.json > $O/season$s.txt 2>&1; done
wait
node tools/driftcheck.js make --bat=$O/bat.json --pitch=$O/pitch.json --season=$O/season1.json,$O/season2.json,$O/season3.json --ledger=$O/ledger.json --out=$O/run.json
echo "done $NAME"
