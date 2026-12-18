#!/bin/bash
# R2.3j3f (d): one sweep point, three engine seasons (seeds 1-3, r23j3c/point.js) with r23j3f/tweak.js, then the league line, the mix,
# Lift's curve (r23j3e/curve.js) and the run ledger (tools/runledger.js). Measuring only; js/ and tune.js untouched.
#   sweep.sh NAME 'LEVERS-JSON' [K1]   LEVERS as tweak.js reads them ('{}' = the base itself); K1 lays j3d's K1 point under it.
#   SEED=N starts the three seasons at seed N (default 1). The seasons go to $SCR/NAME (default /tmp/j3f), which must not exist yet.
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; LEV=$2; BASE=$3; A=tools/lib/audit; R=$A/r23j3f; SCR=${SCR:-/tmp/j3f}; D=$R/out/sweep; mkdir -p $SCR $D
E=$SCR/$NAME
if [ -e "$E" ]; then echo "$E exists: pick a new name"; exit 1; fi
echo "point: $NAME base ${BASE:-head} levers $LEV" > $D/$NAME.txt
B3_TWEAK=$R/tweak.js B3_J3F="$LEV" B3_J3F_BASE=$BASE node $A/r23j3c/point.js $E ${SEED:+--seed=$SEED} >> $D/$NAME.txt 2>&1
node $A/r23d4/league.js $E >> $D/$NAME.txt
node $A/r23j3c/mix.js $E --edges=-5,23.51,27.98,31.92,36.58,71.59 --json=$D/$NAME.mix.json > $D/$NAME.mix.txt
node --max-old-space-size=6000 $A/r23j3e/curve.js $E --json=$D/$NAME.curve.json > $D/$NAME.curve.txt 2>&1
node --max-old-space-size=6000 tools/runledger.js --mlb=$HOME/b3-audit/cache --engine=$E --json=$D/$NAME.ledger.json > $D/$NAME.ledger.txt 2>&1
echo "done $NAME"
