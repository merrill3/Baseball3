#!/bin/sh
# 7b2f27 (696): on c27, t6's checksum, or its 631 to 634 by rec27.js (s26) and rec666.js (s651).   sh play27.sh check | sh play27.sh
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c27; export A=$C/tools/lib/audit; mkdir -p /root/w/s26 /root/w/s651
for k in 18 19 20 21 26 27; do mkdir -p $A/r24-07b2f$k; cp $H/../r24-07b2f$k/rec$k.js $A/r24-07b2f$k/; done; cd $C
[ "$1" = check ] && { echo "c27 t6: $(LEVERS="$(cat /root/w/arms/t6.json)" B3_TWEAK=$A/r24-07b2f27/rec27.js node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"; exit; }
for k in s26:27/rec27 s651:12/rec666; do for s in 631 632 633 634; do echo t6 $s $k; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/${2%%:*}/$0-$1; mkdir -p $d; B3_TWEAK=$A/r24-07b2f${2#*:}.js OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok || { echo "FAILED $0 $1 $2"; tail -3 $d.log; }'
ls /root/w/s26/*.s /root/w/s26/*.m /root/w/s651/*.f32.kind | wc -l
