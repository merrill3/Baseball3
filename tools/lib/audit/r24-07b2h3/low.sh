#!/bin/sh
# 7b2h3 (563): MLB's low balls through the whole field (toss43.js, one draw) for each arm, to /root/w/t/ARM.f32.   sh low.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); export H; for n in "$@"; do for i in 0 1 2 3; do echo $n $i; done; done | xargs -P 4 -L1 sh -c 'node $H/../r24-07b2f-reach/toss43.js ${COPY-/root/w/c65} $H/arms/$0.json /root/w/q.f32 /root/w/t/$0.$1 $1 4 1'
for n in "$@"; do cat /root/w/t/$n.[0-3] > /root/w/t/$n.f32; rm /root/w/t/$n.[0-3]; done
