#!/bin/sh
# 7b2c: 7b2a's and 7b2b's readers and gate7c.py on played seasons, today's game first.   sh judge.sh TAG "SEEDS" ARM ..   (seasons and .f32 in /root/w/rec/ARM-SEED)
cd "$(dirname "$0")"; A=..; t=$1; S=$2; shift 2; L=""; F=""; for a in "$@"; do d=""; f=""; for s in $S; do d="$d${d:+,}/root/w/rec/$a-$s"; f="$f${f:+,}/root/w/rec/$a-$s.f32"; done; L="$L $a=$d"; F="$F $a=$f"; done; [ -e /root/w/HE.pkl ] || python3 $A/r24-04b10g/he.py /root/w/HE.pkl
W="python3 -W ignore"; $W gate7c.py $F > out/gate-$t.txt 2>&1 & $W $A/r24-07b2a/judge7.py $L > out/judge-$t.txt 2>&1 & wait; $W $A/r24-07b2a/sum7.py $L MLB=/root/b3-audit/ruled > out/sum-$t.txt 2>&1 & $W read7b.py $L > out/read-$t.txt 2>&1 & wait
$W -I $A/r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > out/whole-$t.txt 2>&1 & $W -I $A/r24arch/hitspread.py /root/w/HE.pkl $L > out/hitspread-$t.txt 2>&1 & wait; $W value.py $L > out/value-$t.txt 2>&1; $W evwhy.py $L > out/evwhy-$t.txt 2>&1
