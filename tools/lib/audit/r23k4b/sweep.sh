#!/bin/bash
# R2.3k4b item (c): one lever point at a time, on k4's closest point (B3_K4=resid:1.28). Usage:
#   tools/lib/audit/r23k4b/sweep.sh MLB_CACHE NAME 'K4B_SPEC' [NAME 'K4B_SPEC' ...]
# Each point: engine.js on seeds 1 and 2 (matched share, spreads, zone %, chase %), seasontest seeds 1-3 (runs, BB %, K %, HR, the
# league line), and the run ledger of engine-cache seasons 1-3 pooled (runledger.js, R2.3i's gate). Outputs in out/runs/NAME*.
set -e
H=$(cd "$(dirname "$0")" && pwd); MLB=$1; shift; cd "$H/../../../.."
O=$H/out/runs; mkdir -p $O
export B3_TWEAK=$H/tweak.js B3_K4=resid:1.28
while [ $# -gt 0 ]; do
  N=$1; export B3_K4B=$2; shift 2
  for s in 1 2; do node $H/engine.js --seed=$s --json=$O/$N-s$s.json > $O/$N-s$s.txt 2>&1 & done
  for s in 1 2 3; do node tools/seasontest.js --seed=$s --json=$O/$N-s$s.season.json > $O/$N-s$s.season.txt 2>&1 & done
  E=/tmp/k4b-ecache-$N; rm -rf $E
  (node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$E > $O/$N.ecache.log 2>&1 && node tools/runledger.js --mlb="$MLB" --engine=$E --json=$O/$N.ledger.json > $O/$N.ledger.txt 2>&1; rm -rf $E) &
  wait
  echo "done $N ($B3_K4B)"
done
