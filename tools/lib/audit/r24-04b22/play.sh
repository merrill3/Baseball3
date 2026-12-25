#!/bin/sh
# Seasons for 4b22, at most JOBS at a time (4), those already read skipped.   [SUMS=1] play.sh PIT_DIR COPY < lines of ARM LEVERS.json|none SEED [RULE.json]    from the repo's root; seeds 104 to 106, or 489 to 496 with a committed rule that lists them
#   SUMS=1 also writes the rule's sums to out/seasons.
export P=$1 C=$2 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9 O=$D/r24-04b22/out/seasons; mkdir -p $P $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; if [ "$1" = none ]; then L="{}"; else L=$(cat "$1") || exit 255; fi; s=$2; [ -e $P/$A-$s.ok ] && exit 0
case $s in 104|105|106) R= ;; 489|49[0-6]) R="--rule=$3";; *) echo "$A $s is not allowed"; exit 255;; esac
BIP=$P/$A-$s.bip node --max-old-space-size=3500 -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js -r $D/r24-04b14/hook14.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; exit 255; }
if [ -n "$SUMS" ]; then python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED sums $A $s"; exit 255; }; fi; touch $P/$A-$s.ok; echo "$A $s done"'
