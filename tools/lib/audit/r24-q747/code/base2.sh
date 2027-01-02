#!/bin/bash
cd /tmp/claude-0/s/436410762147/scratchpad/v747/code/lite2
for f in earned box boxtext missedcatches groundsteal anchor audit ball game; do
  s=$(date +%s); node tools/test.js $f.test > ../runs/base2-$f.txt 2>&1; rc=$?; e=$(date +%s)
  echo "$f rc=$rc secs=$((e-s)) $(tail -1 ../runs/base2-$f.txt | cut -c1-60)" >> ../runs/base2.txt
done
