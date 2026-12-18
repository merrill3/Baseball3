#!/bin/bash
# R2.3j3f (from r23j3e/seasons.sh, outputs here): one point's three engine seasons (seeds 1-3, r23j3c/point.js), kept in $SCR/NAME for the curve (curve.js). Measuring only.
#   seasons.sh NAME, NAME = head (no tweak: today's engine) | C3 (r23j3c/out/set/C3.json under r23j3d/tweak.js) | any r23j3d/out/set
#   name laid over C3 (E1-dloss-mlb, K1-combo). Then the league line (r23d4/league.js) and the mix (r23j3c/mix.js) into out/pts/NAME.*.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; A=tools/lib/audit; R=$A/r23j3f; SCR=${SCR:-/tmp/j3f}; D=$R/out/pts; mkdir -p $SCR $D
E=$SCR/$NAME; rm -rf $E
if [ "$NAME" != head ]; then
  export B3_TWEAK=$A/r23j3d/tweak.js B3_J3D=$A/r23j3c/out/set/C3.json
  [ "$NAME" = C3 ] || export B3_J3D_ADD=$A/r23j3d/out/set/$NAME.json
fi
echo "point: $NAME ${B3_TWEAK:+(C3 + ${B3_J3D_ADD:-nothing})}" > $D/$NAME.txt
node $A/r23j3c/point.js $E >> $D/$NAME.txt 2>&1
unset B3_TWEAK B3_J3D B3_J3D_ADD
node $A/r23d4/league.js $E >> $D/$NAME.txt
node $A/r23j3c/mix.js $E --edges=-5,23.51,27.98,31.92,36.58,71.59 --json=$D/$NAME.mix.json > $D/$NAME.mix.txt
echo "done $NAME"
