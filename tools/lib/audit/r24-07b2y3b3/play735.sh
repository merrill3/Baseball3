#!/bin/sh
# 7b2y3b3 (735): plays arms on seasons, 4 at once. The same play with each of three recorders, for none writes what the three readers need: same arm and seed, no draw added, so the same games (same735.py checks it).
#   SEEDS="691 692 693 694" sh play735.sh hit|gb|st ARM ..      hit: 733's (rec730.js, copy c733) into /root/w/r733; gb: rec48.js, copy rpt, into /root/w/s31; st: rec670.js, copy rpt, into /root/w/r727. A season begun is never begun again.
K=$1; shift; : ${SEEDS:?}; export A=/root/w/rpt/tools/lib/audit
case $K in hit) C=/root/w/c733; O=/root/w/r733; T=$C/tools/lib/audit/r24-07b2y3b/rec730.js;; gb) C=/root/w/rpt; O=/root/w/s31; T=$A/r24-07b2f48/rec48.js;; st) C=/root/w/rpt; O=/root/w/r727; T=$A/r24-07b2u8/rec670.js;; *) exit 1;; esac
if [ $K != hit ]; then for d in $(dirname $(realpath $0))/../r24-07b2[a-z]*; do n=$(basename $d); ls $d/*.js > /dev/null 2>&1 && mkdir -p $A/$n && cp $d/*.js $A/$n/; done; fi
mkdir -p $O /root/w/s30 /root/w/s26 /root/w/s651 /root/w/s28 /root/w/s15; cd $C || exit 1; export O T
for s in $SEEDS; do for a in "$@"; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=$O/$0-$1; mkdir $d 2>/dev/null || { echo "begun before: $0 $1"; exit 0; }
OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" B3_TWEAK=$T node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok && echo "$0 $1 done" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
[ $K = gb ] && for d in s26 s651 s28 s15 s30; do ln -sfn /root/w/s31/* /root/w/$d/ 2>/dev/null; done; echo "$K: $(ls $O/*/ok | wc -l) seasons whole in all"
