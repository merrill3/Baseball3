#!/bin/sh
# Paired games for many arms (worth12.js), those done skipped.   worthq.sh COPY DIR GAMES RATINGS < lines of ARM LEVERS.json|none SEED     JOBS at a time (4)
export C=$1 O=$2 G=$3 R=$4; xargs -P ${JOBS:-4} -L1 sh -c 'o=$O/w-$0-$2.json; [ -s $o ] || { node tools/lib/audit/r24-04b12/worth12.js $C $1 $G $2 $R > $o.t && mv $o.t $o; }'
