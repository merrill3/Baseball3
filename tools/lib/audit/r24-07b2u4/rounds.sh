#!/bin/sh
# 7b2u4 part 2: the rounds: play, fit, the next; stops when every fitted row is within one error, or after round 6.   sh rounds.sh DIR REC FROM SEED ..
D=$1; C=$2; R=$3; shift 3; cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
while :; do sh play662.sh $D $C arms/r$R.json "$@"; python3 -W ignore fit662.py $D $R "$@" > out/round$R.txt 2>&1 || { tail -3 out/round$R.txt; exit 1; }
grep "fitted rows past" out/round$R.txt; grep -q "past one error: 0 of" out/round$R.txt && break; [ $R -ge 6 ] && break; R=$((R+1)); done; echo "rounds ended at $R"
