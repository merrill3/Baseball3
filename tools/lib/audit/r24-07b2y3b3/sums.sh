#!/bin/sh
# 7b2y3b3 (735): the brief's checksums, from the repository itself.   sh sums.sh > out/sums.txt
cd "$(dirname "$0")/../../../.."; A=tools/lib/audit
one(){ n=$1; s=$2; f=$3; L='{}'; [ -n "$f" ] && L="$(cat $f)"; echo "$n, seed $s: $(LEVERS="$L" B3_TWEAK=tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 $s 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | tr '\n' ' ')"; }
(one off 7 ""; one joined 7 $A/r24-07b2pt1/arms/joined.json) & (one joinedn 7 $A/r24-07b2pt1/arms/joinedn.json; one y3 7 $A/r24-07b2y3b2/arms/y3.json) & (one y3 8 $A/r24-07b2y3b2/arms/y3.json; one y3n 7 $A/r24-07b2y3b2/arms/y3n.json) & wait
