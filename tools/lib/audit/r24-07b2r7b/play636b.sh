#!/bin/sh
# 7b2r7b: play623.sh with rec636b.js (file.tag beside the rest).   COPY=dir play636.sh DIR ARM LEVERS.json SEED ..
export COPY=${COPY-/root/w/copy50}; D=$1; A=$2; L=$3; shift 3; R=$(cd "$(dirname "$0")/../../../.." && pwd); [ $L = none ] || L=$(realpath $L); cd ${COPY:-$R}
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d; if [ $L = none ]; then V="{}"; else V=$(cat $L); fi; T=r24arch/tweak.js; [ -z "$COPY" ] || T=r24-07b2r7b/rec636b.js
OUT=$d.f32 LEVERS="$V" B3_TWEAK=$PWD/tools/lib/audit/$T node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
