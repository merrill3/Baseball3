#!/bin/sh
# 7b2h8: arms through the bench on four processes.   [SPEED=/root/w/sp.f32] sh toss8.sh DRAWS ARM.json ..   -> /root/w/t8/ARM.f32 (SPEED: ARM-v.f32)
D=$1; shift; mkdir -p /root/w/t8; S=${SPEED:+-v}; for a in "$@"; do for i in 0 1 2 3; do echo $a $(basename $a .json)$S $i $D; done; done | xargs -P 4 -L1 sh -c 'node /root/w/c8/toss8.js /root/w/c8 $0 /root/w/q.f32 /root/w/t8/$1.$2 $2 4 $3 || echo FAILED $0'
for a in "$@"; do n=/root/w/t8/$(basename $a .json)$S; cat $n.[0-3] > $n.f32; rm $n.[0-3]; done
