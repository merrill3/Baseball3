#!/bin/sh
# 7b2g1m: seasons with rec.js, four at once, from COPY (a checkout that holds the build).   COPY=dir sh play.sh ARM LEVERS.json SEED ..   (writes /root/w/ours/ARM-SEED.f32)
H=$(cd "$(dirname "$0")" && pwd); A=$1; L=$(realpath $2); shift 2; cd $COPY; mkdir -p tools/lib/audit/r24-07b2g1m /root/w/ours; [ $H = $PWD/tools/lib/audit/r24-07b2g1m ] || cp $H/rec.js tools/lib/audit/r24-07b2g1m/; export A L
for s in "$@"; do echo $s; done | xargs -P ${P:-4} -I{} sh -c 'o=/root/w/ours/$A-{}; [ -e $o.ok ] && exit 0; OUT=$o.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2g1m/rec.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$o.d > $o.log 2>&1 && touch $o.ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $o.log; }'
