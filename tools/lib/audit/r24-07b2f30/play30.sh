#!/bin/sh
# 7b2f30 (699): on c30, checksums, or an arm's 631 to 634 by rec26 (s26), rec666 (s651) and rec30 (s28).   sh play30.sh check ARM .. | sh play30.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c30; export A=$C/tools/lib/audit; mkdir -p /root/w/s26 /root/w/s651 /root/w/s28; ln -sfn /root/w/s651 /root/w/s651p
for k in 18 19 20 21 26 28 29 30; do mkdir -p $A/r24-07b2f$k; cp $H/../r24-07b2f$k/rec$k.js $A/r24-07b2f$k/; done; cd $C
if [ "$1" = check ]; then shift; printf '%s\n' "$@" | B3_TWEAK=$A/r24-07b2f30/rec30.js xargs -P 4 -I{} sh -c 'echo "c30 {}: $(LEVERS="$(cat /root/w/arms/{}.json)" node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; exit; fi
for a in "$@"; do for k in s26:26/rec26 s651:12/rec666 s28:30/rec30; do for s in 631 632 633 634; do echo $a $s $k; done; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/${2%%:*}/$0-$1; mkdir -p $d; B3_TWEAK=$A/r24-07b2f${2#*:}.js OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok || { echo "FAILED $0 $1 $2"; tail -3 $d.log; }'
ls /root/w/s28/*.h | wc -l
