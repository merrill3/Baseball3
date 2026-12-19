#!/bin/bash
# R2.3r5 (copied from r23r3/run.sh, on the fresh seeds 10-12, charter 5.8): one full set of runs on the checked-out engine (the
# "before" on the starting head, or the "after"), for the drift guard and the pre-set rule (state.md 321).
# Usage: tools/lib/audit/r23r5/run.sh MLB_CACHE_V2 OUT_DIR   (on the before, run from a worktree of the starting head with tools/lib/audit/r23r5 copied in)
# Makes, four jobs at a time: bat.json / pitch.json (the ladders, seed 10), s10-12.json (seasontest seeds 10-12), m10-12.json
# (r23r5/measure.js: errors, the earned share and the answer key by seed), ledger.json (runledger on an engine cache of the
# seasons of seeds 10-12), then drift.json (node tools/driftcheck.js make). B3_TWEAK passes through to every job.
set -e
MLB=$1; OUT=$2
mkdir -p "$OUT"
job() {
  case "$1" in
    bat) node tools/batladder.js --links=both --seed=10 --json="$OUT/bat.json" > "$OUT/bat.txt" ;;
    pitch) node tools/pitchladder.js --seed=10 --json="$OUT/pitch.json" > "$OUT/pitch.txt" ;;
    s*) node tools/seasontest.js --seed=${1#s} --json="$OUT/$1.json" > "$OUT/$1.txt" ;;
    m*) node tools/lib/audit/r23r5/measure.js --seeds=${1#m} --out="$OUT/$1.json" > "$OUT/$1.txt" ;;
    ledger)
      rm -rf "$OUT/ecache"
      node tools/audit.js engine-cache --seasons=3 --seed=10 --out="$OUT/ecache" > "$OUT/ecache.log"
      node tools/runledger.js --mlb="$MLB" --engine="$OUT/ecache" --json="$OUT/ledger.json" > "$OUT/ledger.txt"
      rm -rf "$OUT/ecache" ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
printf '%s\n' ledger s10 s11 s12 bat pitch m10 m11 m12 | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
node tools/driftcheck.js make --bat="$OUT/bat.json" --pitch="$OUT/pitch.json" --season="$OUT/s10.json,$OUT/s11.json,$OUT/s12.json" \
  --ledger="$OUT/ledger.json" --out="$OUT/drift.json"
echo "made $OUT/drift.json"
