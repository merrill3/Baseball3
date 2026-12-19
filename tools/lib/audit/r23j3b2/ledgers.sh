#!/bin/bash
# R2.3j3b2: the run ledger of each one-season engine cache in DIR (s<seed>/), against MLB's cache v2: DIR/ledger<seed>.json.
#   ledgers.sh DIR "SEEDS" [MLB_CACHE]   (two at a time: each holds MLB's cache, about 5 GB)
set -e
cd "$(dirname "$0")/../../../.."
D=$1; SEEDS=$2; MLB=${3:-$HOME/b3-audit/cache}
for k in $SEEDS; do echo $k; done | xargs -P ${B3_LJOBS:-2} -I{} sh -c "node --max-old-space-size=6000 tools/runledger.js --mlb=$MLB --engine=$D/s{} --json=$D/ledger{}.json > $D/ledger{}.txt 2>&1"
echo "ledgers done: $SEEDS"
