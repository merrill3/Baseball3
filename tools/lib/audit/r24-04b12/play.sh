#!/bin/sh
# play.sh PIT_DIR < lines of ARM COPY LEVERS.json|none SEED     from the repo's root; COPY: salted copy, probe9.py, probe12.py. Seeds 104 to 127 only, 2 at a time, 16 seasons in all.
export P=$1 D=./tools/lib/audit OMP_NUM_THREADS=1; mkdir -p $P
xargs -P 2 -L1 sh -c 'A=$0; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $P/$A-$s.json ] && exit 0
case $s in 10[4-9]|11[0-9]|12[0-7]) ;; *) echo "seed $s refused"; exit 255;; esac
node --max-old-space-size=6000 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b9/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js $D/rule/season.js $s $P/$A-$s.json --root=$1 "--levers=$L" > $P/$A-$s.log 2>&1 && echo "$A $s $(tail -1 $P/$A-$s.log | cut -c1-300)" || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; }'
