#!/bin/bash
cd /tmp/claude-0/s/436410762147/scratchpad/v751/code/inst
Y="$(cat tools/lib/audit/r24-07b2y3d3/arms/y8.json)"
printf '%s\n' 7 8 301 302 303 304 305 306 307 308 309 310 311 312 313 314 | xargs -P 4 -I{} sh -c 'LEVERS="$0" B3_TWEAK=tools/lib/audit/r24arch/tweak.js OUTJ=../runs/y8_{}.json node ../my/rec.js 1000 {} > ../runs/y8_{}.txt 2>&1' "$Y"
echo done > ../runs/many.done
