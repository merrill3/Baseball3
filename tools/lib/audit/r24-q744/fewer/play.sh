#!/bin/sh
# one season at a time, every output under this folder:  sh play.sh "ARM ..." "SEED ..."
H=/tmp/claude-0/s/436410762147/scratchpad/v744/fewer; cd $H/copy || exit 1
for s in $2; do for a in $1; do o=$H/out/$a-$s.json; [ -e $o ] && continue
  OUT=$o.tmp LEVERS="$(cat $H/arms/$a.json)" B3_TWEAK=$H/cnt.js node $H/run.js $s >> $H/out/log.txt 2>&1 && mv $o.tmp $o || echo "FAILED $a $s" >> $H/out/log.txt; done; done
echo "pass done: $1 / $2" >> $H/out/log.txt
