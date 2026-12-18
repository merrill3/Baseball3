#!/bin/bash
# R2.3k4d (state.md 310): one point's runs, k4c's point.sh with this packet's engine.js (adds zone % and BB % by count group).
# Usage: tools/lib/audit/r23k4d/point.sh MLB_CACHE OUTDIR NAME "ENGINE_SEEDS" "SEASON_SEEDS" LEDGER_SEED [ladders]
#   e.g. point.sh $CACHE out before "1 2" "1 2 3" 1 ladders       (the noise check: point.sh $CACHE out/noise h "4" "4" 4)
# Play comes from js/ as it stands plus any B3_TWEAK / B3_K4D in the environment. Season times are read from a separate,
# alone run (time.sh), not from these parallel runs.
set -e
H=$(cd "$(dirname "$0")" && pwd); MLB=$1; O=$2; N=$3; ES=$4; SS=$5; LS=$6; L=$7; cd "$H/../../../.."
mkdir -p $O
run() { "$@" || echo "FAILED: $*" >&2; }
for s in $ES; do run node $H/engine.js --seed=$s --json=$O/$N-s$s.json > $O/$N-s$s.txt 2>&1 & done
for s in $SS; do run node tools/seasontest.js --seed=$s --json=$O/$N-s$s.season.json > $O/$N-s$s.season.txt 2>&1 & done
if [ -n "$LS" ]; then
  E=/tmp/k4d-ecache-$N-$LS; rm -rf $E
  (node tools/audit.js engine-cache --seasons=3 --seed=$LS --out=$E > $O/$N.ecache.log 2>&1 && node tools/runledger.js --mlb="$MLB" --engine=$E --json=$O/$N-l$LS.ledger.json > $O/$N-l$LS.ledger.txt 2>&1; rm -rf $E) &
fi
if [ "$L" = ladders ]; then
  run node tools/batladder.js --links=both --json=$O/$N.bat.json > $O/$N.bat.txt 2>&1 &
  run node tools/pitchladder.js --json=$O/$N.pitch.json > $O/$N.pitch.txt 2>&1 &
fi
wait
echo "done $N"
