#!/bin/bash
# R2.3j3a: one point. run.sh NAME SETTINGS.json [keep]
# Three engine seasons (seeds 1-3) under tweak.js with B3_J3A=SETTINGS.json (point.js), then the league line (r23d4/league.js), fly
# balls by direction (r23d4/flydir.js), the curve (r23-ideas/lift.js), the opposite-field mix (r23d4b/oppomix.js), the depth table
# at MLB's fifths (depthtab.js), the per-pitch slopes (r23j1/perpitch.js) and the run ledger (tools/runledger.js --json). Outputs in
# tools/lib/audit/r23j3a/out/pts/NAME.*; the cache in $SCR/NAME (deleted unless "keep"). Measuring only.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; SET=$2; D=tools/lib/audit/r23j3a/out/pts; SCR=${SCR:-/tmp/claude-0/s/992544798209/scratchpad/ec}; mkdir -p $D $SCR
E=$SCR/$NAME; rm -rf $E; echo "point: $SET $(cat $SET | head -c 600)" > $D/$NAME.txt
B3_TWEAK=tools/lib/audit/r23j3a/tweak.js B3_J3A="$SET" node tools/lib/audit/r23j3a/point.js $E >> $D/$NAME.txt 2>&1
node tools/lib/audit/r23d4/league.js $E >> $D/$NAME.txt
node tools/lib/audit/r23d4/flydir.js $E >> $D/$NAME.txt
node tools/lib/audit/r23-ideas/lift.js $E | head -3 >> $D/$NAME.txt
node tools/lib/audit/r23d4b/oppomix.js $E >> $D/$NAME.txt
node tools/lib/audit/r23j3a/depthtab.js $E --edges=-1.73,25.62,29.3,32.78,37.1,67.59 --json=$D/$NAME.depth.json >> $D/$NAME.txt
node --max-old-space-size=6000 tools/lib/audit/r23j1/perpitch.js $E --json=$D/$NAME.perpitch.json > $D/$NAME.perpitch.txt 2>&1
node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$D/$NAME.ledger.json > $D/$NAME.ledger.txt 2>&1
[ "$3" = keep ] || rm -rf $E
echo "done $NAME"
