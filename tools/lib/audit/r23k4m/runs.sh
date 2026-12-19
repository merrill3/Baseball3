#!/bin/bash
# R2.3k4m: the (c) / (d) runs, seeds 1 and 2, in the scratch worktree WT (build.patch applied; the tools copied in). Usage: runs.sh WT OUTDIR
# head = no tweak (the build with every key off plays as the head); q2 = k4e's fit point; each part off alone and together, levers kept.
WT=$1; O=$2; mkdir -p $O; Q=set=1,relc=1.35,za=1.7,zb=3,m0=1.33,me=1.16,ma=0.79,mb=1.25
one() { # name seed k4e k4m
  (cd $WT && B3_TWEAK=$WT/tools/lib/audit/r23k4m/tweak.js B3_K4E="$3" B3_K4M="$4" node tools/lib/audit/r23k4m/engine.js --seed=$2 --json=$O/$1-s$2.json > $O/$1-s$2.txt 2>&1); }
if [ "$3" != "l1" ]; then for s in 1 2; do
  ( (cd $WT && node tools/lib/audit/r23k4m/engine.js --seed=$s --json=$O/head-s$s.json > $O/head-s$s.txt 2>&1) &
    one q2 $s "$Q" "" &
    one levers1 $s "set=1,relc=1.35" "" &
    one offtype $s "$Q" "off=type" & wait
    one offspot $s "$Q" "off=spot" &
    one offdrift $s "$Q" "off=drift" &
    one offrelc $s "$Q" "off=relc" &
    one offtypespot $s "$Q" "off=type+spot" & wait
    one offall4 $s "$Q" "off=type+spot+drift+relc" &
    one offlevers $s "$Q" "off=levers" & wait ) 
done; fi
# Added after the first table was read (Claude's default; named in the report): the same parts-off runs at the build's levers at 1
# (set=1,relc=1.35, no zone scale or count multiplier), so the parts' share is also read against the levers-free build's extra misses.
if [ "$3" = "l1" ]; then
for s in 1 2; do
  ( one l1offtype $s "set=1,relc=1.35" "off=type" &
    one l1offtypespot $s "set=1,relc=1.35" "off=type+spot" &
    one l1offall4 $s "set=1,relc=1.35" "off=type+spot+drift+relc" &
    one l1offspot $s "set=1,relc=1.35" "off=spot" & wait
    one l1offdrift $s "set=1,relc=1.35" "off=drift" &
    one l1offrelc $s "set=1,relc=1.35" "off=relc" & wait )
done
fi
