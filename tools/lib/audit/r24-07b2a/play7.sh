#!/bin/sh
# 7b2a: seasons, four at once, about 75 s for four; those already played are skipped.   play7.sh DIR ARM LEVERS.json|none SEED ..   (COPY=dir: in rec7.sh's copy, with a .f32 beside each)
D=$1; A=$2; L=$3; shift 3; R=$(cd "$(dirname "$0")/../../../.." && pwd); [ $L = none ] || L=$(realpath $L); cd ${COPY:-$R}
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d; if [ $L = none ]; then V="{}"; else V=$(cat $L); fi; T=r24arch/tweak.js; [ -z "$COPY" ] || T=r24-07b2a/rec7.js
OUT=$d.f32 LEVERS="$V" B3_TWEAK=$PWD/tools/lib/audit/$T node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
