#!/bin/sh
# 7b2f6 (567): MLB's low balls through the whole field on the scratch copy (copy66.sh), DRAWS draws a ball, to /root/w/t/ARM.f32.   sh low.sh DRAWS ARM ..
H=$(cd "$(dirname "$0")" && pwd); K=$1; shift; export H K; for n in "$@"; do for i in 0 1 2 3; do echo $n $i; done; done | xargs -P 4 -L1 sh -c 'node $H/../r24-07b2f6/toss66.js /root/w/c69 $H/arms/$0.json /root/w/q.f32 /root/w/t/$0.$1 $1 4 $K'
for n in "$@"; do cat /root/w/t/$n.[0-3] > /root/w/t/$n.f32; rm /root/w/t/$n.[0-3]; done
