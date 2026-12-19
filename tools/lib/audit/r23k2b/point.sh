#!/bin/bash
# R2.3k2b (state.md 330): one point's runs (k4d's point.sh, plus callsd.js). Usage:
#   tools/lib/audit/r23k2b/point.sh MLB_CACHE OUTDIR NAME "ENGINE_SEEDS" "SEASON_SEEDS" LEDGER_SEED "CALL_SEEDS" [ladders]
# Play comes from js/ as it stands plus any B3_TWEAK in the environment. Season times come from a separate alone run (time.sh).
set -e
H=$(cd "$(dirname "$0")" && pwd); MLB=$1; O=$2; N=$3; ES=$4; SS=$5; LS=$6; CS=$7; L=$8; cd "$H/../../../.."
mkdir -p $O
run() { "$@" || echo "FAILED: $*" >&2; }
for s in $ES; do run node tools/lib/audit/r23k4d/engine.js --seed=$s --json=$O/$N-s$s.json > $O/$N-s$s.txt 2>&1 & done
for s in $SS; do run node tools/seasontest.js --seed=$s --json=$O/$N-s$s.season.json > $O/$N-s$s.season.txt 2>&1 & done
for s in $CS; do run node $H/callsd.js --seed=$s --json=$O/$N-c$s.call.json > $O/$N-c$s.call.txt 2>&1 & done
if [ -n "$LS" ]; then
  E=/tmp/k2b-ecache-$N-$LS; rm -rf $E
  (node tools/audit.js engine-cache --seasons=3 --seed=$LS --out=$E > $O/$N.ecache.log 2>&1 && node tools/runledger.js --mlb="$MLB" --engine=$E --json=$O/$N-l$LS.ledger.json > $O/$N-l$LS.ledger.txt 2>&1; rm -rf $E) &
fi
if [ "$L" = ladders ]; then
  run node tools/batladder.js --links=both --json=$O/$N.bat.json > $O/$N.bat.txt 2>&1 &
  run node tools/pitchladder.js --json=$O/$N.pitch.json > $O/$N.pitch.txt 2>&1 &
fi
wait
echo "done $N"
