#!/bin/sh
# toss25.js on 4 processes.   toss.sh COPY ARM.json BALLS.f32 OUT.f32 [DRAWS]     from the repo's root
for i in 0 1 2 3; do node ./tools/lib/audit/r24-04b25/toss25.js $1 "$2" $3 $4.$i $i 4 $5 & done; wait; cat $4.0 $4.1 $4.2 $4.3 > $4; rm $4.0 $4.1 $4.2 $4.3
