#!/bin/sh
# Spent seasons played again for the second reader, JOBS=4 at a time, those already there skipped; only 305 to 328, and only the two engines of the read.   play.sh OUT_DIR < lines of: ARM(head|point) COPY SEED     from the repo's root
export O=$1 D=./tools/lib/audit; mkdir -p "$O"
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; s=$2; case $s in 30[5-9]|31[0-9]|32[0-8]) ;; *) echo "seed $s is not allowed"; exit 0;; esac; [ -s $O/$A-$s.done ] && exit 0; L={}; [ $A = point ] && L=$(cat $D/r24-04b8/trial4/point.json)
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js -r $D/r24-04b8/trial2/hook2.js $D/rule/season.js $s $O/$A-$s.json --root=$C "--levers=$L" > $O/$A-$s.log 2>&1 && rm -f $O/$A-$s.swg && echo 1 > $O/$A-$s.done || { echo "FAILED $A $s"; tail -3 $O/$A-$s.log; }'
echo "queue ended"
