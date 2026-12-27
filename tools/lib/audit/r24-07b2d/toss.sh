#!/bin/sh
# 521a's table: MLB's own hard flies through our field, by launch, now f g.   sh toss.sh   (/root/w/toss from flies.py; the engine from the repository)
cd "$(dirname "$0")/../../../.."; A=tools/lib/audit; T=/root/w/toss; for a in now f g; do mkdir -p $T/$a; done; echo '{}' > $T/now.json; cp $A/r24-07b2c/arms/f.json $T/f.json; cp $A/r24-07b2d/arms/g.json $T/g.json
for a in now f g; do for i in 0 1 2 3; do echo "$a $i"; done; done | xargs -P 4 -L1 sh -c 'ANY=1 node tools/lib/audit/r24-04b25/toss25.js . /root/w/toss/$0.json /root/w/toss/balls.f32 /root/w/toss/$0/o$1.f32 $1 4'
python3 -W ignore -I $A/r24arch/wallscan.py $T/b.pkl $T/now $T/f $T/g > $A/r24-07b2d/out/toss.txt
