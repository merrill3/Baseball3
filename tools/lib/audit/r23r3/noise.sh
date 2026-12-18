#!/bin/bash
# R2.3r3 step 0 (charter 5.6): the noise check's runs on the unchanged engine (the checked-out head, without r2 and r3),
# seeds never fitted. Usage: tools/lib/audit/r23r3/noise.sh MLB_CACHE_V2 OUT_DIR [SEEDS]
# Per seed k: m<k>.json (measure.js: the rule's season measures) and ledger<k>.json (runledger on a one-season engine
# cache of seed k). noise.js then judges the whole rule on every triple of these seeds.
set -e
MLB=$1; OUT=$2; SEEDS=${3:-4 5 6 7 8 9}
mkdir -p "$OUT"
job() {
  case "$1" in
    m*) node tools/lib/audit/r23r3/measure.js --seeds=${1#m} --out="$OUT/$1.json" > "$OUT/$1.txt" ;;
    l*) k=${1#l}
      rm -rf "$OUT/ecache$k"
      node tools/audit.js engine-cache --seasons=1 --seed=$k --out="$OUT/ecache$k" > "$OUT/ecache$k.log"
      node tools/runledger.js --mlb="$MLB" --engine="$OUT/ecache$k" --json="$OUT/ledger$k.json" > "$OUT/ledger$k.txt"
      rm -rf "$OUT/ecache$k" ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
for k in $SEEDS; do echo l$k; echo m$k; done | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
