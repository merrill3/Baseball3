#!/bin/sh
# 7b2y3b2 (733): seasons 631 to 634 of the arms named, with 730's recorder, into /root/w/r733; P at once (3); a season played is kept. First a copy, as build730.sh makes it:
#   python3 ../r24-07b2y/build645.py REPO /root/w/c733; rec730.js into its tools/lib/audit/r24-07b2y3b/; the arms into /root/w/arms.       sh play733.sh ARM ..
C=/root/w/c733; mkdir -p /root/w/r733; cd $C
for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P ${P:-3} -L1 sh -c 'd=/root/w/r733/$0-$1; [ -e $d/ok ] && exit 0; mkdir -p $d
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2y3b/rec730.js node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
