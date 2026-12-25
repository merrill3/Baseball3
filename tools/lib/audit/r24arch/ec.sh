#!/bin/sh
# One pitch-by-pitch season of a trial, for whole.py, bypitch.py and checkpoints.py.   sh ec.sh NAME COPY ARM.json SEED OUTDIR   (COPY: the engine copy with the arm's levers; absolute paths; the results land in OUTDIR/NAME-SEED)
D=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$5"; cd "$2" || exit 1; [ -d "$5/$1-$4" ] && exit 0
LEVERS="$(cat "$3")" B3_TWEAK=$D/r24arch/tweak.js node --max-old-space-size=3500 -r $D/r24-04b9/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js -r $D/r24-04b14/hook14.js tools/audit.js engine-cache --seasons=1 --seed=$4 --out="$5/$1-$4" > "$5/$1-$4.log" 2>&1 && echo "ok $1 $4" || { echo "FAIL $1 $4"; tail -4 "$5/$1-$4.log"; exit 1; }
