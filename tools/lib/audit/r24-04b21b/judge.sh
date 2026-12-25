#!/bin/sh
# An arm's sums (sumj.py), then all 490 pitch lines beside today on the same seeds, and the big test's rule 2.1.   SCR=.. judge.sh SUMS_DIR OUT_DIR ARM FROM-TO     from the repo's root
J=tools/lib/audit/r24-04b9j; D=$1; O=$2; A=$3; S=$(seq ${4%-*} ${4#*-}); mkdir -p $D $O
for a in $A today; do for s in $S; do [ -s $D/$a-$s.sj.json ] || echo $a-$s; done; done | PIT=$SCR/pit xargs -r -P 4 -n 1 python3 $J/sumj.py >/dev/null
for s in $S; do for a in $A today; do f=$J/out/seasons/$a-$s.sj.json; [ -e $f ] && ! git ls-files --error-unmatch $f >/dev/null 2>&1 && mv $f $D/; done; done
node tools/lib/audit/rule/rule.js judge ${RULE:-$J/rulej.json} --trial=$4 --head=today --build=$A --dir=$D > $O/judge-$A-$4.txt; grep -q "^[0-9]* seasons" $O/judge-$A-$4.txt || { echo "NOT JUDGED"; tail -3 $O/judge-$A-$4.txt; exit 1; }
python3 tools/lib/audit/r24-rule2/read2.py $D $A $(echo $S | tr ' ' ,) $D/$A.val.json > /dev/null && python3 tools/lib/audit/r24-rule2/judge2.py $D/$A.val.json --rule rule2-1.json > $O/rule21-$A-$4.txt; grep -E " MISS$|STOPPED" $O/judge-$A-$4.txt; head -1 $O/rule21-$A-$4.txt
