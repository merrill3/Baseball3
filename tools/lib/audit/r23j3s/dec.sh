#!/bin/bash
# R2.3j3s speed-rule.md measure 3: the Speed slope with the other engine's BALL keys (combHB: combined engine, head's ball keys;
# headCB: head engine, combined ball keys). Adapted (default) only.
cd "$(dirname "$0")"
HB='{"pivot":0.45,"rollDecel":9,"wallBack":0.2,"grassOn":null,"grassFrom":null,"ofDeep":null,"dareBat3":null}'
CB='{"pivot":0.63,"rollDecel":9.2,"wallBack":0.1,"grassOn":1.0,"grassFrom":150,"ofDeep":15,"dareBat3":-0.395}'
job() { if [ $1 = combHB ]; then R=/home/claude/baseball3; B=$HB; else R=/home/claude/wt-head; B=$CB; fi
  B3_BALL="$B" node speed.js $R $2 def 3000 j3s-$3 > out/speed-dec/$1-L$2-adef-$3.json; }
export -f job; export HB CB
for N in combHB headCB; do for L in 30 70; do for P in sa sb; do echo "$N $L $P"; done; done; done | xargs -P 4 -L 1 bash -c 'job $0 $1 $2'
