#!/bin/sh
# r24arch/ec.sh with every swing recorded as well (r24-04b10h/pair.js).   sh ec.sh NAME ARM.json SEED OUTDIR RECDIR   (absolute paths; today's game: an arm of {})
D=$(cd "$(dirname "$0")/.." && pwd); mkdir -p "$4" "$5"; cd "$D/../../.." || exit 1; [ -d "$4/$1-$3" ] && exit 0
OTHER=/root/w/arms/s2.json PAIR="$5/pair-$1-$3.bin" LEVERS="$(cat "$2")" B3_TWEAK=$D/r24-04b10h/pair.js node --max-old-space-size=3500 -r $D/r24-04b9/hook9.js -r $D/r24-04b9b/ext.js -r $D/r24-04b12/ext12.js -r $D/r24-04b14/hook14.js tools/audit.js engine-cache --seasons=1 --seed=$3 --out="$4/$1-$3" > "$4/$1-$3.log" 2>&1 && echo "ok $1 $3" || { echo "FAIL $1 $3"; tail -4 "$4/$1-$3.log"; exit 1; }
