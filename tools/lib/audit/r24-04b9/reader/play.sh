#!/bin/sh
# The seasons of the second reader: SCR=SCRATCH play.sh PIT_DIR < lines of ARM COPY LEVERS.json|none SEED, from the repo root. COPY: a salted copy with trial.patch and one.patch, then probe9.py. 104 to 127 (mends) and 329 to 352 (replays, spent) only.
export P=$1 D=./tools/lib/audit OMP_NUM_THREADS=1; mkdir -p $P/seasons
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; L={}; [ -f "$2" ] && L=$(cat "$2"); s=$3; [ -s $P/seasons/$A-$s.s9.json ] && exit 0
case $s in 10[4-9]|11?|12[0-7]|329|33?|34?|35[0-2]) ;; *) echo "seed $s refused"; exit 255;; esac
node -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $D/r24-04b9/hook9.js $D/rule/season.js $s $P/$A-$s.json --root=$1 "--levers=$L" > $P/$A-$s.log 2>&1 && python3 $D/r24-04b8/sum8.py $P/$A-$s.rec $P/seasons && python3 $D/r24-04b8/trial2/sumw.py $P/$A-$s.rec $P/seasons && cp $P/$A-$s.cells.json $P/$A-$s.json $P/seasons/ && python3 $D/r24-04b9/sum9.py $P/$A-$s.rec $P/seasons || { echo "FAILED $A $s"; tail -3 $P/$A-$s.log; exit 255; }'
echo queue ended
