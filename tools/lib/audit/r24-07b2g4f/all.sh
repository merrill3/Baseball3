#!/bin/sh
# 7b2g4f: every reader at once (after the fetch, copy.sh and play.sh of 749; numpy, pandas, scipy). The first two in turn: they write the shared tables.   sh all.sh
H=$(cd "$(dirname "$0")"; pwd); P="python3 -I -B -W ignore"; $P $H/../r24-07b2g4e/part0.py > $H/out/part0-749.txt && $P $H/part0.py > $H/out/part0.txt && for i in 1 2 3 4; do $P $H/part$i.py > $H/out/part$i.txt & done; wait; wc -c $H/out/*
