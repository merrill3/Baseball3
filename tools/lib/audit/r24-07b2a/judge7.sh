#!/bin/sh
# Every reader on played seasons, today's game first.   sh judge7.sh TAG "SEEDS" ARM ..   (seasons in /root/w/rec/ARM-SEED)
G=$(cd "$(dirname "$0")" && pwd); A=$G/..; t=$1; S=$2; shift 2; L=""; for a in "$@"; do d=""; for s in $S; do d="$d${d:+,}/root/w/rec/$a-$s"; done; L="$L $a=$d"; done; [ -e /root/w/HE.pkl ] || python3 $A/r24-04b10g/he.py /root/w/HE.pkl
cd $G; python3 -W ignore judge7.py $L > out/judge-$t.txt 2>&1 & python3 -W ignore sum7.py $L MLB=/root/b3-audit/ruled > out/sum-$t.txt 2>&1 & wait
python3 -W ignore -I $A/r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > $G/out/whole-$t.txt 2>&1 & python3 -W ignore -I $A/r24arch/hitspread.py /root/w/HE.pkl $L > $G/out/hitspread-$t.txt 2>&1 & wait
