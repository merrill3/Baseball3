#!/bin/sh
# 7b2u2 part 3: the rounds: fit after each, play the next, six at most, stopping when every fitted cell is within one error.   sh rounds.sh DIR REC FROM SEED ..      (round 1's seasons are played first)
D=$1; C=$2; R=$3; shift 3; cd "$(dirname "$0")"
while :; do python3 -I -W ignore fit659.py $D $R "$@" > out/round$R.txt 2>&1 || exit 1; grep "past one" out/round$R.txt
grep -q "past one error: 0 of" out/round$R.txt && break; [ $R -ge 6 ] && break; R=$((R+1)); sh play659.sh $D $C arms/r$R.json "$@"; done; echo "rounds ended at $R"
