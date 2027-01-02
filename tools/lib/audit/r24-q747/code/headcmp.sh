#!/bin/bash
S=/tmp/claude-0/s/436410762147/scratchpad/v747/code; T=$S/tree/tools/lib/audit
for seed in 7 8 301 302; do for d in lite liteH; do cd $S/$d
  echo "off $seed $d $(node tools/gametest.js 1000 $seed 2>&1 | tail -2 | tr '\n' ' ')" >> $S/runs/headcmp.txt
  echo "joined3 $seed $d $(LEVERS="$(cat $T/r24-07b2pt1/arms/joined3.json)" B3_TWEAK=tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 $seed 2>&1 | tail -2 | tr '\n' ' ')" >> $S/runs/headcmp.txt
done; done; echo done >> $S/runs/headcmp.txt
