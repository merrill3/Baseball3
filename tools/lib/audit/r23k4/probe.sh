#!/bin/bash
# R2.3k4: one candidate on one seed. usage: tools/lib/audit/r23k4/probe.sh MODE:S SEED [OUTDIR]
# (MODE:S as tweak.js's B3_K4). Writes OUTDIR/MODE_S-sSEED.season.json (seasontest) and .k4.json (engine.js).
S=$1; D=$2; H=$(cd "$(dirname "$0")" && pwd); O=${3:-$H/out/runs}; mkdir -p $O; cd "$H/../../../.."
export B3_TWEAK=$H/tweak.js B3_K4=$S
T=$(echo $S | tr ':' '_')
node tools/seasontest.js --seed=$D --json=$O/$T-s$D.season.json > $O/$T-s$D.season.txt 2>&1 &
node tools/lib/audit/r23k4/engine.js --seed=$D --json=$O/$T-s$D.k4.json > $O/$T-s$D.k4.txt 2>&1 &
wait
