#!/bin/sh
# 7b2y3d4 (753): plays arms on seasons, four at once; a season begun is never begun again. hit: rec753.js on the copy c740 into $D; gb, st: 735's play735.sh.   SEEDS="699 700 701 702" D=/root/w/r753 sh play753.sh hit|gb|st ARM ..
H=$(cd "$(dirname "$0")" && pwd); K=$1; : ${SEEDS:?}; export SEEDS; [ $K = hit ] || exec sh $H/../r24-07b2y3b3/play735.sh "$@"; shift; : ${D:?}; export D; mkdir -p $D; cd /root/w/c740 || exit 1
for s in $SEEDS; do for a in "$@"; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=$D/$0-$1; mkdir $d 2>/dev/null || { echo "begun before: $0 $1"; exit 0; }
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y3d4/rec753.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
