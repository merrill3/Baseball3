#!/bin/sh
# 7b2g4d (737): plays on the scratch copy with rec737.js.   sh play.sh check | sh play.sh
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/rpt; export A=$C/tools/lib/audit J=$H/../r24-07b2pt1/arms; mkdir -p /root/w/s737 $A/r24-07b2g4d; cp $H/rec737.js $A/r24-07b2g4d/; cd $C; export K=$A/r24-07b2g4d/rec737.js
if [ "$1" = check ]; then printf '%s\n' off joined | B3_TWEAK=$K xargs -P 2 -I{} sh -c 'L="$(cat $J/{}.json)" || exit 1; echo "copy, recorder 737 on, {}: $(LEVERS="$L" OUT=/root/w/s737/check-{} node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; exit; fi
for a in joined off; do for s in 631 632 633 634; do [ -e /root/w/s737/$a-$s.ok ] || echo $a-$s; done; done | xargs -r -P 4 -I{} sh -c 'd=/root/w/s737/{}; n={}; B3_TWEAK=$K OUT=$d LEVERS="$(cat $J/${n%-*}.json)" node tools/audit.js engine-cache --seasons=1 --seed=${n#*-} --out=$d.d > $d.log 2>&1 && touch $d.ok && rm -r $d.d || { echo "FAILED {}"; tail -3 $d.log; }'
ls /root/w/s737/*.ok | wc -l
