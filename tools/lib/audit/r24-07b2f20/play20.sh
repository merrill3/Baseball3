#!/bin/sh
# 7b2f20 (688): an arm's checksum, then seasons 631 to 634 (spent), four at once, on /root/w/c20; rows to /root/w/s20.   sh play20.sh ARM [check]   (check: the checksum only; PAPER20: rec20.js's list)
H=$(cd "$(dirname "$0")" && pwd); A=/root/w/c20/tools/lib/audit; mkdir -p /root/w/s20; for d in 8 9; do mkdir -p $A/r24-07b2f1$d; done; mkdir -p $A/r24-07b2f20; cp $H/rec20.js $A/r24-07b2f20/; cp $H/../r24-07b2f19/rec19.js $A/r24-07b2f19/; cp $H/../r24-07b2f18/rec18.js $A/r24-07b2f18/; cd /root/w/c20
export B3_TWEAK=$A/r24-07b2f20/rec20.js
echo "c20 $1: $(LEVERS="$(cat /root/w/arms/$1.json)" node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | sort -u | head -4 | tr '\n' ' ')"
[ "$2" = check ] || for s in 631 632 633 634; do echo $1 $s; done | xargs -P 4 -L1 sh -c 'd=/root/w/s20/$0-$1; OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
