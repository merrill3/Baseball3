#!/bin/bash
# The ladder guard: ladders.sh COPY OUTDIR   both ladders of an UNSALTED copy on seed 58, against r24-04/base-r24c.json (ladder values only)
C=$(realpath "$1"); mkdir -p "$2"; O=$(realpath "$2"); H=$(dirname "$(realpath "$0")")/..
(cd "$C" && node tools/batladder.js --links=both --seed=58 --json="$O/bat.json" > "$O/bat.txt") & (cd "$C" && node tools/pitchladder.js --seed=58 --json="$O/pitch.json" > "$O/pitch.txt") & wait
node "$H/../../driftcheck.js" "$H/r24-04/base-r24c.json" --bat="$O/bat.json" --pitch="$O/pitch.json" --skip-time --partial > "$O/drift.txt"; head -4 "$O/drift.txt"; tail -3 "$O/drift.txt"
