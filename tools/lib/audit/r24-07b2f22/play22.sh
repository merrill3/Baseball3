#!/bin/sh
# 7b2f22 (691): an arm's checksum, then seasons 631 to 634 (spent), four at once, on /root/w/c22; rows to /root/w/s22.   sh play22.sh ARM [check]   (check: the checksum only; PAPER22: rec22.js's list)
H=$(cd "$(dirname "$0")" && pwd); A=/root/w/c22/tools/lib/audit; mkdir -p /root/w/s22; for d in 8 9; do mkdir -p $A/r24-07b2f1$d; done; mkdir -p $A/r24-07b2f20 $A/r24-07b2f22; cp $H/rec22.js $A/r24-07b2f22/; cp $H/../r24-07b2f20/rec20.js $A/r24-07b2f20/; cp $H/../r24-07b2f19/rec19.js $A/r24-07b2f19/; cp $H/../r24-07b2f18/rec18.js $A/r24-07b2f18/; cd /root/w/c22
export B3_TWEAK=$A/r24-07b2f22/rec22.js
echo "c22 $1: $(LEVERS="$(cat /root/w/arms/$1.json)" node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | sort -u | head -4 | tr '\n' ' ')"
[ "$2" = check ] || for s in 631 632 633 634; do echo $1 $s; done | xargs -P 4 -L1 sh -c 'd=/root/w/s22/$0-$1; OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
