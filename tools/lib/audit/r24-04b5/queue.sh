#!/bin/sh
# Several arms in one queue, four seasons at a time.   queue.sh PIT_DIR < lines of: ARM COPY LEVERS SEED     from the repo's root
export P=$1; xargs -P ${JOBS:-4} -L1 sh -c 'JOBS=1 sh tools/lib/audit/r24-04b5/play.sh $P $0 $1 $2 $3'
