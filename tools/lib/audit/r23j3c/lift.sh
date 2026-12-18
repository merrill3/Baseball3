#!/bin/bash
# R2.3j3c: the paired Lift worth (r23j1/liftworth.js: Swing Path +1 / -1 SD, 2,000 games) on seeds 1 and 2 at a point. lift.sh NAME SETTINGS.json
cd "$(dirname "$0")/../../../.."
D=tools/lib/audit/r23j3c/out/lift; mkdir -p $D
for s in 1 2; do B3_TWEAK=tools/lib/audit/r23j3c/tweak.js B3_J3C="$2" node tools/lib/audit/r23j1/liftworth.js --seed=$s > $D/$1.s$s.json; done
