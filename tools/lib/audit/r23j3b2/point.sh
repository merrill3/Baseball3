#!/bin/bash
# R2.3j3b2: one fit point. point.sh NAME DD OF GO ["SEEDS"]: one-season engine caches (seeds 4-7 by default, the fit's seeds) under
# tweak.js with SWING.depthDeep DD, BALL.ofDeep OF, BALL.grassOn GO, then measure.js on them -> out/fit/NAME.{json,txt}.
# Caches in $SCR/fit/NAME (deleted after measuring unless KEEP=1).
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; export B3_DD=$2 B3_OF=$3 B3_GO=$4; SEEDS=${5:-4 5 6 7}
H=tools/lib/audit/r23j3b2; O=$H/out/fit; SCR=${SCR:-/home/claude/scr}; E=$SCR/fit/$NAME; mkdir -p $O $E
export B3_TWEAK=$H/tweak.js
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-4} -I{} sh -c "rm -rf $E/s{}; node tools/audit.js engine-cache --seasons=1 --seed={} --out=$E/s{} > $E/s{}.log 2>&1"
unset B3_TWEAK
node $H/measure.js $(for k in $SEEDS; do echo $E/s$k; done) --json=$O/$NAME.json > $O/$NAME.txt
echo "dd $B3_DD of $B3_OF go $B3_GO seeds $SEEDS" >> $O/$NAME.txt
[ "$KEEP" = 1 ] || rm -rf $E
echo "done $NAME"
