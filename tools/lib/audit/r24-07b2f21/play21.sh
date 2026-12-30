#!/bin/sh
# 7b2f21 (690): plays t5 with rec21.js on c20 (631 to 634, four at once), or with KIND=1 681's rows by feet (rec666.js) for the arms given.   sh play21.sh | KIND=1 sh play21.sh hb3 t5
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c20; A=$C/tools/lib/audit; mkdir -p $A/r24-07b2f21 /root/w/s21 /root/w/s651 /root/w/s15; ln -sfn /root/w/s651 /root/w/s651p; cp $H/rec21.js $A/r24-07b2f21/; cp $H/../r24-07b2f19/rec19.js $A/r24-07b2f19/; mkdir -p $A/r24-07b2f20; cp $H/../r24-07b2f20/rec20.js $A/r24-07b2f20/; cd $C
[ $# = 0 ] && set -- t5
if [ "$KIND" ]; then export D=/root/w/s651 B3_TWEAK=$A/r24-07b2f12/rec666.js; else export D=/root/w/s21 B3_TWEAK=$A/r24-07b2f21/rec21.js; echo "$1: $(LEVERS="$(cat /root/w/arms/$1.json)" node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | sort -u | tr '\n' ' ')"; fi
for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=$D/$0-$1; mkdir -p $d; OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
[ "$KIND" ] || for f in /root/w/s21/*.q; do ln -sf $f /root/w/s15/; done
