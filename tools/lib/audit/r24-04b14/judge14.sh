#!/bin/sh
# An arm's sums (sumj.py), then every line of the joint rule beside today on the same seeds.   SCR=.. judge14.sh DIR ARM FROM-TO     from the repo's root
J=tools/lib/audit/r24-04b9j; O=tools/lib/audit/r24-04b14/out; D=$1; A=$2; mkdir -p $D; for f in $(find tools/lib/audit -path "*/out/seasons/today-*.json" ! -path "*/reader/*"); do ln -sf $PWD/$f $D/; done
for a in $A today; do for s in $(seq ${3%-*} ${3#*-}); do [ -s $D/$a-$s.sj.json ] || [ -s $O/seasons/$a-$s.sj.json ] || echo $a-$s; done; done | PIT=$SCR/pit xargs -r -P 3 -n 1 python3 $J/sumj.py >/dev/null; for f in $J/out/seasons/$A-*.sj.json; do [ -e $f ] && mv $f $O/seasons/; done
ln -sf $PWD/$O/seasons/* $D/; node tools/lib/audit/rule/rule.js judge ${RULE:-$J/rulej.json} --trial=$3 --head=today --build=$A --dir=$D > $O/judge-$A-$3.txt; grep -E "MISS" $O/judge-$A-$3.txt
