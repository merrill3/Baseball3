#!/bin/bash
# R2.3j3b2: one drift run (phase2-r23.md section 2) of the engine checked out in WORKTREE: both ladders (seed 1), seasontest seeds 1-3,
# one-season engine caches of seeds 1-3 (kept in SCR/NAME/s<seed>, for measure.js) with each one's run ledger, then
# `driftcheck.js make` with the three ledgers pooled (their mean). drift.sh WORKTREE NAME -> tools/lib/audit/r23j3b2/out/NAME/.
set -e
WT=$1; NAME=$2; HERE=$(cd "$(dirname "$0")" && pwd); O=$HERE/out/$NAME; SCR=${SCR:-/home/claude/scr}; E=$SCR/$NAME; mkdir -p $O $E
cd "$WT"
node tools/batladder.js --links=both --json=$O/bat.json > $O/bat.txt 2>&1 &
node tools/pitchladder.js --json=$O/pitch.json > $O/pitch.txt 2>&1 &
for s in 1 2 3; do rm -rf $E/s$s; node tools/audit.js engine-cache --seasons=1 --seed=$s --out=$E/s$s > $E/s$s.log 2>&1; done
for s in 1 2 3; do node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E/s$s --json=$E/ledger$s.json > $E/ledger$s.txt 2>&1; done
wait
# the seasons last and alone, so their times (the 90 s cap) are read without other jobs beside them; a failed check is in its text
for s in 1 2 3; do node tools/seasontest.js --seed=$s --json=$O/season$s.json > $O/season$s.txt 2>&1 || true; done
node -e '
const fs = require("fs"), L = [1, 2, 3].map((s) => JSON.parse(fs.readFileSync(process.argv[1] + "/ledger" + s + ".json", "utf8")));
// pooled ledger: every number the mean of the three seasons (each part is runs a team-game; equal team-games a season)
const avg = (xs) => { if (typeof xs[0] === "number") return xs.reduce((a, b) => a + b, 0) / xs.length;
  if (Array.isArray(xs[0])) return xs[0].map((_, i) => avg(xs.map((x) => x[i])));
  if (xs[0] && typeof xs[0] === "object") { const o = {}; for (const k in xs[0]) o[k] = avg(xs.map((x) => x[k])); return o; } return xs[0]; };
fs.writeFileSync(process.argv[2], JSON.stringify(avg(L)) + "\n");' $E $O/ledger.json
cp $E/ledger*.json $O/
node tools/driftcheck.js make --bat=$O/bat.json --pitch=$O/pitch.json --season=$O/season1.json,$O/season2.json,$O/season3.json --ledger=$O/ledger.json --out=$O/run.json > $O/make.txt 2>&1
node $HERE/measure.js $E/s1 $E/s2 $E/s3 --json=$O/measure.json > $O/measure.txt
echo "done $NAME"
