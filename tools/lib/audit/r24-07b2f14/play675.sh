#!/bin/sh
# 7b2f14 (675): plays seasons 631 to 634 of an arm on the scratch copy with rec675.js, four at once.   sh play675.sh ARM
A=$1; mkdir -p /root/w/s675; cd /root/w/c651; for s in 631 632 633 634; do echo $s; done | A=$A xargs -P 4 -I{} sh -c 'd=/root/w/s675/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$A.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f14/rec675.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
