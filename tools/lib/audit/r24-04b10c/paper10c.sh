# (from the repo root) paper10c.sh MIX ECACHE ARM.json OUT N    N pitches in four parts, joined
d=tools/lib/audit/r24-04b10c; for i in 1 2 3 4; do LEVERS="$(cat $3)" node $d/paper10c.js $1 $2 $(($5/4)) $4.p$i $i & done; wait; (gzip -dc $4.p1; for i in 2 3 4; do gzip -dc $4.p$i | tail -n +2; done) | gzip -1 > $4; rm $4.p[1-4]
