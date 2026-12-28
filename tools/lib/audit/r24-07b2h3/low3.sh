#!/bin/sh
# 7b2h3 (563): low.sh with three draws a ball, names NAME-3
H=$(cd "$(dirname "$0")" && pwd); export H; for n in "$@"; do seq 0 3 | xargs -P 4 -I{} node $H/../r24-07b2f-reach/toss43.js /root/w/c65 $H/arms/$n.json /root/w/q.f32 /root/w/t/$n.{} {} 4 3; cat /root/w/t/$n.[0-3] > /root/w/t/$n.f32; rm /root/w/t/$n.[0-3]; done
