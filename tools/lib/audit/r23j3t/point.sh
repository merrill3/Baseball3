#!/bin/bash
# R2.3j3t part (c): one sweep point. point.sh NAME "VAR=val VAR=val" [SEEDS]: one-season engine caches of the seeds (1 2 3 by default)
# in the scratch worktree $WT (the closest point + scratch-hook.patch) under tweak.js with the given variables, then measure.js
# (tools/lib/audit/r23j3b2, reads only) on them -> out/sweep/NAME.{json,txt}. Caches go in $SCR/NAME and are deleted after.
set -e
H=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$H/../../../.." && pwd)
NAME=$1; VARS=$2; SEEDS=${3:-1 2 3}
WT=${WT:?set WT to the scratch worktree}; SCR=${SCR:?set SCR to a scratch folder}
O=$H/out/sweep; E=$SCR/$NAME; mkdir -p $O $E
cp $H/tweak.js $WT/tools/lib/audit/r23j3t/tweak.js 2>/dev/null || { mkdir -p $WT/tools/lib/audit/r23j3t; cp $H/tweak.js $WT/tools/lib/audit/r23j3t/; }
for k in $SEEDS; do echo $k; done | xargs -P ${B3_JOBS:-3} -I{} sh -c "cd $WT && rm -rf $E/s{} && env $VARS B3_TWEAK=tools/lib/audit/r23j3t/tweak.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$E/s{} > $E/s{}.log 2>&1"
node $REPO/tools/lib/audit/r23j3b2/measure.js $(for k in $SEEDS; do echo $E/s$k; done) --json=$O/$NAME.json > $O/$NAME.txt
echo "vars: $VARS; seeds $SEEDS" >> $O/$NAME.txt
[ "$KEEP" = 1 ] || rm -rf $E
echo "done $NAME"
