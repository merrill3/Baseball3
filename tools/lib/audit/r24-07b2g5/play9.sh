#!/bin/sh
# seasons with where.js.   sh play9.sh ARM FILE.json   (writes /root/w/s9/ARM-SEED.f32)
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s9; export A=$1 L=$(realpath $2) R=$H/where.js; cd ${COPY:-/root/w/j1}
for s in 104 105 106 107; do echo $s; done | xargs -P 4 -I{} sh -c 'OUT=/root/w/s9/$A-{}.f32 LEVERS="$(cat $L)" B3_TWEAK=$R node tools/audit.js engine-cache --seasons=1 --seed={} --out=/root/w/s9/$A-{}.d > /root/w/s9/$A-{}.log 2>&1 && rm -r /root/w/s9/$A-{}.d || echo FAILED $A {}'
