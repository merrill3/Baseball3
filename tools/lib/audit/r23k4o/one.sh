#!/bin/bash
# R2.3k4o: one engine.js run in the scratch worktree. Usage: one.sh WT OUTDIR NAME SEED K4F K4O   (K4F / K4O may be empty)
# The build = k4f's point e (BUILD below); the head = both empty. 'buildfix' = the build with its even / ahead columns put right (fix=1).
WT=$1; O=$2; N=$3; SD=$4; mkdir -p $O
(cd $WT && B3_TWEAK=$WT/tools/lib/audit/r23k4o/tweak.js B3_K4F="$5" B3_K4O="$6" node tools/lib/audit/r23k4o/engine.js --seed=$SD --json=$O/$N-s$SD.json > $O/$N-s$SD.txt 2>&1)
echo "$N s$SD K4F=$5 K4O=$6" >> $O/settings.txt
