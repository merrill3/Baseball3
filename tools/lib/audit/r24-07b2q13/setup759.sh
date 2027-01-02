#!/bin/sh
# 7b2q13: the scratch copies, from the repository: /root/w/c738 (738's recorder and mine, the lever in) and the lever put into /root/w/rpt (753's guard copy).   sh setup759.sh   (after ../r24-07b2y3d4/setup753.sh)
set -e; H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=/root/w/c738; rm -rf $C; mkdir -p $C/tools/lib/audit; cp -r $R/js $R/index.html $C/; cp $R/tools/*.js $C/tools/; for f in $R/tools/lib/*; do [ "$(basename $f)" = audit ] || cp -r $f $C/tools/lib/; done
for f in $R/tools/lib/audit/*.js; do [ -f "$f" ] && cp $f $C/tools/lib/audit/; done; cp -r $R/tools/lib/audit/r24arch $C/tools/lib/audit/; mkdir -p $C/tools/lib/audit/r24-07b2q11 $C/tools/lib/audit/r24-07b2q13
cp $H/../r24-07b2q11/rec738.js $C/tools/lib/audit/r24-07b2q11/; cp $H/rec759.js $C/tools/lib/audit/r24-07b2q13/
python3 -I $H/patch759.py $C; python3 -I $H/../r24-07b2q11/hook738.py $C; python3 -I $H/hook759.py $C; node --check $C/js/core/ball.js
grep -q homePlan /root/w/rpt/js/core/ball.js || python3 -I $H/patch759.py /root/w/rpt; node --check /root/w/rpt/js/core/ball.js
cp $H/../r24-07b2pt1/arms/joined4*.json /root/w/arms/; python3 -I $H/arm759.py; cp $H/arms/*.json /root/w/arms/; for a in joined4 joined4n plan759 nohold; do cp /root/w/m/tools/lib/audit/r24-07b2u17/arms/le4.json /root/w/m/tools/lib/audit/r24-07b2u17/arms/l$a.json; done; echo ready
