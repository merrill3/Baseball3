#!/bin/sh
# 7b2q12: gametest 1000 on the two copies, recorder on.   sh proof756.sh ARM:SEED ..   (/root/w/c738 with rec756.js; RPT=1: /root/w/rpt)
export C=${RPT:+/root/w/rpt}; : ${C:=/root/w/c738}; T=$C/tools/lib/audit/r24-07b2q12/rec756.js; [ $C = /root/w/rpt ] && T=$C/tools/lib/audit/r24arch/tweak.js; export T; cd $C
printf '%s\n' "$@" | tr ':' ' ' | xargs -P 4 -L1 sh -c 'l="{}"; [ $0 = off ] || l="$(cat /root/w/arms/$0.json)"; echo "$C $0 seed $1: $(OUT=/root/w/chk-$0-$1-$$.f32 LEVERS="$l" B3_TWEAK=$T node tools/gametest.js 1000 $1 2>&1 | grep "^checksum\|all checks\|Error\|fail" | head -4 | cut -c1-200 | tr "\n" " ")"'; rm -f /root/w/chk-*
