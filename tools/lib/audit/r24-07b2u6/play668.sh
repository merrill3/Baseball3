#!/bin/sh
# 7b2u6: 7b2u4 play662.sh with rec668.js.   sh play668.sh DIR REC "ARM.json ARM.json" SEED ..
for a in $3; do [ -s $a ] || { echo "no arm $a"; exit 1; }; done; D=$1; C=$2; A=$3; shift 3; mkdir -p $D; for a in $A; do L="$L $(realpath $a)"; done; cd $C
for s in "$@"; do for a in $L; do echo $a $s; done; done | D=$D xargs -P 4 -L1 sh -c 'n=$(basename $0 .json); d=$D/$n-$1; [ -e $d ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $0)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2u6/rec668.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$n $1 done" || { echo "FAILED $n $1"; tail -3 $d.log; }'
