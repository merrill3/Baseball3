#!/bin/sh
# path14.js for many settings, those done skipped.   path14.sh COPY DIR GAMES < lines of NAME LEVERS.json START      4 at a time
export C=$1 O=$2 G=$3; mkdir -p $O; xargs -P ${JOBS:-4} -L1 sh -c 'f=$O/$0-$2.json; [ -s $f ] || { node tools/lib/audit/r24-04b14/path14.js $C $1 $G $2 > $f.t && mv $f.t $f; }'
