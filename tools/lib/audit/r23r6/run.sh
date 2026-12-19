#!/bin/bash
# R2.3r6 (copied from r23r5/run.sh, on the fresh seeds 13-15; R5 on 16-18 with SEEDS=16,17,18): one full set of runs on the checked-out engine (the
# "before" on the starting head, or the "after"), for the drift guard and the pre-set rule (state.md 337).
# Usage: [SEEDS=13,14,15] [MEASURE=...] tools/lib/audit/r23r6/run.sh MLB_CACHE_V2 OUT_DIR   (the before: from a worktree of the
# starting head 55c41ec with tools/lib/audit/r23r6 copied in and MEASURE=tools/lib/audit/r23r5/measure.js, then r6's measure on it)
# Makes, four jobs at a time: bat.json / pitch.json (the ladders, first seed), sN.json (seasontest per seed), mN.json (the
# measure: errors, the earned share and the answer key by seed), ledger.json (runledger on an engine cache of three seasons from
# the first seed), then drift.json (node tools/driftcheck.js make). B3_TWEAK passes through to every job.
set -e
MLB=$1; OUT=$2
SEEDS=${SEEDS:-13,14,15}; S1=${SEEDS%%,*}
MEASURE=${MEASURE:-tools/lib/audit/r23r6/measure.js}
mkdir -p "$OUT"
job() {
  case "$1" in
    bat) node tools/batladder.js --links=both --seed=$S1 --json="$OUT/bat.json" > "$OUT/bat.txt" ;;
    pitch) node tools/pitchladder.js --seed=$S1 --json="$OUT/pitch.json" > "$OUT/pitch.txt" ;;
    s*) node tools/seasontest.js --seed=${1#s} --json="$OUT/$1.json" > "$OUT/$1.txt" ;;
    m*) node $MEASURE --seeds=${1#m} --out="$OUT/$1.json" > "$OUT/$1.txt" ;;
    ledger)
      rm -rf "$OUT/ecache"
      node tools/audit.js engine-cache --seasons=3 --seed=$S1 --out="$OUT/ecache" > "$OUT/ecache.log"
      node tools/runledger.js --mlb="$MLB" --engine="$OUT/ecache" --json="$OUT/ledger.json" > "$OUT/ledger.txt"
      rm -rf "$OUT/ecache" ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT SEEDS S1 MEASURE
printf '%s\n' ledger $(for k in ${SEEDS//,/ }; do echo s$k; done) bat pitch $(for k in ${SEEDS//,/ }; do echo m$k; done) | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
node tools/driftcheck.js make --bat="$OUT/bat.json" --pitch="$OUT/pitch.json" --season="$(for k in ${SEEDS//,/ }; do printf "%s," "$OUT/s$k.json"; done | sed "s/,$//")" \
  --ledger="$OUT/ledger.json" --out="$OUT/drift.json"
echo "made $OUT/drift.json"
