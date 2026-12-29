#!/bin/sh
# 7b2q4 part 5: seasons on the scratch copy (/root/w/c639) with rec639.js, four at once.   sh play639c.sh DIR ARM LEVERS.json SEED ..
D=$1; A=$2; L=$(realpath $3); shift 3; mkdir -p $D; cd /root/w/c639
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2q4/rec639.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
