#!/bin/sh
# 7b2f18 (683): plays seasons 631 to 634 (spent) of an arm on /root/w/c18 with rec18.js, four at once.   sh play17.sh ARM ..   (levers: /root/w/arms/ARM.json; rows to /root/w/s15, where the older readers look)
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s15 /root/w/c18/tools/lib/audit/r24-07b2f18; cp $H/rec18.js /root/w/c18/tools/lib/audit/r24-07b2f18/; cd /root/w/c18; for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/s15/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f18/rec18.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
