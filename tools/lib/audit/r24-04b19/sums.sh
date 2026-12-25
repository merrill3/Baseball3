#!/bin/sh
# The rule's sums of recorded seasons.   SCR=.. sums.sh PIT_DIR < lines of ARM SEED     then judge14.sh
export P=$1 D=./tools/lib/audit; export O=$D/r24-04b19/out/seasons; mkdir -p $O; xargs -P ${JOBS:-3} -L1 sh -c 'f=$P/$0-$1; [ -s $O/$0-$1.s8.json ] || python3 $D/r24-04b8/sum8.py $f.rec $O && python3 $D/r24-04b8/trial2/sumw.py $f.rec $O && python3 $D/r24-04b9/sum9.py $f.rec $O && cp $f.cells.json $f.json $O/ || echo FAILED $0 $1'
