#!/bin/sh
# 7b2y: seasons on the scratch copy, four at once.   sh play645.sh COPY DIR ARM LEVERS.json SEED ..
C=$1; D=$2; A=$3; L=$(realpath $4); shift 4; mkdir -p $D; cd $C
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y/rec645.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
