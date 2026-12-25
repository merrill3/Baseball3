#!/bin/sh
# A played arm's gates: depth, launch bands, types (played.py), 512's totals, MLB's hitters on our balls.   SCR=.. sh read.sh ARM SEEDS(901,902,..)     writes out/ARM-played.txt and out/ARM-totals.txt
cd "$(dirname "$0")/../../../.."; D=tools/lib/audit/r24-04b23; for f in $SCR/pit16/$1-*; do ln -sf $f $SCR/pit/; done; [ -n "$3" ] && T=$1-$3 || T=$1
python3 $D/played.py $1:$2 > $D/out/$T-played.txt & python3 tools/lib/audit/r24-04jb3/lines.py $1:$2 > $SCR/$T.l & python3 tools/lib/audit/r24-04jb4/balls.py $1:$2 > $SCR/$T.b & wait
cat $SCR/$T.l $SCR/$T.b > $D/out/$T-totals.txt; grep "ev\|gates\|launch b\|  ours\|pull$\|fouls\|launch$" $D/out/$T-played.txt; head -1 $SCR/$T.l; tail -1 $SCR/$T.b
