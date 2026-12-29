#!/bin/sh
# 7b2q7: seasons on the scratch copy (/root/w/c642, after build642.py) with rec642.js, four at once.   sh play642.sh DIR ARM LEVERS.json SEED ..
D=$1; A=$2; L=$(realpath $3); shift 3; mkdir -p $D; cd /root/w/c642
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2q7/rec642.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
