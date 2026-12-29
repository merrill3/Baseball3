#!/bin/sh
# 7b2f9 (651): seasons on a clean copy of the repository's engine, four at once.   sh play651.sh ARM LEVERS.json SEED ..      (copy: git archive HEAD js tools index.html | tar -x -C /root/w/c651)
A=$1; L=$(realpath $2); shift 2; mkdir -p /root/w/s651; cd /root/w/c651
for s in "$@"; do echo $s; done | A=$A L=$L xargs -P 4 -I{} sh -c 'd=/root/w/s651/$A-{}; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat $L)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f9b/rec651.js node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "$A {} done" || { echo "FAILED $A {}"; tail -3 $d.log; }'
