#!/bin/bash
# R2.3d1 (the launch-and-soft sweep): one job of the grid, played at a point through tools/lib/d1point.js (B3_TWEAK).
# Usage: tools/d1sweep.sh OUTDIR NAME POINT KIND [SEED]
#   POINT  as d1point.js reads it, e.g. share=0.5,soft=1 or share=1,soft=0.89,offLoss=0.37
#   KIND   season (seasontest.js --seed=SEED --json), bat (batladder.js --links=on, seed SEED), pitch (pitchladder.js, seed 1)
# Writes OUTDIR/NAME/{season-S,bat[-S],pitch}.{json,log} and a line in OUTDIR/done.log. The grid ran it through
# xargs -P4 (Claude's default): 10 points x (seasons 1-3, batter ladders seeds 1-2, pitch ladder), then the holds' seasons.
set -u
cd "$(dirname "$0")/.."
D=$1; N=$2; P=$3; K=$4; S=${5:-1}
O=$D/$N; mkdir -p "$O"
export B3_TWEAK=tools/lib/d1point.js B3_D1="$P"
t0=$(date +%s)
case $K in
  season) node tools/seasontest.js --seed="$S" --json="$O/season-$S.json" > "$O/season-$S.log" 2>&1 ;;
  bat) if [ "$S" = 1 ]; then node tools/batladder.js --links=on --json="$O/bat.json" > "$O/bat.log" 2>&1
       else node tools/batladder.js --links=on --seed="$S" --json="$O/bat-$S.json" > "$O/bat-$S.log" 2>&1; fi ;;
  pitch) node tools/pitchladder.js --json="$O/pitch.json" > "$O/pitch.log" 2>&1 ;;
esac
echo "$N $K $S rc=$? $(( $(date +%s) - t0 ))s" >> "$D/done.log"
