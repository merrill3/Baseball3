#!/bin/sh
# Seasons for the reader, JOBS at a time, those already there skipped.   play.sh OUT_DIR < lines of: ARM COPY LEVERS|{} SEED     from the repo's root
export O=$1 D=./tools/lib/audit; mkdir -p $O
xargs -P ${JOBS:-4} -L1 sh -c 'case $3 in 10[4-9]|12[2-7]|257|258) ;; *) echo "seed $3 is not allowed"; exit 0;; esac; [ -s $O/$0-$3.rec ] && exit 0; [ -f "$2" ] && set -- "$1" "--levers=$(cat $2)" "$3" || set -- "$1" "--levers={}" "$3"; node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js $D/rule/season.js $3 $O/$0-$3.json --root=$1 "$2" > $O/$0-$3.log 2>&1 || echo "FAILED $0 $3"'
echo "queue ended"
