#!/bin/sh
# 7b2u4: gametest 1000 7 in the plain copy: levers off (three hashes), then each arm given.   sh prove662.sh PLAIN [ARM.json ..]
H=$(cd "$(dirname "$0")" && pwd); P=$1; shift; A=$(for a in "$@"; do realpath $a; done); cd $P
g() { printf '%s: ' "$1"; LEVERS="$2" B3_TWEAK=$P/tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7 | grep -i 'hash\|checksum\|passed\|fail' | tr '\n' ' '; echo; }
g "no levers" '{}' & g hbfw2 "$(cat $H/../r24-07b2w/arms/hbfw2.json)" & g when "$(cat $H/../r24-07b2u2/arms/when.json)" & wait
for a in $A; do g $(basename $a) "$(cat $a)"; done
