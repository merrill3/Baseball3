#!/bin/sh
# 758: everything after the fetch (HANDOFF.md).   sh all.sh
cd "$(dirname "$0")"; P="python3 -I -B -W ignore"; T=../r24-07b2g13; W=/root/w; rm -f $W/m757.pkl $W/m758.pkl $W/e758.pkl
$P test758.py > out/test.txt && $P $T/rows757.py 4 > $W/rows757.out && $P $T/proof757.py > out/proof.txt && $P proof758.py >> out/proof.txt && cat out/proof.txt && rm -f $W/m757.pkl && $P rows758.py 400 > out/holds.txt && $P sim758.py > out/sim.txt && echo done
