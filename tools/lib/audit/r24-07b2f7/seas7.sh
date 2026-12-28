#!/bin/sh
# 7b2f7 (624): seasons on the scratch engine, each ball written down (rec6.js).   sh seas7.sh ARM SEED ..
F=/root/w/c71/tools/lib/audit; A=$1; shift; export F A; cd /root/w/c71; for s in "$@"; do echo $s; done | xargs -P 4 -I{} sh -c 'o=/root/w/s6/$A-{}; OUT=$o.f32 LEVERS="$(cat $F/f7/arms/$A.json)" B3_TWEAK=$F/rec6.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$o.d > $o.log 2>&1 && echo ok $A {} || echo FAILED $A {}'
