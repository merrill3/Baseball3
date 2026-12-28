#!/bin/sh
# 7b2p2 (555): 552's whole-game readers (big52.sh) on the judged seasons, results in out/ here.   sh big55.sh joint|whole|hitspread TAG "SEEDS" ARM ..
cd "$(dirname "$0")"; W="python3 -W ignore ../r24-07b2p/nomtl.py"; r=$1; t=$2; S=$3; shift 3; L=""; for a in "$@"; do d=""; for s in $S; do d="$d${d:+,}/root/w/r8/$a-$s"; done; L="$L $a=$d"; done
case $r in joint) $W ../r24-07b2d/joint.py $L;; whole) $W ../r24arch/whole.py --where MLB=/root/b3-audit/ruled $L;; hitspread) [ -e /root/w/HE.pkl ] || python3 -W ignore ../r24-04b10g/he.py /root/w/HE.pkl; $W ../r24arch/hitspread.py /root/w/HE.pkl $L;; esac > out/$r-$t.txt 2>&1
