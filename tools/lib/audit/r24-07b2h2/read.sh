#!/bin/sh
# 7b2h2 (557): 553's and 543's readers on the tossed arms, MLB 2024-25 and 2026 apart.   sh read.sh ARM ..   (out/)
cd "$(dirname "$0")/../r24-07b2h-ground"; O=../r24-07b2h2/out; P="python3 -W ignore"
$P each.py "$@" > $O/each.txt 2>&1 & $P met.py "$@" > $O/met.txt 2>&1 & (cd ../r24-07b2f-reach; $P judge43.py toss "$@" > $O/gates43.txt 2>&1) & wait
$P met.py "$@" YEARS=2026 > $O/met-2026.txt 2>&1 & $P each.py "$@" YEARS=2026 > $O/each-2026.txt 2>&1 & (cd ../r24-07b2f-reach; $P judge43.py toss "$@" YEARS=2026 > $O/gates43-2026.txt 2>&1) & wait
