#!/bin/sh
# 7b2w: seasons on this repository's js/, four at once.  sh play638.sh DIR ARM LEVERS.json|none SEED ..
D=$1; A=$2; L=$3; shift 3; R=$(cd "$(dirname "$0")/../../../.." && pwd); [ $L = none ] || L=$(realpath $L); mkdir -p $D; cd $R
for s in "$@"; do echo $s; done | D=$D A=$A L=$L xargs -P 4 -I{} sh -c 'd=$D/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d; if [ $L = none ]; then V="{}"; else V=$(cat $L); fi
OUT=$d.f32 LEVERS="$V" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2w/rec638.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
