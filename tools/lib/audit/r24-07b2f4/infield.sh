#!/bin/sh
# 7b2f4 (560): 557's infield rows for each arm, on MLB's low balls through the whole field (toss43.js), MLB 2024-25 and 2026.   sh infield.sh ARM ..   (after play60.sh, for its copy)
H=$(cd "$(dirname "$0")" && pwd); O=$H/out; P="python3 -W ignore"; T=$H/../r24-07b2f-reach
for n in "$@"; do for i in 0 1 2 3; do echo $n $i; done; done | H=$H T=$T xargs -P 4 -L1 sh -c 'node $T/toss43.js /root/w/copy60 $H/arms/$0.json /root/w/q.f32 /root/w/t/$0.$1 $1 4 1'
for n in "$@"; do cat /root/w/t/$n.[0-3] > /root/w/t/$n.f32; rm /root/w/t/$n.[0-3]; done
cd $H/../r24-07b2h-ground; for y in "" "YEARS=2026"; do s=${y:+-2026}; $P each.py r1 g2 "$@" $y > $O/each$s.txt 2>&1 & $P met.py r1 g2 "$@" $y > $O/met$s.txt 2>&1 & (cd $T; $P judge43.py toss r1 g2 "$@" $y > $O/gates43$s.txt 2>&1) & wait; done; sed -i 's/  *$//' $O/*.txt
