#!/bin/sh
# 4d2 (743): plays arms on 631 to 634 (the repository's own code), pitch files into /root/w/us2, then reads each season.   sh play.sh ARM..
H=$(cd "$(dirname "$0")"; pwd); cd "$H/../../../.."; export H; mkdir -p /root/w/us2
for a in "$@"; do for s in 631 632 633 634; do [ -s $H/out/$a-$s.json ] || echo $a-$s; done; done | xargs -r -P 4 -I{} sh -c 'n={}; d=/root/w/us2/$n
[ -e $d.ok ] || { B3_TWEAK=tools/lib/audit/r24arch/tweak.js LEVERS="$(cat $H/arms/${n%-*}.json)" node tools/audit.js engine-cache --seasons=1 --seed=${n#*-} --out=$d > $d.log 2>&1 && touch $d.ok || { echo "FAILED $n"; tail -3 $d.log; exit 0; }; }
python3 -I -B -W ignore $H/read.py $n || echo "READ FAILED $n"'
ls $H/out/*.json | wc -l
