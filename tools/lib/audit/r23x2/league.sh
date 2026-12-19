#!/bin/bash
# R2.3x2: the per-seed league measures the seasontest line lacks (GIDP, the earned share, errors, doubles, triples, K %), by seed,
# and MLB's on cache v2 by year. Usage: league.sh MLB_CACHE_V2 OUT_DIR SEED [SEED ...]
# Per seed: r23r6/measure.js (earned share, errors, SB, CS) -> mSEED.json, and a one-season engine cache + r23j3b2/measure.js
# (GIDP, doubles, triples, K %, mean LA) -> bSEED.json. MLB: r23j3b2/measure.js on the cache -> mlb.json.
set -e
MLB=$1; OUT=$2; shift 2; mkdir -p "$OUT"
job() {
  case $1 in
    mlb) node tools/lib/audit/r23j3b2/measure.js "$MLB" --json="$OUT/mlb.json" > "$OUT/mlb.txt" ;;
    m*) node tools/lib/audit/r23r6/measure.js --seeds=${1#m} --out="$OUT/$1.json" > "$OUT/$1.txt" ;;
    b*) s=${1#b}; e="$OUT/ec$s"; rm -rf "$e"
        node tools/audit.js engine-cache --seasons=1 --seed=$s --out="$e" > "$OUT/ec$s.log"
        node tools/lib/audit/r23j3b2/measure.js "$e" --json="$OUT/$1.json" > "$OUT/$1.txt"; rm -rf "$e" ;;
  esac
  echo "done $1"
}
export -f job; export MLB OUT
J="mlb"; for s in "$@"; do J="$J m$s b$s"; done
printf '%s\n' $J | xargs -P "${B3_JOBS:-2}" -I{} bash -c 'job {}'
