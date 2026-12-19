#!/bin/bash
# R2.3j3b3: a judged run of the engine checked out in $WT (this repo by default) under tweak.js with VARS: one-season engine caches of
# SEEDS (kept in $SCR/NAME/s<seed>), each one's run ledger against cache v2, seasontest on each seed (the league line for the drift
# check), the ladders (seed 1) when LADDERS=1, and measure.js on the caches.
#   run.sh NAME "VARS" "SEEDS"  -> out/runs/NAME/
set -e
H=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$H/../../../.." && pwd)
NAME=$1; VARS=$2; SEEDS=$3
WT=${WT:-$REPO}; SCR=${SCR:-/home/claude/scr}; O=$H/out/runs/$NAME; E=$SCR/$NAME; mkdir -p $O $E
cd $WT
echo "vars: $VARS; seeds $SEEDS; engine $(git rev-parse --short HEAD)$(git diff --quiet -- js || echo '+dirty')" > $O/info.txt
if [ "$LADDERS" = 1 ]; then
  env $VARS B3_TWEAK=$H/tweak.js node tools/batladder.js --links=both --json=$O/bat.json > $O/bat.txt 2>&1 &
  env $VARS B3_TWEAK=$H/tweak.js node tools/pitchladder.js --json=$O/pitch.json > $O/pitch.txt 2>&1 &
fi
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-4} -I{} sh -c "rm -rf $E/s{} && env $VARS B3_TWEAK=$H/tweak.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$E/s{} > $E/s{}.log 2>&1"
for k in $SEEDS; do echo $k; done | xargs -P 2 -I{} sh -c "node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E/s{} --json=$O/ledger{}.json > $O/ledger{}.txt 2>&1"
wait
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-4} -I{} sh -c "env $VARS B3_TWEAK=$H/tweak.js node tools/seasontest.js --seed={} --json=$O/season{}.json > $O/season{}.txt 2>&1 || true"
node $REPO/tools/lib/audit/r23j3b2/measure.js $(for k in $SEEDS; do echo $E/s$k; done) --json=$O/measure.json > $O/measure.txt
echo "done $NAME"
