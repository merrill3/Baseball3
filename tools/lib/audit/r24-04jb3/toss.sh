#!/bin/sh
# tossof.js on 4 processes.   toss.sh COPY ARM.json CELL.json BALLS.f32 OUT.f32     from the repo's root
for i in 0 1 2 3; do node ./tools/lib/audit/r24-04jb3/tossof.js $1 $2 "$3" $4 $5.$i $i 4 & done; wait; cat $5.0 $5.1 $5.2 $5.3 > $5; rm $5.0 $5.1 $5.2 $5.3
