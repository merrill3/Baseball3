#!/bin/sh
# 7b2g1b: seasons with rec.js, two at once.   play.sh ARM LEVERS.json SEED ..   (writes /root/w/ours/ARM-SEED.f32; the season's own files go to a scratch folder)
R=$(cd "$(dirname "$0")/../../../.." && pwd); A=$1; L=$(realpath $2); shift 2; cd $R; mkdir -p /root/w/ours; export A L
for s in "$@"; do echo $s; done | xargs -P ${P:-2} -I{} sh -c 'o=/root/w/ours/$A-{}; [ -e $o.ok ] && exit 0; OUT=$o.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2g1b/rec.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$o.d > $o.log 2>&1 && touch $o.ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $o.log; }'
