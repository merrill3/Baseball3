#!/bin/sh
# 7b2y3c3 (741): the brief's checksums, from the repository itself.   sh sums.sh > out/sums.txt
cd "$(dirname "$0")/../../../.."; A=tools/lib/audit
one(){ L='{}'; [ -n "$3" ] && L="$(cat $3)"; echo "$1, seed $2: $(LEVERS="$L" B3_TWEAK=$A/r24arch/tweak.js node tools/gametest.js 1000 $2 2>&1 | grep -io 'checksum[: ]*[0-9a-f]*\|all checks passed\|Error:.*' | tr '\n' ' ')"; }
P=$A/r24-07b2pt1/arms; Y=$A/r24-07b2y3c2/arms
(one off 7 ""; one y5n 7 $Y/y5n.json) & (one joined2 7 $P/joined2.json; one y5 7 $Y/y5.json) & (one joined2 8 $P/joined2.json; one y5 8 $Y/y5.json) & (one joined2n 7 $P/joined2n.json) & wait
