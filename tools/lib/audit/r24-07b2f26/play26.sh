#!/bin/sh
# 7b2f26 (695): on c26, checksums, or an arm's 631 to 634 by rec26.js (s26), rec666.js (s651) and rec21.js (s21, linked in s15).   sh play26.sh check ARM .. | sh play26.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c26; export A=$C/tools/lib/audit; mkdir -p /root/w/s26 /root/w/s651 /root/w/s21 /root/w/s15; ln -sfn /root/w/s651 /root/w/s651p
for k in 18 19 20 21 26; do mkdir -p $A/r24-07b2f$k; cp $H/../r24-07b2f$k/rec$k.js $A/r24-07b2f$k/; done; cd $C
if [ "$1" = check ]; then shift; printf '%s\n' "$@" | B3_TWEAK=$A/r24-07b2f26/rec26.js xargs -P 4 -I{} sh -c 'echo "c26 {}: $(LEVERS="$(cat /root/w/arms/{}.json)" node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; exit; fi
for a in "$@"; do for k in s26:26/rec26 s651:12/rec666 s21:21/rec21; do for s in 631 632 633 634; do echo $a $s $k; done; done; done | xargs -P 4 -L1 sh -c 'd=/root/w/${2%%:*}/$0-$1; mkdir -p $d; B3_TWEAK=$A/r24-07b2f${2#*:}.js OUT=$d.f32 LEVERS="$(cat /root/w/arms/$0.json)" node tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d > $d.log 2>&1 && touch $d/ok || { echo "FAILED $0 $1 $2"; tail -3 $d.log; }'
ln -sf /root/w/s21/* /root/w/s15/; ls /root/w/s26/*.m /root/w/s651/*.f32.kind /root/w/s21/*.q | wc -l
