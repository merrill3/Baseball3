#!/bin/sh
# 7b2g4g (752): 749's play.sh with the new recorder; files where 749's readers look.   sh play.sh check | sh play.sh   (after copy.sh)
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=/root/w/rpt; export O=/root/w/s749 J=$H/../r24-07b2pt1/arms; mkdir -p $O $C/tools/lib/audit/r24-07b2g4g; cp $H/../r24-07b2g4g/rec752.js $C/tools/lib/audit/r24-07b2g4g/; export K=$C/tools/lib/audit/r24-07b2g4g/rec752.js T=$R/tools/lib/audit/r24arch/tweak.js; S='grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " "'
if [ "$1" = check ]; then cd $R; for a in off joined3; do echo "repository, $a: $(B3_TWEAK=$T LEVERS="$(cat $J/$a.json)" node tools/gametest.js 1000 7 2>&1 | eval $S)"; done
  cd $C; for a in off joined3; do echo "copy, recorder 752 on, $a: $(B3_TWEAK=$K LEVERS="$(cat $J/$a.json)" OUT=$O/check-$a node tools/gametest.js 1000 7 2>&1 | eval $S)"; done; exit; fi
cd $C; for s in 631 632 633 634; do [ -e $O/joined3-$s.ok ] || echo $s; done | xargs -r -P 4 -I{} sh -c 'd=$O/joined3-{}; B3_TWEAK=$K OUT=$d LEVERS="$(cat $J/joined3.json)" node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d.d > $d.log 2>&1 && touch $d.ok && rm -r $d.d || { echo "FAILED {}"; tail -3 $d.log; }'
ls $O/*.ok | wc -l
