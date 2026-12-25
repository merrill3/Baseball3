#!/bin/sh
# Every reading of 4b15e for one arm, side by side.   SCR=.. [PIT=..] RULE=.. sh gates.sh ARM 901-904     from the repo's root
D=./tools/lib/audit; export PIT=${PIT:-$SCR/pit} OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore; o=$SCR/g-$1; 
SCR=$SCR python3 $D/r24-04b15e/lines15e.py $1:$2 > $o.1 2>&1 & python3 $D/r24-04b18b/gates18b.py $1 $2 > $o.2 2>&1 & python3 $D/r24-04b15e/miss15e.py $1:$2 > $o.3 2>&1 & (python3 $D/r24-04b15c/score15c.py $1:$2 > $o.4 2>&1; SCR=$SCR/fo python3 $D/r24-04b15d/gate15d.py $1:$2 > $o.5 2>&1) & wait
cat $o.1; sed -n '8,9p' $o.2 | cut -c1-240; tail -n +4 $o.3; grep -A1 "^MLB  \|launch a foot\|^  \(SL\|CU\|CH\) \|exit less\|^launch at" $o.4 | grep -v "^MLB 2025\|^--"; grep "gap\|under 60" $o.5 | tail -3
