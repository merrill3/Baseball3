#!/bin/sh
# One pitch-by-pitch season of an arm on the copy.   sh ec24.sh COPY OUTDIR ARMDIR  < lines of ARM SEED   (seeds 104-127 and 333-340 fit, 341-344 judge only)
D=$(cd "$(dirname "$0")/.." && pwd); mkdir -p $2; export D C=$1 O=$2 A=$3
xargs -P 4 -L1 sh -c 'n=$0; s=$1; [ -e $O/$n-$s.ok ] && exit 0; case $s in 10[4-9]|11[0-9]|12[0-7]|33[3-9]|340) ;; 34[1-4]) [ -n "$JUDGE" ] || exit 255;; *) echo no $s; exit 255;; esac
cd $C || exit 255; LEVERS="$(cat $A/$n.json)" B3_TWEAK=$D/r24arch/tweak.js node --max-old-space-size=3000 tools/audit.js engine-cache --seasons=1 --seed=$s --out=$O/$n-$s > $O/$n-$s.log 2>&1 && touch $O/$n-$s.ok && echo ok $n $s || { echo FAIL $n $s; tail -4 $O/$n-$s.log; }'
