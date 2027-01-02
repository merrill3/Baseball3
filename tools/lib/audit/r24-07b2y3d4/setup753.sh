#!/bin/sh
# 7b2y3d4 (753): 751's setup (the copies c740 and rpt, the arms), this step's marks in c740, and the check that the marked copy still plays the repository's games.   sh setup753.sh   (after ../r24-07b2pt2/mirror.sh)
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c740; T=tools/lib/audit
[ -e $C/js ] || sh $H/../r24-07b2y3d2/setup747.sh || exit 1
sh $H/../r24-07b2y3d3/setup751.sh || exit 1; cp $H/../r24-07b2pt1/arms/joined3*.json /root/w/arms/
grep -q B3.REC $C/js/core/ball.js || python3 $H/marks753.py $C || exit 1
node --check $C/js/core/ball.js && node --check $C/js/core/game.js || exit 1
mkdir -p $C/$T/r24-07b2y3d4; cp $H/rec753.js $C/$T/r24-07b2y3d4/; cd $C; echo
for a in joined3 joined3n y8 y8n; do (OUT=/root/w/chk3-$a.f32 LEVERS="$(cat /root/w/arms/$a.json)" B3_TWEAK=$C/$T/r24-07b2y3d4/rec753.js node tools/gametest.js 1000 7 2>&1 | grep -o '^checksum.*\|all checks passed\|Error:.*' | tr '\n' ' ' | sed "s/^/marked copy $a: /;s/$/\n/") & done; wait; rm -f /root/w/chk3-*
