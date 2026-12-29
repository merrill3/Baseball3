#!/bin/sh
# 7b2h9: arms through the bench on four processes, every low ball, each batter's own speed.   [Q=/root/w/q9.f32 SPEED=/root/w/sp9.f32 T=/root/w/t9 MAXLA= FLAT=] sh toss9.sh DRAWS ARM.json ..   -> $T/ARM.f32
#   first: sh ../r24-07b2h5a/copy84.sh /root/w/c9; python3 -I ../r24-07b2h8/word8.py /root/w/c9/js/core/ball.js; python3 -I word9.py (the same file); python3 -I mk9.py ../r24-07b2f6/toss66.js /root/w/c9/toss9.js
export C=${C:-/root/w/c9} Q=${Q:-/root/w/q9.f32} SPEED=${SPEED:-/root/w/sp9.f32} T=${T:-/root/w/t9} D=$1; shift; mkdir -p $T
for a in "$@"; do for i in 0 1 2 3; do echo $a $(basename $a .json) $i; done; done | xargs -P 4 -L1 sh -c 'node $C/toss9.js $C $0 $Q $T/$1.$2 $2 4 $D || echo FAILED $0'
for a in "$@"; do n=$T/$(basename $a .json); cat $n.[0-3] > $n.f32; rm $n.[0-3]; done
