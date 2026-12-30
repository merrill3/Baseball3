#!/bin/sh
# 7b2f18 (683): the checksums on /root/w/c18, four at once.   sh check18.sh [ARM ..]   (no arm: the four old ones)
cd /root/w/c18; [ $# = 0 ] && set -- none t1c t3e hbfw2; cp -n tools/lib/audit/r24-07b2w/arms/hbfw2.json /root/w/arms/; echo '{}' > /root/w/arms/none.json
for a in "$@"; do echo $a; done | xargs -P 4 -I{} sh -c 'LEVERS="$(cat /root/w/arms/{}.json)" B3_TWEAK=$PWD/tools/lib/audit/r24-07b2f18/rec18.js node tools/gametest.js 1000 7 > /root/w/check-{}.txt 2>&1; echo "c18 {}: $(grep -io "checksum[: ]*[0-9a-f]*" /root/w/check-{}.txt | tail -1) $(tail -1 /root/w/check-{}.txt)"'
