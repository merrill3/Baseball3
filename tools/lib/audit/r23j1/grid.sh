#!/bin/bash
# R2.3j1: one grid point. grid.sh NAME 'misLate=10,sprayLA=1.5[,Section.key=v...]'
# Three engine seasons (seeds 1-3) under tweak.js at the point (point.js), then the league line (r23d4/league.js), fly balls by
# direction (r23d4/flydir.js), the curve (r23-ideas/lift.js), the opposite-field mix (r23d4b/oppomix.js), the per-ball term split
# (terms.js), the per-pitch misread slope (perpitch.js) and the run ledger (tools/runledger.js --json). Outputs in
# tools/lib/audit/r23j1/out/grid/NAME.*; the cache in $SCR (deleted after). Measuring only.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; SET=$2; D=tools/lib/audit/r23j1/out/grid; SCR=${SCR:-/tmp/claude-0/s/967573390644/scratchpad/ec}; mkdir -p $D $SCR
E=$SCR/$NAME; rm -rf $E; echo "point: $SET" > $D/$NAME.txt
B3_TWEAK=tools/lib/audit/r23j1/tweak.js B3_J1="$SET" node tools/lib/audit/r23j1/point.js $E >> $D/$NAME.txt 2>&1
node tools/lib/audit/r23d4/league.js $E >> $D/$NAME.txt
node tools/lib/audit/r23d4/flydir.js $E >> $D/$NAME.txt
node tools/lib/audit/r23-ideas/lift.js $E | head -3 >> $D/$NAME.txt
node tools/lib/audit/r23d4b/oppomix.js $E >> $D/$NAME.txt
node tools/lib/audit/r23j1/terms.js $E/terms.tsv >> $D/$NAME.txt
node --max-old-space-size=6000 tools/lib/audit/r23j1/perpitch.js $E --json=$D/$NAME.perpitch.json > $D/$NAME.perpitch.txt 2>&1
node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$D/$NAME.ledger.json > $D/$NAME.ledger.txt 2>&1
rm -rf $E
echo "done $NAME"
