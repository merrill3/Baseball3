#!/bin/sh
# 7b2y3d2 (747): seasons 631 to 634 (spent), four at once. hit: rec747.js on the copy c740 into /root/w/r747; gb, st: 735's play735.sh on the copy rpt.   sh play747.sh hit|gb|st ARM ..
H=$(cd "$(dirname "$0")" && pwd); K=$1; [ $K = hit ] || { SEEDS="631 632 633 634" exec sh $H/../r24-07b2y3b3/play735.sh "$@"; }; shift
C=/root/w/c740; export D=${D:-/root/w/r747}; mkdir -p $D $C/tools/lib/audit/r24-07b2y3d2 $C/tools/lib/audit/r24-07b2y3b; cp $H/rec747.js $C/tools/lib/audit/r24-07b2y3d2/; cp $H/../r24-07b2y3b/rec730.js $C/tools/lib/audit/r24-07b2y3b/; mkdir -p $C/tools/lib/audit/r24-07b2y3d; cp $H/../r24-07b2y3d/rec744.js $C/tools/lib/audit/r24-07b2y3d/; cd $C
for s in 631 632 633 634; do for a in "$@"; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=$D/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y3d2/rec747.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
