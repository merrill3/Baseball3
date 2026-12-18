#!/bin/bash
# R2.3i: the run ledgers for the drift guard's base and its reshuffle test (state.md 243).
# Usage: tools/lib/audit/r23i/ledgers.sh MLB_CACHE OUT_DIR JOB [JOB ...]
#   JOB = SEED:SEASONS, e.g. 4:1 (one season on seed 4) or 10:3 (seasons on seeds 10, 11, 12, pooled in one ledger).
# Each job: node tools/audit.js engine-cache --seasons=SEASONS --seed=SEED into a scratch cache, then
# node tools/runledger.js --mlb=MLB_CACHE --engine=that --json=OUT_DIR/ledger-sSEED-nSEASONS.json; the engine cache is removed
# afterwards (it is about 22 MB a season). Four jobs at a time (B3_JOBS to change it).
set -e
MLB=$1; OUT=$2; shift 2
mkdir -p "$OUT"
one() {
  local seed=${1%%:*} n=${1##*:}
  local eng="$OUT/ecache-s$seed-n$n"
  rm -rf "$eng"
  node tools/audit.js engine-cache --seasons=$n --seed=$seed --out="$eng" > "$OUT/ecache-s$seed-n$n.log"
  node tools/runledger.js --mlb="$MLB" --engine="$eng" --json="$OUT/ledger-s$seed-n$n.json" > "$OUT/ledger-s$seed-n$n.txt"
  rm -rf "$eng"
  echo "done $1"
}
export -f one; export MLB OUT
printf '%s\n' "$@" | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'one {}'
