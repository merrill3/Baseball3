#!/bin/bash
# R2.3j3b3: one point. point.sh NAME "VAR=val ..." ["SEEDS"]: one-season engine caches of the seeds (1 2 3 by default) of the engine
# checked out in $WT (this repo by default) under tweak.js with the given B3_* variables, then r23j3b2/measure.js (reads only, the one
# yardstick, fix (c)) on them -> out/$SUB/NAME.{json,txt} (SUB=pts by default). Caches in $SCR/NAME, deleted unless KEEP=1.
set -e
H=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$H/../../../.." && pwd)
NAME=$1; VARS=$2; SEEDS=${3:-1 2 3}
WT=${WT:-$REPO}; SCR=${SCR:-/home/claude/scr}; SUB=${SUB:-pts}
O=$H/out/$SUB; E=$SCR/$NAME; mkdir -p $O $E
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-4} -I{} sh -c "cd $WT && rm -rf $E/s{} && env $VARS B3_TWEAK=$H/tweak.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$E/s{} > $E/s{}.log 2>&1"
node $REPO/tools/lib/audit/r23j3b2/measure.js $(for k in $SEEDS; do echo $E/s$k; done) --json=$O/$NAME.json > $O/$NAME.txt
echo "vars: $VARS; seeds $SEEDS; engine $(cd $WT && git rev-parse --short HEAD)$(cd $WT && git diff --quiet -- js || echo '+dirty')" >> $O/$NAME.txt
[ "$KEEP" = 1 ] || rm -rf $E
echo "done $NAME"
