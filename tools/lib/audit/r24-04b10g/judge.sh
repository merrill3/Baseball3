#!/bin/sh
# Every reader on played seasons, side by side.   sh judge.sh OUTTAG "SEEDS" ARM ARM ..   (seasons in /root/w/ec/ARM-SEED, swings in /root/w/rec)
G=$(cd "$(dirname "$0")" && pwd); A=$G/..; t=$1; S=$2; shift 2; L=""; R=""; for a in "$@"; do d=""; r=""; for s in $S; do d="$d${d:+,}/root/w/ec/$a-$s"; r="$r${r:+,}/root/w/rec/$a-$s.bin"; done; L="$L $a=$d"; R="$R $a=$r"; done; P="python3 -W ignore -I"
$P $G/part1.py MLB=MLB $R > $G/out/own-$t.txt 2>&1 & $P $A/r24-04b10d/judge10d.py /root/b3-audit/ruled $L > $G/out/judge-$t.txt 2>&1 & wait
$P $A/r24arch/hitspread.py /root/w/he.pkl $L > $G/out/hitspread-$t.txt 2>&1; $P $A/r24arch/powermix.py /root/w/he.pkl $L > $G/out/powermix-$t.txt 2>&1
