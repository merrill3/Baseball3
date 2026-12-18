#!/bin/sh
# R2.3s1: runs engine.js for each tweak named (tweaks/NAME.js) on seeds 1 and 2, four at a time. sh tools/lib/audit/r23s1/sweep.sh NAME ...
cd "$(dirname "$0")"
for n in "$@"; do for s in 1 2; do echo "$n $s"; done; done | xargs -P 4 -n 2 sh -c 'B3_TWEAK=$PWD/tweaks/$0.js node engine.js --seed=$1 --json=out/$0-s$1.json'
