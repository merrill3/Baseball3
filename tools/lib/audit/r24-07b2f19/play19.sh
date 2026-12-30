#!/bin/sh
# 7b2f19 (685): plays seasons 631 to 634 (spent) of an arm on /root/w/c19 with rec19.js, four at once; rows to /root/w/s15 (rec18's too).   sh play19.sh t3e
H=$(cd "$(dirname "$0")" && pwd); mkdir -p /root/w/s15 /root/w/c19/tools/lib/audit/r24-07b2f19 /root/w/c19/tools/lib/audit/r24-07b2f18; cp $H/rec19.js /root/w/c19/tools/lib/audit/r24-07b2f19/; cp $H/../r24-07b2f18/rec18.js /root/w/c19/tools/lib/audit/r24-07b2f18/; cd /root/w/c19
LEVERS="$(cat /root/w/arms/$1.json)" OUT=/root/w/check19 B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f19/rec19.js node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|error.*' | tail -3
for s in 631 632 633 634; do echo $1 $s; done | xargs -P 4 -L1 sh -c 'd=/root/w/s15/$0-$1; OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f19/rec19.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
