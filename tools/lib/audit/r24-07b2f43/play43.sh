#!/bin/sh
# 7b2f43 (712): on c43, checksums with the recorder loaded and idle, or t14's 631 to 634 with it writing (/root/w/s43).   sh play43.sh check ARM .. | sh play43.sh ARM
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c43; mkdir -p /root/w/s43 $C/tools/lib/audit/r24-07b2f43; cp $H/rec43.js $C/tools/lib/audit/r24-07b2f43/; cd $C; export B3_TWEAK=$C/tools/lib/audit/r24-07b2f43/rec43.js
if [ "$1" = check ]; then shift; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c 'echo "c43 {}: $(LEVERS="$(cat /root/w/arms/{}.json)" node tools/gametest.js 1000 7 2>&1 | grep -io "checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*" | sort -u | tr "\n" " ")"'; exit; fi
for s in 631 632 633 634; do echo $1 $s; done | xargs -P 4 -L1 sh -c 'd=/root/w/s43/$0-$1; OUT=$d LEVERS="$(cat /root/w/arms/$0.json)" node --max-old-space-size=3500 tools/audit.js engine-cache --seasons=1 --seed=$1 --out=$d.d > $d.log 2>&1 && echo "$0 $1 $(cat $d.n)" || { echo "FAILED $0 $1"; tail -3 $d.log; }'
