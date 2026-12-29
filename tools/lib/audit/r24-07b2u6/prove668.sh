#!/bin/sh
# 7b2u6: gametest 1000 7 for one arm in the plain copy; stops when there is no such arm.   sh prove668.sh PLAIN ARM.json
[ -s "$2" ] || { echo "no arm $2"; exit 1; }; A=$(realpath $2); cd $1; LEVERS="$(cat $A)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7 | grep 'checksum\|passed\|ail' | tr '\n' ' '; echo "$(basename $A)"
