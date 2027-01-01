#!/bin/sh
# 7b2y3b (730): the scratch copy with 645's notes (build645.py: no draw, no lever) and its checksums, both arms with the recorder writing.   sh build730.sh
H=$(cd "$(dirname "$0")" && pwd); R=$(cd "$H/../../../.." && pwd); C=/root/w/c730; rm -rf $C; python3 $H/../r24-07b2y/build645.py $R $C || exit 1
mkdir -p $C/tools/lib/audit/r24-07b2y3b; cp $H/rec730.js $C/tools/lib/audit/r24-07b2y3b/; echo '{}' > /root/w/arms/off.json; cp $H/../r24-07b2y3b/arms/y1.json /root/w/arms/y1.json; cp $H/../r24-07b2pt1/arms/joined.json /root/w/arms/joined.json; cd $C
for a in y1 joined; do (echo "c730 with the recorder, $a: $(OUT=/root/w/chk-$a.f32 LEVERS="$(cat /root/w/arms/$a.json)" B3_TWEAK=$C/tools/lib/audit/r24-07b2y3b/rec730.js node tools/gametest.js 1000 7 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | tr '\n' ' ')") & done; wait; rm -f /root/w/chk-*
