#!/bin/bash
# R2.3j3b: the closest point's remaining measures and the sweep's missing seeds (run once; outputs in out/). Reads only.
cd "$(dirname "$0")/../../../.."
A=tools/lib/audit; R=$A/r23j3b; O=$R/out; SCR=${SCR:-/tmp/j3b}
# 1. the sweep's other points: measure.js on their caches, seasontest seeds 2-3 under the tweak
for T in 0.5 1; do
  node $R/measure.js $SCR/t$T --json=$O/sweep/t$T.measure.json > $O/sweep/t$T.measure.txt
  for s in 2 3; do B3_TWEAK=$R/tweak-t.js B3_J3B_T=$T node tools/seasontest.js --seed=$s --json=$O/sweep/t$T.season$s.json > $O/sweep/t$T.season$s.txt 2>&1; done &
done
# 2. the closest point (tune.js at t = 0, no tweak): both ladders, the ledger check, the drift run, the low tercile's cells
mkdir -p $O/closest
node tools/batladder.js --links=both --json=$O/closest/bat.json > $O/closest/bat.txt 2>&1 &
node tools/pitchladder.js --json=$O/closest/pitch.json > $O/closest/pitch.txt 2>&1 &
node $A/r23j3f/cells.js --mlb=$HOME/b3-audit/cache --engine=t0=$SCR/t0 --json=$O/judge/cells-t0.json > $O/judge/cells-t0.txt 2>&1
wait
node $R/ledgercheck.js $O/before/ledger.json $O/judge/ledger-t0.json --json=$O/judge/ledgercheck-t0.json > $O/judge/ledgercheck-t0.txt
cp $O/sweep/t0.season1.json $O/closest/season1.json; cp $O/sweep/t0.season2.json $O/closest/season2.json; cp $O/sweep/t0.season3.json $O/closest/season3.json
cp $O/judge/ledger-t0.json $O/closest/ledger.json
node tools/driftcheck.js make --bat=$O/closest/bat.json --pitch=$O/closest/pitch.json --season=$O/closest/season1.json,$O/closest/season2.json,$O/closest/season3.json --ledger=$O/closest/ledger.json --out=$O/closest/run.json > $O/closest/make.txt 2>&1
node tools/driftcheck.js $O/before/run.json $O/closest/run.json --skip-time > $O/closest/drift-vs-before.txt 2>&1
node tools/driftcheck.js tools/lib/audit/drift/base-r23.json $O/closest/run.json --skip-time > $O/closest/drift-vs-base.txt 2>&1
# 3. the paired Lift worth (j3d's split.js), seeds 1 and 2, at the closest point
for s in 1 2; do node $A/r23j3d/split.js --seed=$s --json=$O/judge/paired-t0.s$s.json > $O/judge/paired-t0.s$s.txt 2>&1 & done
wait
echo done > $O/rest-done
