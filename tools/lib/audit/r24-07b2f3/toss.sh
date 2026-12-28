#!/bin/sh
# 7b2f3 (559): MLB's balls that reached MLB's outfield through ours, for each arm: low (il-), 14 to 28 (ih-), both again without luck (pl-, ph-).   sh toss.sh COPY ARM ..   (SX=1: Savant's plays too, sx-)
C=$1; shift; H=$(cd "$(dirname "$0")" && pwd); export C H; for n in "$@"; do for i in 0 1 2 3; do echo $n il $i /root/w/hl.f32 2; echo $n ih $i /root/w/hh.f32 1; echo $n pl $i /root/w/hl.f32 1; echo $n ph $i /root/w/hh.f32 1; [ -n "$SX" ] && echo $n sx $i /root/w6/h.f32 1; done; done | xargs -P 4 -L1 sh -c 'case $1 in p?) export PLAIN=1;; esac; node $H/field.js $C $H/arms/$0.json $3 /root/w/t/$1-$0.$2 $2 4 $4'
for n in "$@"; do for k in il ih pl ph sx; do [ -e /root/w/t/$k-$n.0 ] && cat /root/w/t/$k-$n.[0-3] > /root/w/t/$k-$n.f32 && rm /root/w/t/$k-$n.[0-3]; done; done; true
