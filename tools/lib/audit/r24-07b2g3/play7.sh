#!/bin/sh
# seasons of g8 with rec7.js.   COPY=/root/w/j1 sh play7.sh   (writes /root/w/s7/g8-SEED.f32)
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s7; export L=$H/../r24-07b2r5i/arms/g8.json R=$H/rec7.js; cd ${COPY:-/root/w/j1}
for s in 104 105 106 107; do echo $s; done | xargs -P 4 -I{} sh -c 'OUT=/root/w/s7/g8-{}.f32 LEVERS="$(cat $L)" B3_TWEAK=$R node tools/audit.js engine-cache --seasons=1 --seed={} --out=/root/w/s7/g8-{}.d > /root/w/s7/g8-{}.log 2>&1 && rm -r /root/w/s7/g8-{}.d && echo "{} done" || tail -3 /root/w/s7/g8-{}.log'
