#!/bin/sh
# 7b2f6l: one season of an arm on the scratch engine, each ball written down (rec6.js; copy it to c71/tools/lib/audit/ first).   mkdir -p /root/w/s6; sh seas.sh ARM SEED
cd /root/w/c71; o=/root/w/s6/$1-$2; OUT=$o.f32 LEVERS="$(cat /home/user/Baseball3/tools/lib/audit/r24-07b2f6/arms/$1.json)" B3_TWEAK=/root/w/c71/tools/lib/audit/rec6.js node tools/audit.js engine-cache --seasons=1 --seed=$2 --out=$o.d > $o.log 2>&1 && echo ok $1 $2 || echo FAILED $1 $2
