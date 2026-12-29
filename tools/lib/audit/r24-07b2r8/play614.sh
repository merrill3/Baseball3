#!/bin/sh
# 7b2r8: seasons on a copy (copy75.sh, build98.py, the recorders: see plan.md), four at once; a season already played is never played again.   sh play614.sh DIR COPY "ARM ARM" SEED ..   (ARM: arms/ARM.json)
D=$1; C=$2; A=$3; shift 3; H=$(cd "$(dirname "$0")" && pwd); mkdir -p $D; cd $C
for a in $A; do for s in "$@"; do echo $a $s; done; done | D=$D H=$H xargs -P 4 -L1 sh -c 'd=$D/$0-$1; [ -e $d ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $H/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r8/rec614.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
