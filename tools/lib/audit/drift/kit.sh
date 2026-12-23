#!/bin/bash
# Every run of a base kit, in one go (R2.4 step 1b; the runs R2.3x2's make.sh and league.sh and R2.4t made): the head on seeds 58-63,
# and the reshuffle's on 64-69. About 35 minutes at 4 jobs. Then pin.sh writes the base from them.
# Usage: tools/lib/audit/drift/kit.sh MLB_CACHE_V2 OUT_DIR     (OUT_DIR: a new kit folder, kit-CHECKSUM; B3_JOBS: jobs at once, 4)
# A file already there is kept, so a stopped run goes on where it was.
set -e
MLB=$(realpath "$1"); mkdir -p "$2/league" "$2/reshuffle"; OUT=$(realpath "$2"); cd "$(dirname "$0")/../../../.."
job() {
  local k=${1%%:*} s=${1#*:} d="$OUT"; [ "${s%%:*}" -ge 64 ] && d="$OUT/reshuffle"
  case $k in
    season) f=$d/season-s$s; [ -s "$f.json" ] || node tools/seasontest.js --seed=$s --json="$f.json" > "$f.txt" ;;
    bat)    f=$d/bat-s$s;    [ -s "$f.json" ] || node tools/batladder.js --links=both --seed=$s --json="$f.json" > "$f.txt" ;;
    pitch)  f=$d/pitch-s$s;  [ -s "$f.json" ] || node tools/pitchladder.js --seed=$s --json="$f.json" > "$f.txt" ;;
    ledger) f=$d/ledger-s${s%%:*}-n${s##*:}; [ -s "$f.json" ] || B3_JOBS=1 tools/lib/audit/r23i/ledgers.sh "$MLB" "$d" $s ;;
    m)      f=$OUT/league/m$s; [ -s "$f.json" ] || node tools/lib/audit/r23r6/measure.js --seeds=$s --out="$f.json" > "$f.txt" ;;
    b)      f=$OUT/league/b$s; e=$OUT/league/ec$s; [ -s "$f.json" ] || { rm -rf "$e"; node tools/audit.js engine-cache --seasons=1 --seed=$s --out="$e" > /dev/null; node tools/lib/audit/r23j3b2/measure.js "$e" --json="$f.json" > "$f.txt"; rm -rf "$e"; } ;;
  esac && echo "done $1" || echo "FAILED $1"
}
export -f job; export MLB OUT
J="ledger:58:3 ledger:64:3 ledger:67:3"
for s in 58 59 60 61 62 63 64 67; do J="$J bat:$s"; done
for s in 58 59 60 61 62 63 64 67; do J="$J pitch:$s"; done
for s in 58 59 60 61 62 63; do J="$J ledger:$s:1 b:$s m:$s"; done
for s in 58 59 60 61 62 63 64 65 66 67 68 69; do J="$J season:$s"; done
printf '%s\n' $J | xargs -P "${B3_JOBS:-4}" -I{} bash -c 'job {}'
