#!/bin/sh
# Seasons for 4b13, at most JOBS at a time (4), those already read skipped.   play.sh PIT_DIR COPY < lines of ARM LEVERS.json SEED     from the repo's root; COPY from copy.sh; arms p*, seeds 104 to 127 only
#   Recordings (and each ball in play, .bip) stay in PIT_DIR; the season and its sums go to out/seasons.
export P=$1 C=$2 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9 J=$D/r24-04b9j O=$D/r24-04b13/out/seasons; mkdir -p $P $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; L=$(cat "$1") || exit 255; s=$2; [ -e $P/$A-$s.ok ] && exit 0
{ [ $s -ge 104 ] && [ $s -le 127 ]; } || { echo "$A $s is not allowed"; exit 255; }; case $A in p*) ;; *) echo "$A is not allowed"; exit 255;; esac
BIP=$P/$A-$s.bip node --max-old-space-size=3500 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" > $P/$A-$s.log 2>&1 || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; exit 255; }
python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED sums $A $s"; exit 255; }; touch $P/$A-$s.ok; echo "$A $s done"'
