#!/bin/sh
# 7b2u4 part 2: one round: play it, fit after it.   sh rounds.sh DIR REC ROUND SEED ..
D=$1; C=$2; R=$3; shift 3; cd "$(dirname "$0")"; sh play662.sh $D $C arms/r$R.json "$@"; OPENBLAS_NUM_THREADS=1 python3 -W ignore fit662.py $D $R "$@" > out/round$R.txt 2>&1; tail -30 out/round$R.txt
