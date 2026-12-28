#!/bin/sh
# 547d: seasons on t1 plus levers.   play.sh ARM LEVERS.json SEED ..   (writes /root/w/v/ARM-SEED)
R=$(cd "$(dirname "$0")/../../../.." && pwd); A=$1; L=$(realpath $2); shift 2; cd $R; export A L
for s in "$@"; do echo $s; done | xargs -P ${P:-2} -I{} sh -c 'o=/root/w/v/$A-{}; [ -e $o.ok ] && exit 0; LEVERS="$(cat $L)" B3_TWEAK=${T:-$PWD/tools/lib/audit/r24arch/tweak.js} node tools/audit.js engine-cache --seasons=1 --seed={} --out=$o > $o.log 2>&1 && touch $o.ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $o.log; }'
