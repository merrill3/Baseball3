#!/bin/bash
# R2.3x2: the head's run on the old base's seeds (ladders seed 1, seasons 1-3, ledger pooled 1:3), for the drift check
# against base-r23.json and the cool-seed question (state.md 323). Usage: head13.sh MLB_CACHE_V2 OUT_DIR
set -e
MLB=$1; OUT=$2; mkdir -p "$OUT"
job() {
  case $1 in
    season*) s=${1#season:}; node tools/seasontest.js --seed=$s --json="$OUT/season-s$s.json" > "$OUT/season-s$s.txt" ;;
    bat) node tools/batladder.js --links=both --seed=1 --json="$OUT/bat-s1.json" > "$OUT/bat-s1.txt" ;;
    pitch) node tools/pitchladder.js --seed=1 --json="$OUT/pitch-s1.json" > "$OUT/pitch-s1.txt" ;;
    ledger) tools/lib/audit/r23i/ledgers.sh "$MLB" "$OUT" 1:3 ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
printf '%s\n' ledger bat pitch season:1 season:2 season:3 | xargs -P "${B3_JOBS:-3}" -I{} bash -c 'job {}'
