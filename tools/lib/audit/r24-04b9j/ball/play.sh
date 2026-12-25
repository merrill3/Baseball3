#!/bin/sh
# Seasons for packet 2, JOBS at a time (4), those already read skipped.   play.sh PIT_DIR < lines of ARM COPY LEVERS.json|none SEED     from the repo's root; COPY from ball/copy.sh
#   today, j4: replays of seasons already played (their recordings), not counted. k*: this packet's own, on 104 to 127 and 329 to 352 only, 24 in all. 353 to 400 and 425 to 472 are refused.
#   Recordings stay in PIT_DIR; a k arm's season and its sums go to ball/out/seasons.
export P=$1 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9 J=$D/r24-04b9j; export O=$J/ball/out/seasons; mkdir -p $P $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; L={}; [ "$2" = none ] || L=$(cat "$2") || exit 255; s=$3; [ -s $P/$A-$s.json ] && exit 0
{ [ $s -ge 104 ] && [ $s -le 127 ]; } || { [ $s -ge 329 ] && [ $s -le 352 ]; } || { echo "$A $s is not allowed"; exit 255; }
case $A-$s in today-*|j4-11[6-9]|k*) ;; *) echo "$A $s is not allowed"; exit 255;; esac
node --max-old-space-size=6000 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js $D/rule/season.js $s $P/$A-$s.json --root=$1 "--levers=$L" > $P/$A-$s.log 2>&1 || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; exit 255; }
case $A in k*) python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED sums $A $s"; exit 255; };; esac; echo "$A $s done"'
