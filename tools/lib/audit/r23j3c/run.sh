#!/bin/bash
# R2.3j3c: one point. run.sh NAME SETTINGS.json [keep]
# Three engine seasons (seeds 1-3) under tweak.js with B3_J3C=SETTINGS.json (point.js), then the league line (r23d4/league.js), fly
# balls by direction (r23d4/flydir.js), the curve (r23-ideas/lift.js), the opposite-field mix (r23d4b/oppomix.js), fly balls at MLB's
# fly-ball depth fifths (r23j3a/depthtab.js), the batted-ball mix at MLB's balls-in-play fifths (mix.js), the pop-ups' terms
# (poptab.js), K and whiffs by type (r23j3a/ktype.js) and the run ledger (tools/runledger.js --json). Outputs in out/pts/NAME.*; the
# cache in $SCR/NAME (deleted unless "keep"). Measuring only.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; SET=$2; A=tools/lib/audit; D=$A/r23j3c/out/pts; SCR=${SCR:-/tmp/j3c}; mkdir -p $D $SCR
E=$SCR/$NAME; rm -rf $E; echo "point: $SET $(head -c 900 $SET)" > $D/$NAME.txt
B3_TWEAK=$A/r23j3c/tweak.js B3_J3C="$SET" node $A/r23j3c/point.js $E >> $D/$NAME.txt 2>&1
node $A/r23d4/league.js $E >> $D/$NAME.txt
node $A/r23d4/flydir.js $E >> $D/$NAME.txt
node $A/r23-ideas/lift.js $E | head -3 >> $D/$NAME.txt
node $A/r23d4b/oppomix.js $E >> $D/$NAME.txt
node $A/r23j3a/depthtab.js $E --edges=-1.73,25.62,29.3,32.78,37.1,67.59 --json=$D/$NAME.depth.json >> $D/$NAME.txt
node $A/r23j3c/mix.js $E --edges=-5,23.51,27.98,31.92,36.58,71.59 --json=$D/$NAME.mix.json > $D/$NAME.mix.txt
node $A/r23j3c/poptab.js $E --json=$D/$NAME.pop.json > $D/$NAME.pop.txt
node $A/r23j3a/ktype.js $E > $D/$NAME.ktype.txt
node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$D/$NAME.ledger.json > $D/$NAME.ledger.txt 2>&1
mkdir -p $SCR/terms; cp $E/terms.tsv $SCR/terms/$NAME.tsv 2>/dev/null || true
[ "$3" = keep ] || rm -rf $E
echo "done $NAME"
