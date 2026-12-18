#!/bin/bash
# R2.3d4b: one sweep point. point.sh NAME 'BALL.sliceLift=0.0164,SWING.sprayLA=2.0[,...]'
# Three engine seasons (seeds 1-3, tools/audit.js engine-cache) under the point (B3_TWEAK=tools/lib/d1point.js), then the league
# line (r23d4/league.js), fly balls by direction (r23d4/flydir.js) and the curve (r23-ideas/lift.js). Outputs in
# tools/lib/audit/r23d4b/out/NAME.txt; the cache in $SCR (deleted after). Measuring only.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; SET=$2; D=tools/lib/audit/r23d4b/out; SCR=${SCR:-/tmp/claude-0/s/979306853054/scratchpad/ec}; mkdir -p $D $SCR
rm -rf $SCR/$NAME; echo "point: $SET" > $D/$NAME.txt
B3_TWEAK=tools/lib/d1point.js B3_D1="$SET" node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$SCR/$NAME >> $D/$NAME.txt 2>&1
node tools/lib/audit/r23d4/league.js $SCR/$NAME >> $D/$NAME.txt
node tools/lib/audit/r23d4/flydir.js $SCR/$NAME >> $D/$NAME.txt
node tools/lib/audit/r23-ideas/lift.js $SCR/$NAME >> $D/$NAME.txt
rm -rf $SCR/$NAME
