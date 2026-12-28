#!/bin/sh
# 7b2h3 (563): MLB's balls to the outfield through ours for each arm (560's toss.sh and field.js on this step's arms and copy); hf- the high flies.   sh air.sh ARM ..   then gate.py / caught.py
H=$(cd "$(dirname "$0")" && pwd); export H; for n in "$@"; do for i in 0 1 2 3; do echo $n il $i /root/w/hl.f32 2; echo $n ih $i /root/w/hh.f32 1; echo $n pl $i /root/w/hl.f32 1; echo $n ph $i /root/w/hh.f32 1; [ -n "$HF" ] && echo $n hf $i /root/w/hf.f32 1; done; done | xargs -P 4 -L1 sh -c 'case $1 in p?) export PLAIN=1;; esac; node $H/../r24-07b2f4/field.js /root/w/c65 $H/arms/$0.json $3 /root/w/t/$1-$0.$2 $2 4 $4'
for n in "$@"; do for k in il ih pl ph; do cat /root/w/t/$k-$n.[0-3] > /root/w/t/$k-$n.f32 && rm /root/w/t/$k-$n.[0-3]; done; done
