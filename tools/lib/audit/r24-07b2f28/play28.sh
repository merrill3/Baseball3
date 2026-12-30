#!/bin/sh
# 7b2f28 (697): on c26, an arm's 631 to 634 by rec28.js into /root/w/s28 (after ../r24-07b2f26/play26.sh check).   sh play28.sh ARM
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c26; export A=$C/tools/lib/audit; mkdir -p /root/w/s28 $A/r24-07b2f28; cp $H/rec28.js $A/r24-07b2f28/; cd $C
for s in 631 632 633 634; do echo $1 $s; done | xargs -P 4 -L1 sh -c 'd=/root/w/s28/$0-$1; mkdir -p $d; B3_TWEAK=$A/r24-07b2f28/rec28.js OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 || { echo "FAILED $0 $1"; tail -3 $d.log; }'
ls /root/w/s28/*.p | wc -l
