#!/bin/sh
# 7b2h5a (584): the bench's readings for arms already tossed (three draws): the judge's gates, reach on Savant's own distance, both sets of years.   sh read.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); cd $H/../r24-07b2f6; for y in 2024,2025 2026; do python3 -W ignore ../r24-07b2h3/judge.py g3-3 $(for a in "$@"; do echo $a-3; done) YEARS=$y > $H/out/judge3-$y.txt; for a in "$@"; do CLOCK=/root/w/time-$a.pkl python3 -W ignore ruler.py $a-3 YEARS=$y > $H/out/ruler-$a-$y.txt; done; done
