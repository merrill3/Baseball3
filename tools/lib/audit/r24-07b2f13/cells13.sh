#!/bin/sh
# 7b2f13 (667): 654's CELLS (../r24-07b2f10/all.sh) for the arms named, side by side; the charging rule's weights are 654's own printed ones.   sh cells13.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); echo '[1.0,1.10,0.84,1.14,8.1]' > /root/w/fitw.json; cd $H/../r24-07b2f9b; T=/root/w/t/cells; rm -rf $T; mkdir -p $T; cp lib651.py $T/; sed 's/seeds=(607,608,609,610,631,632,633,634),\*\*kw) for s in range(1,6)/seeds=(631,632,633,634),**kw) for s in range(1,6)/' seas7.py | sed "s/kw=dict(err=/kw=dict(arm=OPT.get('ARM','hbfw'),err=/" > $T/seas7_10.py; cd $T
for a in "$@"; do python3 -I -W ignore seas7_10.py CELLS RULE=fit ARM=$a DEFL=1 > $H/out/cells-$a.txt 2>&1 & done; wait; wc -l $H/out/cells-*.txt
