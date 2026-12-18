#!/bin/bash
# R2.3j3d: one job of a sweep point. job.sh NAME KIND, KIND = seasons | s1 | s2. The point is C3 (r23j3c/out/set/C3.json) with
# out/set/NAME.json laid over it (tweak.js's B3_J3D_ADD; "C3" = C3 alone).
#   seasons: three engine seasons (r23j3c/point.js, seeds 1-3) -> the league line (r23d4/league.js), the mix (r23j3c/mix.js at MLB's
#            balls-in-play fifths), the plane against depth (attack.js) and the run ledger (tools/runledger.js --json); outputs in
#            out/pts/NAME.*, the cache in $SCR/NAME (deleted unless KEEP=1);
#   s1, s2:  the paired Lift split (split.js, 2,000 games, that seed) -> out/split/NAME.sN.*.
# Measuring only.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; KIND=$2; A=tools/lib/audit; R=$A/r23j3d; SCR=${SCR:-/tmp/j3d}; mkdir -p $SCR $R/out/pts $R/out/split
export B3_TWEAK=$R/tweak.js B3_J3D=$A/r23j3c/out/set/C3.json
[ "$NAME" = C3 ] || export B3_J3D_ADD=$R/out/set/$NAME.json
if [ "$KIND" = seasons ]; then
  E=$SCR/$NAME; D=$R/out/pts; rm -rf $E
  echo "point: C3 + ${B3_J3D_ADD:-nothing} $( [ -n "$B3_J3D_ADD" ] && cat $B3_J3D_ADD )" > $D/$NAME.txt
  node $A/r23j3c/point.js $E >> $D/$NAME.txt 2>&1
  unset B3_TWEAK B3_J3D B3_J3D_ADD
  node $A/r23d4/league.js $E >> $D/$NAME.txt
  node $A/r23j3c/mix.js $E --edges=-5,23.51,27.98,31.92,36.58,71.59 --json=$D/$NAME.mix.json > $D/$NAME.mix.txt
  node $R/attack.js $E --json=$D/$NAME.attack.json > $D/$NAME.attack.txt
  node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$D/$NAME.ledger.json > $D/$NAME.ledger.txt 2>&1
  [ "$KEEP" = 1 ] || rm -rf $E
else
  S=${KIND#s}
  node $R/split.js --seed=$S --json=$R/out/split/$NAME.s$S.json > $R/out/split/$NAME.s$S.txt 2>&1
fi
echo "done $NAME $KIND"
