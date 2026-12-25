#!/bin/sh
# Seasons for packet 1, 4 at a time, those already read skipped.   play.sh PIT_DIR < lines of ARM COPY LEVERS.json|none SEED     from the repo's root; COPY from copy.sh
#   today: replays, 104 to 127 (for sumj.py's sums; not counted as seasons); mend, P3: replays, 104 to 107. j*: this packet's own, 104 to 111, and 112 to 119 (the architect, Dec 24, 2026). No other seed.
#   Pitches and swings (.rec .s9 .x9b .s12) stay in PIT_DIR; a j arm's season and its sums go to out/seasons.
export P=$1 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9 J=$D/r24-04b9j; export O=$J/out/seasons; mkdir -p $P $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; L={}; [ "$2" = none ] || L=$(cat "$2") || exit 255; s=$3; [ -s $P/$A-$s.json ] && exit 0
case $A-$s in today-10[4-9]|today-11[0-9]|today-12[0-7]|mend-10[4-7]|P3-10[4-7]|j*-10[4-9]|j*-11[0-9]) ;; *) echo "$A $s is not allowed"; exit 255;; esac
node --max-old-space-size=6000 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js $D/rule/season.js $s $P/$A-$s.json --root=$1 "--levers=$L" > $P/$A-$s.log 2>&1 || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; exit 255; }
case $A in j*) python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED sums $A $s"; exit 255; };; esac; echo "$A $s done"'
