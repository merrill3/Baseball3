#!/bin/sh
# 7b2q12: seasons on the scratch copy /root/w/c738 with rec756.js, four at once; a season begun is never begun again.   sh play756.sh ARM ..   (631 to 634, into /root/w/n738)
D=/root/w/n738; mkdir -p $D; cd /root/w/c738; for s in ${SEEDS:-631 632 633 634}; do for a in "$@"; do echo $a $s; done; done | D=$D xargs -P 4 -L1 sh -c 'd=$D/$0-$1; mkdir $d 2>/dev/null || exit 0
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2q12/rec756.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done $(cat $d.bip)" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
