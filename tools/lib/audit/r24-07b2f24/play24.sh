#!/bin/sh
# 7b2f24 (693): t5 on c24 with rec24.js: the checksum, then 631 to 634.   sh play24.sh
H=$(cd "$(dirname "$0")" && pwd); C=/root/w/c24; A=$C/tools/lib/audit/r24-07b2f24; mkdir -p $A /root/w/s24; cp $H/rec24.js $A/; cd $C; export B3_TWEAK=$A/rec24.js LEVERS="$(cat /root/w/arms/t5.json)"
echo "t5: $(node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed' | sort -u | tr '\n' ' ')"
for s in 631 632 633 634; do echo $s; done | xargs -P 4 -I{} sh -c 'd=/root/w/s24/t5-{}; mkdir -p $d; OUT=$d.f32 node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && echo "{} done" || tail -3 $d.log'
