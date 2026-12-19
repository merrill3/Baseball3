#!/bin/bash
# R2.3k4e: one seed-1 engine.js run on the build (the worktree with build.patch applied, WT) at B3_K4E settings. Usage: fitrun.sh WT OUTDIR NAME SETTINGS
H=$(cd "$(dirname "$0")" && pwd); WT=$1; O=$2; N=$3; S=$4
B3_TWEAK=$H/tweak.js B3_K4E="$S" node $WT/tools/lib/audit/r23k4d/engine.js --seed=1 --json=$O/$N-s1.json > $O/$N-s1.txt 2>&1
echo "$N $S" >> $O/fit-settings.txt
