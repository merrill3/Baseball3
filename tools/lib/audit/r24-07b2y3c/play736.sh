#!/bin/sh
# 7b2y3c (736): seasons 631 to 634 of the arms named, with 730's recorder, into /root/w/r736 (or $D), on the copy $C (/root/w/c736); four at once.   sh play736.sh ARM ..
C=${C:-/root/w/c736}; D=${D:-/root/w/r736}; export D; mkdir -p $D; cd $C
for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P ${P:-4} -L1 sh -c 'd=$D/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y3b/rec730.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
