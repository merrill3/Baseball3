#!/bin/sh
# 7b2p (552): the whole-game readers with Montreal out (nomtl.py): whole curves, hitters' spreads, balls in the wrong place.   sh big52.sh TAG "SEEDS" ARM ..
cd "$(dirname "$0")"; W="python3 -W ignore nomtl.py"; t=$1; S=$2; shift 2; L=""; for a in "$@"; do d=""; for s in $S; do d="$d${d:+,}/root/w/r8/$a-$s"; done; L="$L $a=$d"; done
[ -e /root/w/HE.pkl ] || python3 -W ignore ../r24-04b10g/he.py /root/w/HE.pkl
$W ../r24-07b2d/joint.py $L > out/joint-$t.txt 2>&1 & $W ../r24arch/whole.py --where MLB=/root/b3-audit/ruled $L > out/whole-$t.txt 2>&1 & wait; $W ../r24arch/hitspread.py /root/w/HE.pkl $L > out/hitspread-$t.txt 2>&1
