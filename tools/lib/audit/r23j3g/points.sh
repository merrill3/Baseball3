#!/bin/bash
# R2.3j3g: one point's three engine seasons (seeds 1-3; r23j3c/point.js, the same play as `audit.js engine-cache --seasons=3 --seed=1`
# with the tweak laid over), kept in $SCR/NAME. Measuring only.
#   points.sh NAME, NAME = head (no tweak) | C3 | K1-combo (K1: C3 + r23j3d/out/set/K1-combo.json)
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; A=tools/lib/audit; SCR=${SCR:-/tmp/j3g}; E=$SCR/$NAME; mkdir -p $SCR; rm -rf $E
if [ "$NAME" != head ]; then
  export B3_TWEAK=$A/r23j3d/tweak.js B3_J3D=$A/r23j3c/out/set/C3.json
  [ "$NAME" = C3 ] || export B3_J3D_ADD=$A/r23j3d/out/set/$NAME.json
fi
node $A/r23j3c/point.js $E --seasons=3 --seed=${SEED:-1} > $SCR/$NAME.log 2>&1
echo "done $NAME"
