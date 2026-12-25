#!/bin/sh
# r24-04b15c/play.sh for the one look: seasons 329 to 332 only (state.md 516).   play23.sh PIT_DIR COPY < lines of ARM ARM.json SEED
export P=$1 C=$2 D=./tools/lib/audit OMP_NUM_THREADS=1; export H=$D/r24-04b8 T=$D/r24-04b9 O=${SUMDIR:-$D/r24-04b15c/out/seasons}; mkdir -p $P $O
xargs -P ${JOBS:-4} -L1 sh -c 'A=$0; if [ "$1" = none ]; then L="{}"; else L=$(cat "$1") || exit 255; fi; s=$2; [ -e $P/$A-$s.ok ] && exit 0; X=
case $s in 329|33[012]) R= ;; *) echo "$A $s is not allowed"; exit 255;; esac
BIP=$P/$A-$s.bip node --max-old-space-size=3500 $X -r $D/r24-04b2/hook.js -r $D/r24-04b5/reader/rec.js -r $T/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js -r $D/r24-04b14/hook14.js -r $D/r24-04b15m/hook15.js -r $D/r24-04b15c/hook15c.js $D/rule/season.js $s $P/$A-$s.json --root=$C "--levers=$L" $R > $P/$A-$s.log 2>&1 || { echo "FAILED $A $s"; tail -5 $P/$A-$s.log; exit 255; }
if [ -n "$SUMS" ]; then python3 $H/sum8.py $P/$A-$s.rec $O && python3 $H/trial2/sumw.py $P/$A-$s.rec $O && python3 $T/sum9.py $P/$A-$s.rec $O && cp $P/$A-$s.cells.json $P/$A-$s.json $O/ || { echo "FAILED sums $A $s"; exit 255; }; fi; touch $P/$A-$s.ok; echo "$A $s done"'
