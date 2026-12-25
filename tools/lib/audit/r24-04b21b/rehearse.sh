#!/bin/sh
# A point rehearsed on loose leagues: games, sums, all 490 lines, the gates.   SCR=.. COPY=.. rehearse.sh NAME ARM.json|none FROM-TO [BASE_ARM]     from the repo's root; stops at the first step that fails
set -e; D=tools/lib/audit/r24-04b21b; for s in $(seq ${3%-*} ${3#*-}); do echo $1 $2 $s; done | SUMS=1 SUMDIR=$SCR/ls sh $D/play.sh $SCR/pit $COPY > /dev/null
sh $D/judge.sh $SCR/ls $SCR/lo $1 $3; python3 $D/gates.py $SCR/ls $1 $3 $SCR/lo/judge-$1-$3.txt ${4:-w2}
