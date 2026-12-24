#!/bin/sh
# A round: its 12 seasons, then what misses and the chance.   round.sh ARM POINT.json PROBE_COPY PIT_DIR     from the repo's root
H=tools/lib/audit/r24-04b8/trial2; for s in $(seq 104 115); do echo $1 $3 $2 $s; done | $H/play.sh $4 && node tools/lib/audit/rule/rule.js judge $H/rule.json --trial=104-115 --head=today --build=$1 > $H/out/$1.txt; node tools/lib/audit/rule/rule.js chance $H/rule.json --head=today --build=$1 --trials=${T:-2000} > $H/out/$1-chance.txt; $H/show.sh $1
