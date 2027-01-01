#!/bin/sh
# 4d1 (739): ours, joined and levers off, spent seasons 631 to 634, the repository's own code, pitch files only (audit.js engine-cache) into /root/w/us.   sh play.sh
cd "$(dirname "$0")/../../../.."; export J=tools/lib/audit/r24-07b2pt1/arms; mkdir -p /root/w/us
for a in joined off; do for s in 631 632 633 634; do [ -e /root/w/us/$a-$s.ok ] || echo $a-$s; done; done | xargs -r -P 4 -I{} sh -c 'd=/root/w/us/{}; n={}; B3_TWEAK=tools/lib/audit/r24arch/tweak.js LEVERS="$(cat $J/${n%-*}.json)" node tools/audit.js engine-cache --seasons=1 --seed=${n#*-} --out=$d > $d.log 2>&1 && touch $d.ok || { echo "FAILED {}"; tail -3 $d.log; }'
ls /root/w/us/*.ok | wc -l
