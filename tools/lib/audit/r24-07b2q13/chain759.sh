#!/bin/sh
# 7b2q13: one queue after the candidate's four seasons: the read arm, the guard copy made again and patched, its proof, then the guards' 24 seasons.   sh chain759.sh > /root/w/chain.log
H=$(cd "$(dirname "$0")" && pwd); while ! [ "$(ls /root/w/n738/plan759*/ok 2>/dev/null | wc -l)" = 4 ]; do sleep 5; done
sh $H/play759.sh nohold; [ -e /root/w/rpt/js ] || sh /root/w/m/tools/lib/audit/r24-07b2y3d4/setup753.sh | cut -c1-200; grep -q homePlan /root/w/rpt/js/core/ball.js || python3 -I -B $H/patch759.py /root/w/rpt; cmp /root/w/arms/plan759.json $H/arms/plan759.json
for a in joined4 joined4n plan759 nohold; do cp /root/w/m/tools/lib/audit/r24-07b2u17/arms/le4.json /root/w/m/tools/lib/audit/r24-07b2u17/arms/l$a.json; done
RPT=1 sh $H/proof759.sh off:7 joined4:7 plan759:7 plan759:8 | sed 's/scenarios.*checksum/checksum/'; echo PROOFDONE
export SEEDS="631 632 633 634"; sh $H/../r24-07b2y3b3/play735.sh gb plan759 joined4 joined4n; sh $H/../r24-07b2y3b3/play735.sh st plan759 joined4 joined4n; echo CHAINDONE
