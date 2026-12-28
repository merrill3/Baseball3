#!/bin/sh
# seasons with rec12.js, the day files kept for read.py.   COPY=/root/w/j1 sh play8.sh NAME ARM.json SEED ..   (writes /root/w/s12/NAME-SEED.f32)
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s12; export A=$1 L=$(realpath $2) R=$H/rec12.js; shift 2; cd ${COPY:-/root/w/j1}
for s in "$@"; do echo $s; done | xargs -P 4 -I{} sh -c 'o=/root/w/s12/$A-{}; [ -e $o.ok ] && exit 0; OUT=$o.f32 LEVERS="$(cat $L)" B3_TWEAK=$R node tools/audit.js engine-cache --seasons=1 --seed={} --out=$o.d > $o.log 2>&1 && touch $o.ok && echo "$A {} done" || { echo FAILED {}; tail -3 $o.log; }'
