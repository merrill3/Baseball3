#!/bin/bash
# R2.3j3b: one point of the fit (the built engine with SWING.depthLoss at strength T, tweak-t.js). sweep.sh T
# seasontest seeds 1-3 (the gate's runs), the engine cache (seeds 1-3) and measure.js on it, into out/sweep/tT.*. The cache is kept in
# $SCR/tT for split.js and the ledger (deleted by hand). T = "built" plays tune.js as it is (no tweak).
set -e
cd "$(dirname "$0")/../../../.."
T=$1; O=tools/lib/audit/r23j3b/out/sweep; SCR=${SCR:-/tmp/j3b}; E=$SCR/t$T; mkdir -p $O $SCR; rm -rf $E
if [ "$T" != built ]; then export B3_TWEAK=tools/lib/audit/r23j3b/tweak-t.js B3_J3B_T=$T; fi
node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$E > $O/t$T.cache.txt 2>&1 &
for s in ${SEEDS:-1 2 3}; do node tools/seasontest.js --seed=$s --json=$O/t$T.season$s.json > $O/t$T.season$s.txt 2>&1; done
wait
unset B3_TWEAK B3_J3B_T
node tools/lib/audit/r23j3b/measure.js $E --json=$O/t$T.measure.json > $O/t$T.measure.txt
echo "done $T"
