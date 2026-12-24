#!/bin/sh
# How far the tool's "judge of 24" swings when it sees only 24 seasons: 24 random subsets of 24 out of the mend's 72 stored seasons.   swing75.sh POOL_DIR (arms head and build, all 72 seeds)     from the repo's root
export P=$1; python3 -c "
import random; random.seed(1); S=[*range(104,128),*range(329,353),*range(401,425)]
for i in range(24): print(','.join(map(str,sorted(random.sample(S,24)))))" | xargs -P4 -I{} sh -c 'node tools/lib/audit/rule/rule.js chance tools/lib/audit/r24-04b9/second/rule2.json --seeds={} --head=head --build=build --dir=$P --trials=3000 --quick | grep -E "judge of 24" | sed "s/.*every line \([0-9.]*\) .*/\1/"' | sort -n | tr '\n' ' '; echo
