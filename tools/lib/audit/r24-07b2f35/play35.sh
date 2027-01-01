#!/bin/sh
# 7b2f35 (704): play33.sh with rec35.js. (702): on c33, checksums, or an arm's 631 to 634 with every recorder at once (rec33.js), its files linked where the older readers look (s26, s651, s28, s15).   sh play33.sh check ARM .. | sh play33.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c33; export A=$C/tools/lib/audit; mkdir -p /root/w/s31 /root/w/s30 /root/w/s26 /root/w/s651 /root/w/s28 /root/w/s15
for k in 18 19 20 21 26 28 29 30 31 33 35; do mkdir -p $A/r24-07b2f$k; cp $H/../r24-07b2f$k/rec*.js $A/r24-07b2f$k/ 2>/dev/null; done; cd $C
if [ "$1" = check ]; then shift; printf '%s\n' "$@" | B3_TWEAK=$A/r24-07b2f35/rec35.js xargs -P 4 -I{} sh -c 'echo "c33 {}: $(LEVERS="$(cat /root/w/arms/{}.json)" OUT=/root/w/s31/check-{} node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; rm -f /root/w/s31/check-*; exit; fi
for a in "$@"; do for s in 631 632 633 634; do echo $a $s; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/s31/$0-$1; mkdir -p $d; B3_TWEAK=$A/r24-07b2f35/rec35.js OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok || { echo "FAILED $0 $1"; tail -3 $d.log; }'
for d in s26 s651 s28 s15 s30; do ln -sfn /root/w/s31/* /root/w/$d/ 2>/dev/null; done; ls /root/w/s31/*/ok
