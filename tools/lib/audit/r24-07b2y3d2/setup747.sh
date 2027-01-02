#!/bin/sh
# 7b2y3d2 (747): setup747.sh with this step's arms and the guard: the two recorder copies (c740, rpt) from the repository, the arms, and a check that the copies play the repository's games.   sh setup744.sh   (after ../r24-07b2pt2/mirror.sh)
H=$(cd "$(dirname "$0")" && pwd); A=$H/..; R=$(cd "$H/../../../.." && pwd); T=tools/lib/audit
python3 $A/r24-07b2y3c/build736.py $R /root/w/c740 || exit 1
sh $A/r24-07b2pt1/reccopy.sh /root/w/rpt > /root/w/reccopy.log 2>&1; python3 - <<'P'
# one hunk of recorders.patch no longer fits the misplay's line: the same mark, by hand
import os; r='/root/w/rpt/js/core/ball.js.rej'; n=open(r).read().count('\n@@ ') if os.path.exists(r) else 0; assert n==1,('hunks that failed',n)
f=r[:-4]; t=open(f).read(); a="    else { bad = lost > 0 && clean > 0"; assert t.count(a)==1; open(f,'w').write(t.replace(a,"    else { if (lost > 0 && clean > 0) B3.M26[3] = 1; bad = lost > 0 && clean > 0")); os.remove(r)
P
node --check /root/w/rpt/js/core/ball.js && node --check /root/w/rpt/js/core/pitch.js || exit 1
cp $A/r24-07b2pt1/arms/joined3*.json $H/arms/*.json /root/w/arms/; for a in joined3 joined3n y7 y7n y7f; do cp /root/w/m/$T/r24-07b2u17/arms/le4.json /root/w/m/$T/r24-07b2u17/arms/l$a.json; done
python3 $H/guard747.py /root/w/c740 || exit 1
for s in y3b/rec730 y3d/rec744 y3d2/rec747; do mkdir -p /root/w/c740/$T/r24-07b2${s%/*}; cp $A/r24-07b2$s.js /root/w/c740/$T/r24-07b2${s%/*}/; done
chk(){ echo "$1 $2: $(cd $1 && OUT=/root/w/chk-$3.f32 LEVERS="$(cat /root/w/arms/$2.json)" B3_TWEAK=$PWD/$T/$4 node tools/gametest.js 1000 7 2>&1 | grep -o '^checksum.*\|all checks passed\|Error:.*' | tr '\n' ' ')"; }
chk /root/w/c740 y7 a r24-07b2y3d2/rec747.js & chk /root/w/c740 joined3 b r24-07b2y3d2/rec747.js & chk /root/w/rpt y7 c r24arch/tweak.js & chk /root/w/rpt joined3 d r24arch/tweak.js & wait; rm -f /root/w/chk-*
