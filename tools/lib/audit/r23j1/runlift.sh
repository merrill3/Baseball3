#!/bin/bash
# R2.3j1: the paired Lift worth (liftworth.js) on seeds 1 and 2 for each point given as NAME=SET lines on stdin; one process.
cd "$(dirname "$0")/../../../.."
D=tools/lib/audit/r23j1/out/lift; mkdir -p $D
while read -r NAME SET; do for s in 1 2; do
  B3_TWEAK=tools/lib/audit/r23j1/tweak.js B3_J1="$SET" node tools/lib/audit/r23j1/liftworth.js --seed=$s > $D/$NAME.s$s.json
done; done
