#!/bin/sh
# 7b2b: 7b2a's readers and read7b.py on played seasons, today's game first.   sh judge.sh TAG "SEEDS" ARM ..   (seasons in /root/w/rec/ARM-SEED)
cd "$(dirname "$0")"; A=..; t=$1; S=$2; shift 2; L=""; for a in "$@"; do d=""; for s in $S; do d="$d${d:+,}/root/w/rec/$a-$s"; done; L="$L $a=$d"; done; [ -e /root/w/HE.pkl ] || python3 $A/r24-04b10g/he.py /root/w/HE.pkl
W="python3 -W ignore"; $W $A/r24-07b2a/judge7.py $L > out/judge-$t.txt 2>&1 & $W $A/r24-07b2a/sum7.py $L MLB=/root/b3-audit/ruled > out/sum-$t.txt 2>&1 & wait
$W -I $A/r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > out/whole-$t.txt 2>&1 & $W -I $A/r24arch/hitspread.py /root/w/HE.pkl $L > out/hitspread-$t.txt 2>&1 & wait; $W read7b.py $L > out/read-$t.txt 2>&1
