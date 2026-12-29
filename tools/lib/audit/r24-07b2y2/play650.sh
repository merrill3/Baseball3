#!/bin/sh
# 7b2y2: seasons on the recording copy, four at once; a season already played is never played again.   sh play650.sh DIR COPY "ARM.json ARM.json" SEED ..      (the arm's name is its file's)
D=$1; C=$2; A=$3; shift 3; mkdir -p $D; for a in $A; do L="$L $(realpath $a)"; done; cd $C
for s in "$@"; do for a in $L; do echo $a $s; done; done | D=$D xargs -P 4 -L1 sh -c 'n=$(basename $0 .json); d=$D/$n-$1; [ -e $d ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $0)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y2/rec650.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$n $1 done" || { echo "FAILED $n $1"; tail -3 $d.log; }'
