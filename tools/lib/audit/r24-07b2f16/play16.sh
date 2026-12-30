#!/bin/sh
# 7b2f16 (679): plays seasons 631 to 634 (spent) of an arm on /root/w/c15 with rec16.js, four at once.   sh play16.sh ARM ..   (levers: /root/w/arms/ARM.json)
mkdir -p /root/w/s15; cd /root/w/c15; for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/s15/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f16/rec16.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
