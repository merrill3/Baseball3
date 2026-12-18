#!/bin/sh
# R2.3s1 (c, d): a 3-season engine cache (seed 1) per tweak named, then the run ledger against cache v2.
#   sh tools/lib/audit/r23s1/ledger.sh CACHE2 NAME ...   (NAME base: no tweak; mlbwhiff-foul / -radius: tweaks/permiss.js with permiss.json; mlbwhiff-si: SI alone, radius mode)
cd "$(dirname "$0")/../../../.."
C=$1; shift
D=$HOME/b3-audit/ec; mkdir -p "$D"
for n in "$@"; do
  T=""; M=""; F=permiss
  case "$n" in base) ;; mlbwhiff-si) T=$PWD/tools/lib/audit/r23s1/tweaks/permiss.js; M=radius; F=permiss-si ;; mlbwhiff-*) T=$PWD/tools/lib/audit/r23s1/tweaks/permiss.js; M=${n#mlbwhiff-} ;; *) T=$PWD/tools/lib/audit/r23s1/tweaks/$n.js ;; esac
  if [ ! -f "$D/$n/manifest.json" ]; then
    R23S1_F=$(cat tools/lib/audit/r23s1/tweaks/$F.json) R23S1_MODE=$M B3_TWEAK=$T node tools/audit.js engine-cache --seasons=3 --seed=1 --out="$D/$n" > "$D/$n.log" 2>&1
  fi
  node tools/runledger.js --mlb="$C" --engine="$D/$n" --json=tools/lib/audit/r23s1/out/ledger-$n.json > tools/lib/audit/r23s1/out/ledger-$n.txt 2>&1
done
