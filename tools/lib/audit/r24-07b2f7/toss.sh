#!/bin/sh
# 7b2f7 (624): tosses on the scratch engine.   sh toss.sh DRAWS ARM:BALLS:STARTS:NAME ..   -> /root/w/t/ARM-NAME.f32 (balls /root/w/BALLS.f32, starts /root/w/STARTS.f32); EASE=1 as in tossp.js
F=/root/w/c71/tools/lib/audit/f7; K=$1; shift; export F K EASE
for n in "$@"; do for i in 0 1 2 3; do echo $n $i | tr ':' ' '; done; done | xargs -P 4 -L1 sh -c '[ -s /root/w/t/$0-$3.f32 ] || node $F/tossp.js /root/w/c71 $F/arms/$0.json /root/w/$1.f32 /root/w/t/$0-$3.$4 $4 4 $K /root/w/$2.f32'
for n in "$@"; do a=${n%%:*}; z=${n##*:}; [ -s /root/w/t/$a-$z.3 ] && { cat /root/w/t/$a-$z.[0-3] > /root/w/t/$a-$z.f32; rm /root/w/t/$a-$z.[0-3]; }; done; echo tossed "$@"
