#!/bin/bash
# R2.3r3 (copied from r23r2/run.sh): one full set of runs on the checked-out engine (the "before" on the starting head, or the "after"), for the drift
# guard and the pre-set rule (state.md 304). Usage: tools/lib/audit/r23r3/run.sh MLB_CACHE_V2 OUT_DIR
# Makes, four jobs at a time: bat.json / pitch.json (the ladders, seed 1), s1-3.json (seasontest seeds 1-3), m1-3.json
# (measure.js, the errors by seed), ledger.json (runledger on an engine cache of seasons on seeds 1-3), then
# drift.json (node tools/driftcheck.js make). B3_TWEAK passes through to every job.
set -e
MLB=$1; OUT=$2
mkdir -p "$OUT"
job() {
  case "$1" in
    bat) node tools/batladder.js --links=both --json="$OUT/bat.json" > "$OUT/bat.txt" ;;
    pitch) node tools/pitchladder.js --json="$OUT/pitch.json" > "$OUT/pitch.txt" ;;
    s*) node tools/seasontest.js --seed=${1#s} --json="$OUT/$1.json" > "$OUT/$1.txt" ;;
    m*) node tools/lib/audit/r23r3/measure.js --seeds=${1#m} --out="$OUT/$1.json" > "$OUT/$1.txt" ;;
    ledger)
      rm -rf "$OUT/ecache"
      node tools/audit.js engine-cache --seasons=3 --seed=1 --out="$OUT/ecache" > "$OUT/ecache.log"
      node tools/runledger.js --mlb="$MLB" --engine="$OUT/ecache" --json="$OUT/ledger.json" > "$OUT/ledger.txt"
      rm -rf "$OUT/ecache" ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
printf '%s\n' ledger s1 s2 s3 bat pitch m1 m2 m3 | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
node tools/driftcheck.js make --bat="$OUT/bat.json" --pitch="$OUT/pitch.json" --season="$OUT/s1.json,$OUT/s2.json,$OUT/s3.json" \
  --ledger="$OUT/ledger.json" --out="$OUT/drift.json"
echo "made $OUT/drift.json"
