#!/bin/sh
# 7b2q12: every season left, one queue: the candidate on c738, then the guards' two recorders on rpt.
H=$(cd "$(dirname "$0")" && pwd); while ! [ "$(ls /root/w/n738/joined4*/ok | wc -l)" = 8 ]; do sleep 5; done
sh $H/play756.sh home; export SEEDS="631 632 633 634"; sh $H/../r24-07b2y3b3/play735.sh gb home joined4 joined4n; sh $H/../r24-07b2y3b3/play735.sh st home joined4 joined4n; echo CHAINDONE
