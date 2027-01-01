#!/bin/sh
# 7b2pt1 (726): checksums of arms (arms/*.json) by gametest 1000 7, in the repository, or in COPY.   sh sum.sh ARM .. | COPY=/root/w/rpt sh sum.sh ARM ..
H=$(cd "$(dirname "$0")" && pwd); export H; cd "${COPY:-$H/../../../..}" && printf '%s\n' "$@" | xargs -P 4 -I{} sh -c 'echo "{}: $(LEVERS="$(cat $H/arms/{}.json)" B3_TWEAK=$H/../r24arch/tweak.js node tools/gametest.js 1000 7 2>&1 | grep -i "checksum\|passed\|fail\|Error" | head -4 | cut -c1-300 | tr "\n" " ")"'
