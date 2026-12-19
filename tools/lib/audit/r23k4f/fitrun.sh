#!/bin/bash
# R2.3k4f: one engine.js run (k4d's measure) on the build worktree WT at B3_K4F settings. Usage: fitrun.sh WT OUTDIR NAME SETTINGS [SEED]
H=$(cd "$(dirname "$0")" && pwd); WT=$1; O=$2; N=$3; S=$4; SD=${5:-1}; mkdir -p $O
B3_TWEAK=$H/tweak.js B3_K4F="$S" node $WT/tools/lib/audit/r23k4d/engine.js --seed=$SD --json=$O/$N-s$SD.json > $O/$N-s$SD.txt 2>&1
echo "$N s$SD $S" >> $O/fit-settings.txt
