#!/bin/bash
# R2.3d4: one sweep point. sweep.sh NAME 'SWING.key=value' JOB (JOB: s1, s2 = paired replays on seed 1 / 2; cache = 3 engine seasons, seed 1,
# then the league line and lift.js's curve). Outputs in tools/lib/audit/r23d4/out/NAME-*.txt; the cache in $SCR (deleted after).
set -e
cd "$(dirname "$0")/../../../.."
NAME=$1; SET=$2; JOB=$3; D=tools/lib/audit/r23d4/out; SCR=${SCR:-/tmp/r23d4}; mkdir -p $D $SCR
case $JOB in
  s1|s2) node tools/lib/audit/r23d4/split.js --games=2000 --seed=${JOB#s} --set=$SET --json=$D/$NAME-$JOB.json > $D/$NAME-$JOB.txt 2>&1 ;;
  cache)
    K=${SET%%=*}; V=${SET#*=}; T=$SCR/$NAME-tweak.js
    echo "module.exports = (B3) => { const ks = '$K'.split('.'); let o = B3.tune; for (const k of ks.slice(0, -1)) o = o[k]; o[ks[ks.length - 1]] = $V; };" > $T
    rm -rf $SCR/$NAME-ec; B3_TWEAK=$T node tools/audit.js engine-cache --seasons=3 --seed=1 --out=$SCR/$NAME-ec > $D/$NAME-cache.txt 2>&1
    node tools/lib/audit/r23d4/league.js $SCR/$NAME-ec >> $D/$NAME-cache.txt
    node tools/lib/audit/r23-ideas/lift.js $SCR/$NAME-ec >> $D/$NAME-cache.txt
    node tools/lib/audit/r23d4/flies.js $SCR/$NAME-ec > $D/flies-$NAME.txt
    node tools/lib/audit/r23d4/shape.js $SCR/$NAME-ec > $D/shape-$NAME.txt
    rm -rf $SCR/$NAME-ec ;;
esac
