#!/bin/bash
# R2.3r3: one fitting point on seeds 1-2 (state.md 304). Usage: tools/lib/audit/r23r3/fit.sh SCALE BK K3 OUT_DIR
# Sets B3.tune.WP.scale / bk / k3 through B3_TWEAK (nothing written to tune.js) and runs measure.js on seeds 1 and 2.
set -e
S=$1; BK=$2; K3=$3; OUT=$4
mkdir -p "$OUT"
TW="$OUT/tweak.js"
echo "module.exports = (B3) => { const W = B3.tune.WP; W.scale = $S; W.bk = $BK; W.k3 = $K3; };" > "$TW"
for k in 1 2; do
  B3_TWEAK="$TW" node tools/lib/audit/r23r3/measure.js --seeds=$k --out="$OUT/m$k.json" > "$OUT/m$k.txt" &
done
wait
cat "$OUT"/m1.txt "$OUT"/m2.txt
