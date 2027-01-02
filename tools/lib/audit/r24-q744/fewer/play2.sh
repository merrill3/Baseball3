#!/bin/sh
# the same on seasons of our own (text seeds, none of the project's numbered ones), one at a time, after the first job ends
H=/tmp/claude-0/s/436410762147/scratchpad/v744/fewer; cd $H/copy || exit 1
while ! grep -q "pass done: y6f" $H/out/log.txt; do sleep 5; done
mkdir -p $H/out2
for s in $2; do for a in $1; do o=$H/out2/$a-$s.json; [ -e $o ] && continue
  OUT=$o.tmp LEVERS="$(cat $H/arms/$a.json)" B3_TWEAK=$H/cnt.js node $H/run2.js $s >> $H/out2/log.txt 2>&1 && mv $o.tmp $o || echo "FAILED $a $s" >> $H/out2/log.txt; done; done
echo "pass done: $1 / $2" >> $H/out2/log.txt
