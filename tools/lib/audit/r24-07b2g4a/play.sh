#!/bin/sh
# 7b2g4a (728): plays joined on the scratch copy with rec728.js.   sh play.sh check | sh play.sh   A season already played is never played again.
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/rpt; export A=$C/tools/lib/audit J=$H/../r24-07b2pt1/arms; mkdir -p /root/w/s728 $A/r24-07b2g4a; cp $H/rec728.js $A/r24-07b2g4a/; cd $C; export K=$A/r24-07b2g4a/rec728.js
if [ "$1" = check ]; then printf '%s\n' off joined | B3_TWEAK=$K xargs -P 2 -I{} sh -c 'echo "copy, recorder on, {}: $(LEVERS="$(cat $J/{}.json)" OUT=/root/w/s728/check-{} node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; rm -f /root/w/s728/check-*; exit; fi
for s in 631 632 633 634; do [ -e /root/w/s728/joined-$s.ok ] || echo $s; done | xargs -r -P 4 -I{} sh -c 'd=/root/w/s728/joined-{}; B3_TWEAK=$K OUT=$d.f32 LEVERS="$(cat $J/joined.json)" node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d.d > $d.log 2>&1 && touch $d.ok && rm -r $d.d || { echo "FAILED {}"; tail -3 $d.log; }'
ls /root/w/s728/*.ok | wc -l
