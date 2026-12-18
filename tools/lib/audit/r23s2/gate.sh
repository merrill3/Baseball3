#!/bin/bash
# R2.3s2: the drift guard's run on this engine (state.md 257): ladders seed 1, seasontest seeds 1-3, and the run ledger
# (engine-cache, three seasons on seed 1, against cache v2), four jobs at a time, then driftcheck.js make.
# Usage: tools/lib/audit/r23s2/gate.sh TAG MLB_CACHE   (outputs in tools/lib/audit/r23s2/out/TAG/; B3_TWEAK passes through;
# KEEP_ECACHE=DIR keeps the engine cache there)
set -e
TAG=$1; MLB=$2; OUT=tools/lib/audit/r23s2/out/$TAG
mkdir -p "$OUT"
job() {
  case $1 in
    bat) node tools/batladder.js --links=both --seed=1 --json="$OUT/bat.json" > "$OUT/bat.txt" ;;
    pitch) node tools/pitchladder.js --seed=1 --json="$OUT/pitch.json" > "$OUT/pitch.txt" ;;
    s1|s2|s3) node tools/seasontest.js --seed=${1#s} --json="$OUT/season$1.json" > "$OUT/season$1.txt" ;;
    ledger) rm -rf "$OUT/ecache"; node tools/audit.js engine-cache --seasons=3 --seed=1 --out="$OUT/ecache" > "$OUT/ecache.log"
            node tools/runledger.js --mlb="$MLB" --engine="$OUT/ecache" --json="$OUT/ledger.json" > "$OUT/ledger.txt"
            if [ -n "$KEEP_ECACHE" ]; then rm -rf "$KEEP_ECACHE"; mv "$OUT/ecache" "$KEEP_ECACHE"; else rm -rf "$OUT/ecache"; fi ;;
  esac
  echo "done $1"
}
export -f job; export OUT MLB KEEP_ECACHE
printf '%s\n' bat ledger pitch s1 s2 s3 | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
node tools/driftcheck.js make --bat="$OUT/bat.json" --pitch="$OUT/pitch.json" --season="$OUT/seasons1.json,$OUT/seasons2.json,$OUT/seasons3.json" --ledger="$OUT/ledger.json" --out="$OUT/run.json"
