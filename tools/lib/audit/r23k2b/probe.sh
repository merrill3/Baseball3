#!/bin/bash
# R2.3k2b: one fit probe, k4d's engine.js (a season of league seed SEED; the tunnel's chase residuals) at B3_K2B settings, with the
# realized norm. Usage: probe.sh OUTDIR NAME "hit,miss,norm[,callW]" [SEED]
H=$(cd "$(dirname "$0")" && pwd); O=$1; N=$2; S=$3; SD=${4:-1}; mkdir -p $O; cd "$H/../../../.."
B3_TWEAK=$H/tweak.js B3_K2B="$S" B3_K2B_NORM=$O/$N-s$SD.norm.json node tools/lib/audit/r23k4d/engine.js --seed=$SD --json=$O/$N-s$SD.json > $O/$N-s$SD.txt 2>&1
echo "$N s$SD $S" >> $O/fit-settings.txt
node -e "const e=require('$O/$N-s$SD.json'),n=require('$O/$N-s$SD.norm.json');console.log('$N', '$S', 'matched', e.tunnel.matched, 'unmatched', e.tunnel.unmatched, 'chase', e.plate.chase_pct.toFixed(2), 'norm', n.norm.toFixed(4))"
