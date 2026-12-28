#!/bin/sh
# 7b2h (553): 543's toss43.js (MLB's low balls through our field) in ground.sh's copy, four processes an arm.   sh toss.sh COPY ARM ..   (arms/NAME.json; /root/w/t/NAME.f32)
C=$1; shift; H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/t; for n in "$@"; do for i in 0 1 2 3; do echo $n $i; done; done | xargs -P 4 -L1 sh -c 'node '$H'/../r24-07b2f-reach/toss43.js '$C' '$H'/arms/$0.json /root/w/q.f32 /root/w/t/$0.$1 $1 4 1'
for n in "$@"; do cat /root/w/t/$n.[0-3] > /root/w/t/$n.f32; rm /root/w/t/$n.[0-3]; done
