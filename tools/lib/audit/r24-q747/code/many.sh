#!/bin/bash
cd /tmp/claude-0/s/436410762147/scratchpad/v747/code/inst
A=tools/lib/audit/r24-07b2y3d2/arms
for s in 7 201 202 203 204 205 206 207 208 209 210 211; do
  LEVERS="$(cat $A/y7.json)" B3_TWEAK=tools/lib/audit/r24arch/tweak.js OUTJ=../runs/y7m$s.json node ../scripts/play.js 1000 $s > ../runs/y7m$s.txt 2>&1
done
echo done > ../runs/many.done
