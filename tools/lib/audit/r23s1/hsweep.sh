#!/bin/sh
# R2.3s1: for each tweak named (tweaks/NAME.js), the pitch ladder (hanger rows) on seeds 1-3 and engine.js on seeds 1-2, three at a time.
#   sh tools/lib/audit/r23s1/hsweep.sh NAME ...
cd "$(dirname "$0")"
R=$(cd ../../../.. && pwd)
for n in "$@"; do for s in 1 2 3; do echo "pl $n $s"; done; for s in 1 2; do echo "en $n $s"; done; done | xargs -P 3 -n 3 sh -c '
  if [ "$0" = pl ]; then B3_TWEAK=$PWD/tweaks/$1.js node '"$R"'/tools/pitchladder.js --seed=$2 --json=out/pl-$1-s$2.json > /dev/null
  else B3_TWEAK=$PWD/tweaks/$1.js node engine.js --seed=$2 --json=out/$1-s$2.json; fi'
