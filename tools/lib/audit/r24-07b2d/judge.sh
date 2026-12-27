#!/bin/sh
# 7b2d: every reader of Part 3 on played seasons, today's game first.   sh judge.sh TAG "SEEDS" ARM ..   (seasons in /root/w/rec/ARM-SEED, with .f32 and .fly; readings in out/*-TAG.txt)
cd "$(dirname "$0")"; A=..; t=$1; S=$2; shift 2; L=""; F=""; for a in "$@"; do d=""; f=""; for s in $S; do d="$d${d:+,}/root/w/rec/$a-$s"; f="$f${f:+,}/root/w/rec/$a-$s.f32"; done; L="$L $a=$d"; F="$F $a=$f"; done; [ -e /root/w/HE.pkl ] || python3 $A/r24-04b10g/he.py /root/w/HE.pkl
W="python3 -W ignore"; $W hr.py $F > out/hr-$t.txt 2>&1 & $W joint.py $L > out/joint-$t.txt 2>&1 & $W $A/r24-07b2a/sum7.py $L MLB=/root/b3-audit/ruled > out/sum-$t.txt 2>&1 & wait
$W -I $A/r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > out/whole-$t.txt 2>&1 & $W -I $A/r24arch/hitspread.py /root/w/HE.pkl $L > out/hitspread-$t.txt 2>&1 & wait
