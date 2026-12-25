#!/bin/sh
# Many settings through toss.js on the same balls.   levers.sh COPY OUT_DIR STEP < lines of NAME LEVERS_JSON     JOBS at a time (2); those done skipped
export C=$1 O=$2 N=$3; mkdir -p $O; while read n j; do echo "$j" > $O/$n.json; echo $n; done | xargs -P ${JOBS:-2} -I{} sh -c '[ -s $O/{}.bip ] || node tools/lib/audit/r24-04b13/toss.js $C $O/{}.json $S/mlb.f32 $O/{}.bip 0 $N'
