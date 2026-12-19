#!/bin/bash
# R2.3x2: the base kit's runs on the head (709832db), seeds 58-63 (fresh: charter 5.13).
# Usage: tools/lib/audit/r23x2/make.sh MLB_CACHE_V2 OUT_DIR
#   OUT_DIR gets: season-s58..s63.json (+ .txt), bat-s58..s63.json, pitch-s58..s63.json, ledger-s58-n3.json.
# Jobs run 3 at a time (B3_JOBS to change). Each job is one seed's tool; nothing is shared between them.
set -e
MLB=$1; OUT=$2; mkdir -p "$OUT"
job() {
  local kind=${1%%:*} s=${1##*:}
  case $kind in
    season) node tools/seasontest.js --seed=$s --json="$OUT/season-s$s.json" > "$OUT/season-s$s.txt" ;;
    bat)    node tools/batladder.js --links=both --seed=$s --json="$OUT/bat-s$s.json" > "$OUT/bat-s$s.txt" ;;
    pitch)  node tools/pitchladder.js --seed=$s --json="$OUT/pitch-s$s.json" > "$OUT/pitch-s$s.txt" ;;
    ledger) tools/lib/audit/r23i/ledgers.sh "$MLB" "$OUT" $s:3 ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
JOBS="ledger:58"
for s in 58 59 60 61 62 63; do JOBS="$JOBS season:$s"; done
for s in 58 59 60 61 62 63; do JOBS="$JOBS bat:$s pitch:$s"; done
printf '%s\n' $JOBS | xargs -P "${B3_JOBS:-3}" -I{} bash -c 'job {}'
