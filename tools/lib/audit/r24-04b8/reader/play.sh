#!/bin/sh
# Seasons for 4b8's second reader, JOBS at a time, those already there skipped; only 104 to 109 and 122 to 127.   play.sh OUT_DIR < lines of: ARM COPY LEVERS.json|none SEED     from the repo's root
# COPY is a probe copy (r24-04b4/probe.py), so each season leaves its pitches (.rec) and what each swing rested on (.probe); then the step's own sums (.s8.json, .sum.json).
export O=$1 D=./tools/lib/audit; mkdir -p "$O"
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; C=$1; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; case $s in 10[4-9]|12[2-7]) ;; *) echo "seed $s is not allowed"; exit 0;; esac; [ -s $O/$A-$s.s8.json ] && exit 0
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b4/hook.js $D/rule/season.js $s $O/$A-$s.json --root=$C "--levers=$L" > $O/$A-$s.log 2>&1 && OMP_NUM_THREADS=1 python3 $D/r24-04b8/sum8.py $O/$A-$s.rec $O || { echo "FAILED $A $s"; tail -3 $O/$A-$s.log; }'
echo "queue ended"
