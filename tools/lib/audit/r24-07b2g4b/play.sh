#!/bin/sh
# 7b2g4b (731): plays joined on the scratch copy with rec731.js.   sh play.sh check | sh play.sh
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/rpt; export A=$C/tools/lib/audit J=$H/../r24-07b2pt1/arms; mkdir -p /root/w/s731 $A/r24-07b2g4b; cp $H/rec731.js $A/r24-07b2g4b/; cd $C; export K=$A/r24-07b2g4b/rec731.js
if [ "$1" = check ]; then printf '%s\n' off joined | B3_TWEAK=$K xargs -P 2 -I{} sh -c 'echo "copy, recorder 731 on, {}: $(LEVERS="$(cat $J/{}.json)" OUT=/root/w/s731/check-{} node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; rm -f /root/w/s731/check-*; exit; fi
for s in 631 632 633 634; do [ -e /root/w/s731/joined-$s.ok ] || echo $s; done | xargs -r -P 4 -I{} sh -c 'd=/root/w/s731/joined-{}; B3_TWEAK=$K OUT=$d.f32 LEVERS="$(cat $J/joined.json)" node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d.d > $d.log 2>&1 && touch $d.ok && rm -r $d.d || { echo "FAILED {}"; tail -3 $d.log; }'
ls /root/w/s731/*.ok | wc -l
