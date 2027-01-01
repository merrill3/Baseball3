#!/bin/sh
# 7b2y3a (729): seasons 631 to 634 of both arms, four at once; a season played is never played again.   sh play729.sh
C=/root/w/c729; D=/root/w/r729; mkdir -p $D; cd $C
for a in joined off; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/r729/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y3a/rec729.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
