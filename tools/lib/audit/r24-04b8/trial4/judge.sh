#!/bin/sh
# What an arm misses on 104 to 127, and its chance.   judge.sh ARM     from the repo's root; seasons must be stored
H=tools/lib/audit/r24-04b8/trial4; R=tools/lib/audit/rule/rule.js; export OMP_NUM_THREADS=1
node $R judge $H/rule.json --trial=104-127 --head=today --build=$1 > $H/out/$1.txt & node $R chance $H/rule.json --seeds=104-127 --head=today --build=$1 --trials=${TR:-10000} > $H/out/$1-chance.txt; wait; sh $H/show.sh $1
