#!/bin/sh
# What an arm misses on the fitting seasons, and its chance.   SCR=.. show.sh ARM RULE(rule|rule-w|rule-f) [SEEDS]     from the repo's root
H=tools/lib/audit/r24-04b9; R=tools/lib/audit/rule/rule.js; Q=${3:-104-115}; export OMP_NUM_THREADS=1
node $R judge $H/$2.json --trial=$Q --head=today --build=$1 > $H/out/$1.txt & node $R chance $H/$2.json --seeds=$Q --head=today --build=$1 --trials=${TR:-10000} --quick > $H/out/$1-chance.txt; wait
grep -E "^([123] (miss|foul|play) mean|g (runs|HR|K%|BB%|BABIP|whiff|HBP%)|g whiff ..|k |m |6 ground|g SP inn|g walk|g K% sp) ?" $H/out/$1.txt | grep -v "^r"; grep "^v " $H/out/$1.txt; echo; grep -E "MISS|lines\." $H/out/$1.txt; echo "under 99 % at 24 seasons:"; sed -n 's/^\(.*\]\)  \(in \|OUT\)  *[0-9.]*  *[0-9.]*  *\([0-9.]*\).*$/\3 | \1/p' $H/out/$1-chance.txt | awk '$1<99' | sort -n; grep -E "judge of|good build|NOT READY" $H/out/$1-chance.txt
