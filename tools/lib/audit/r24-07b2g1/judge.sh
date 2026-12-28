#!/bin/sh
# 7b2a2 (7b2e's): every reader of Part 3 on played seasons, today's game first.   sh judge.sh TAG "SEEDS" ARM ..   (seasons in /root/w/r2/ARM-SEED, with .f32 and .fly; readings in $O/*-TAG.txt)
O=/home/user/Baseball3/tools/lib/audit/r24-07b2g1/out; cd /home/user/Baseball3/tools/lib/audit/r24-07b2g1/../r24-07b2d; A=..; t=$1; S=$2; shift 2; L=""; F=""; for a in "$@"; do d=""; f=""; for s in $S; do d="$d${d:+,}/root/w/r2/$a-$s"; f="$f${f:+,}/root/w/r2/$a-$s.f32"; done; L="$L $a=$d"; F="$F $a=$f"; done; [ -e /root/w/HE.pkl ] || python3 $A/r24-04b10g/he.py /root/w/HE.pkl
W="python3 -W ignore"; $W hr.py $F > $O/hr-$t.txt 2>&1 & $W joint.py $L > $O/joint-$t.txt 2>&1 & $W $A/r24-07b2a/sum7.py $L MLB=/root/b3-audit/ruled > $O/sum-$t.txt 2>&1 & wait
$W -I $A/r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > $O/whole-$t.txt 2>&1 & $W -I $A/r24arch/hitspread.py /root/w/HE.pkl $L > $O/hitspread-$t.txt 2>&1 & wait
