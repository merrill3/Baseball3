#!/bin/sh
# 757: everything after the fetch and our recording (HANDOFF.md), about 6 minutes.   sh all.sh
cd "$(dirname "$0")"; rm -f /root/w/m757.pkl; P="python3 -I -B -W ignore"
$P test757.py && $P proof757.py > out/proof.txt && $P rows757.py 400 > out/holds.txt && $P sim757.py > out/sim.txt && $P misses757.py > out/misses.txt && $P after757.py > out/after.txt && $P score757.py > out/score.txt && $P tables757.py > out/tables.md
