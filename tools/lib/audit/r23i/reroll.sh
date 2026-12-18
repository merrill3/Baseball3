#!/bin/bash
# R2.3i: run ledgers of the gate seeds' leagues with the games' dice re-rolled (tools/lib/audit/r23i/reroll.js), for the
# reshuffle test of the 0.05-run cap (state.md 243).
# Usage: tools/lib/audit/r23i/reroll.sh MLB_CACHE OUT_DIR SEED SEASONS TAG [TAG ...]   (e.g. ... 1 3 r1 r2 r3)
# Writes OUT_DIR/ledger-sSEED-nSEASONS-TAG.json for each tag, four at a time (B3_JOBS to change it).
set -e
MLB=$1; OUT=$2; SEED=$3; N=$4; shift 4
mkdir -p "$OUT"
one() {
  local tag=$1
  local eng="$OUT/ecache-s$SEED-n$N-$tag"
  rm -rf "$eng"
  B3_TWEAK=tools/lib/audit/r23i/reroll.js B3_REROLL=$tag node tools/audit.js engine-cache --seasons=$N --seed=$SEED --out="$eng" > "$eng.log"
  node tools/runledger.js --mlb="$MLB" --engine="$eng" --json="$OUT/ledger-s$SEED-n$N-$tag.json" > "$OUT/ledger-s$SEED-n$N-$tag.txt"
  rm -rf "$eng"
  echo "done $tag"
}
export -f one; export MLB OUT SEED N
printf '%s\n' "$@" | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'one {}'
