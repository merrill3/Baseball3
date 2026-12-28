#!/bin/sh
# 7b2h3 (563): seasons, four at once, in the scratch copy /root/w/copy63 (r24-07b2r2/copy50.sh, then hop.py), to /root/w/r8/ARM-SEED.   sh play.sh "SEEDS" ARM ..
H=$(cd "$(dirname "$0")" && pwd); export H; C=/root/w/copy63; S=$1; shift; cd $C
for a in "$@"; do for s in $S; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/r8/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d; OUT=$d.f32 LEVERS="$(cat $H/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2r2/rec50.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
