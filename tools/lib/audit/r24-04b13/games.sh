#!/bin/sh
# Seasons for reading only (balls in play and pitches recorded), JOBS at a time (3), those done skipped.   games.sh OUT_DIR COPY < lines of ARM LEVERS.json|none SEED     from the repo's root
# Seeds already played: today 104 to 127, k4 116 to 127. Nothing new is counted.
export O=$1 C=$2 D=./tools/lib/audit OMP_NUM_THREADS=1; mkdir -p $O; xargs -P ${JOBS:-3} -L1 sh -c 'x=$0-$2; [ -s $O/$x.bip ] && exit 0; case $2 in 10[4-9]|11[0-9]|12[0-7]) ;; *) echo "$2 is not allowed"; exit 255;; esac; l={}; [ $1 = none ] || l=$(cat $1)
BIP=$O/$x.b node --max-old-space-size=4500 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b9/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js $D/rule/season.js $2 $O/$x.json --root=$C "--levers=$l" > $O/$x.log 2>&1 && mv $O/$x.b $O/$x.bip && echo $x done || { echo FAILED $x; tail -3 $O/$x.log; }'
