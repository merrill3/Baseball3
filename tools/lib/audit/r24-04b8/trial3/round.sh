#!/bin/sh
# A round: its 12 seasons, then what misses and the chance.   round.sh ARM POINT.json PROBE_COPY PIT_DIR [SEEDS_FROM SEEDS_TO]     from the repo's root
H=tools/lib/audit/r24-04b8/trial3; F=${5:-104}; Z=${6:-115}; N=$1; [ $F = 104 ] || N=$1-$F; export OMP_NUM_THREADS=1
for s in $(seq $F $Z); do echo $1 $3 $2 $s; done | sh $H/play.sh $4 | grep -v "queue ended" && exit 1
node tools/lib/audit/rule/rule.js judge $H/rule.json --trial=$F-$Z --head=today --build=$1 > $H/out/$N.txt & node tools/lib/audit/rule/rule.js chance $H/rule.json --seeds=$F-$Z --head=today --build=$1 --trials=${TR:-2000} > $H/out/$N-chance.txt; wait; sh $H/show.sh $N
