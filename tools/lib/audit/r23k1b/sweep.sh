#!/bin/bash
# R2.3k1b item (c): one sweep point a job. Usage: tools/lib/audit/r23k1b/sweep.sh MLB_CACHE OUT_DIR POINT [POINT ...]
# POINT = a B3_K1B spec (tweak.js) or 'base'. Each job: the matched shares on seed 1's season (engine.js) and the run ledger of
# seasons on seeds 1-3 pooled (engine-cache, runledger.js, as R2.3i's gate). Four jobs at a time.
set -e
MLB=$1; OUT=$2; shift 2
mkdir -p "$OUT"
one() {
  local p=$1 tag=${1//:/_}
  local eng="$OUT/ecache-$tag"
  local tw=""; [ "$p" != "base" ] && tw="tools/lib/audit/r23k1b/tweak.js"
  rm -rf "$eng"
  B3_TWEAK=$tw B3_K1B=$([ "$p" = base ] || echo "$p") node tools/lib/audit/r23k1b/engine.js --seed=1 --json="$OUT/pairs-$tag.json" > "$OUT/pairs-$tag.txt"
  B3_TWEAK=$tw B3_K1B=$([ "$p" = base ] || echo "$p") node tools/audit.js engine-cache --seasons=3 --seed=1 --out="$eng" > "$OUT/ecache-$tag.log"
  node tools/runledger.js --mlb="$MLB" --engine="$eng" --json="$OUT/ledger-$tag.json" > "$OUT/ledger-$tag.txt"
  rm -rf "$eng"
  echo "done $p"
}
export -f one; export MLB OUT
printf '%s\n' "$@" | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'one {}'
