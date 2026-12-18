#!/bin/bash
# R2.3k4c (state.md 301): one point's runs. Usage: tools/lib/audit/r23k4c/point.sh MLB_CACHE OUTDIR NAME [ladders]
# Play comes from js/ as it stands (apply build.patch first for the build) plus any B3_TWEAK in the environment (r23k4c/tweak.js: relt / relc / zone scale
# overrides for the fit). Each point: k4b's engine.js on seeds 1 and 2 (the H3 matched share, the scatter and pair spreads with
# the term correlations, k4's spots, zone %, chase %, k2's tunnel chase), seasontest seeds 1-3 (the league line), the run ledger
# (engine-cache seasons on seeds 1-3 against cache v2), and with 'ladders' both ladders on seed 1 and tools/driftcheck.js make.
set -e
H=$(cd "$(dirname "$0")" && pwd); MLB=$1; O=$2; N=$3; L=$4; cd "$H/../../../.."
mkdir -p $O
run() { "$@" || echo "FAILED: $*" >&2; }
for s in 1 2; do run node tools/lib/audit/r23k4b/engine.js --seed=$s --json=$O/$N-s$s.json > $O/$N-s$s.txt 2>&1 & done
for s in 1 2; do run node tools/seasontest.js --seed=$s --json=$O/$N-s$s.season.json > $O/$N-s$s.season.txt 2>&1 & done
wait
E=/tmp/k4c-ecache-$N; rm -rf $E
run node tools/seasontest.js --seed=3 --json=$O/$N-s3.season.json > $O/$N-s3.season.txt 2>&1 &
(node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$E > $O/$N.ecache.log 2>&1 && node tools/runledger.js --mlb="$MLB" --engine=$E --json=$O/$N.ledger.json > $O/$N.ledger.txt 2>&1; rm -rf $E) &
if [ "$L" = ladders ]; then
  run node tools/batladder.js --links=both --json=$O/$N.bat.json > $O/$N.bat.txt 2>&1 &
  run node tools/pitchladder.js --json=$O/$N.pitch.json > $O/$N.pitch.txt 2>&1 &
fi
wait
if [ "$L" = ladders ]; then
  node tools/driftcheck.js make --bat=$O/$N.bat.json --pitch=$O/$N.pitch.json --season=$O/$N-s1.season.json,$O/$N-s2.season.json,$O/$N-s3.season.json --ledger=$O/$N.ledger.json --out=$O/$N.drift.json > $O/$N.drift.txt 2>&1 || echo "driftcheck make failed" >&2
fi
echo "done $N"
