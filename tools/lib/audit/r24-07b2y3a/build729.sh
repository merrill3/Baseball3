#!/bin/sh
# 7b2y3a (729): the scratch copy with 645's notes (build645.py: no draw, no lever) and its checksums, both arms with the recorder writing.   sh build729.sh
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=/root/w/c729; rm -rf $C; python3 $H/../r24-07b2y/build645.py $R $C || exit 1
mkdir -p $C/tools/lib/audit/r24-07b2y3a; cp $H/rec729.js $C/tools/lib/audit/r24-07b2y3a/; echo '{}' > /root/w/arms/off.json; cp $H/../r24-07b2pt1/arms/joined.json /root/w/arms/joined.json; cd $C
for a in off joined; do (echo "c729 with the recorder, $a: $(OUT=/root/w/chk-$a.f32 LEVERS="$(cat /root/w/arms/$a.json)" B3_TWEAK=$C/tools/lib/audit/r24-07b2y3a/rec729.js node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | tr '\n' ' ')") & done; wait; rm -f /root/w/chk-*
