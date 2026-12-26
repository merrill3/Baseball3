#!/bin/sh
# Every reader on played seasons, side by side.   sh judge.sh OUTTAG "SEEDS" ARM ARM ..   (seasons in /root/w/ec/ARM-SEED, swings in /root/w/rec)
G=$(cd "$(dirname "$0")" && pwd); A=$G/..; t=$1; S=$2; shift 2; L=""; R=""; W=""; for a in "$@"; do d=""; r=""; for s in $S; do d="$d${d:+,}/root/w/ec/$a-$s"; r="$r${r:+,}/root/w/rec/$a-$s.bin"; done; L="$L $a=$d"; R="$R $a=$r"; done; P="python3 -W ignore -I"; H=/root/w/he.pkl
$P $G/curves.py $H $L > $G/out/curves-$t.txt 2>&1 & $P $A/r24arch/powermix.py $H $L > $G/out/powermix-$t.txt 2>&1 & wait
$P $A/r24arch/hitspread.py $H $L > $G/out/hitspread-$t.txt 2>&1 & $P $G/homers.py $H $L > $G/out/homers-$t.txt 2>&1 & wait
$P $A/r24-04b10g/part1.py MLB=MLB $R > $G/out/own-$t.txt 2>&1 & $P $A/r24-04b10b/season10b.py MLB=/root/b3-audit/ruled $L > $G/out/season-$t.txt 2>&1 & wait
$P $A/r24arch/whole.py MLB=/root/b3-audit/ruled $L > $G/out/whole-$t.txt 2>&1
