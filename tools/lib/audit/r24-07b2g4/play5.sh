#!/bin/sh
# the infield session's reader (r24-07b2f6/rec5.js) on scratch seeds.   sh play5.sh ARM FILE.json  (writes /root/w/s5/ARM-SEED.f32)
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s5; export A=$1 L=$(realpath $2) R=$H/../r24-07b2f6/rec5.js; cd ${COPY:-/root/w/j1}
for s in 104 105 106 107; do echo $s; done | xargs -P 4 -I{} sh -c 'OUT=/root/w/s5/$A-{}.f32 LEVERS="$(cat $L)" B3_TWEAK=$R node tools/audit.js engine-cache --seasons=1 --seed={} --out=/root/w/s5/$A-{}.d > /root/w/s5/$A-{}.log 2>&1 && rm -r /root/w/s5/$A-{}.d && echo "$A {} done"'
