#!/bin/sh
# 7b2f17 (681): ../r24-07b2f15/play666c.sh on c17.   sh play666d.sh ARM LEVERS.json SEED ..
A=$1; L=$(realpath $2); shift 2; mkdir -p /root/w/s651; ln -sfn /root/w/s651 /root/w/s651p; cd /root/w/c17
for s in "$@"; do echo $s; done | A=$A L=$L xargs -P 4 -I{} sh -c 'd=/root/w/s651/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f12/rec666.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
