#!/bin/sh
# An arm's sums (sumj.py), then every line of the joint rule beside today on the same seeds, then the table of balls.   SCR=.. judge.sh DIR ARM FROM-TO     DIR: today's stored sums linked together with this packet's; from the repo's root
J=tools/lib/audit/r24-04b9j; O=tools/lib/audit/r24-04b13/out; D=$1; A=$2; mkdir -p $D; for f in $(find tools/lib/audit -path "*/out/seasons/today-*.json" ! -path "*/reader/*"); do [ -e $f ] && ln -sf $PWD/$f $D/; done
for s in $(seq ${3%-*} ${3#*-}); do [ -s $O/seasons/$A-$s.sj.json ] || echo $A-$s; done | PIT=$SCR/pit xargs -r -P 4 -n 1 python3 $J/sumj.py >/dev/null; mv $J/out/seasons/$A-*.sj.json $O/seasons/ 2>/dev/null; ln -sf $PWD/$O/seasons/$A-* $D/
node tools/lib/audit/rule/rule.js judge $J/rulej.json --trial=$3 --head=today --build=$A --dir=$D > $O/judge-$A-$3.txt; grep -E "MISS" $O/judge-$A-$3.txt
