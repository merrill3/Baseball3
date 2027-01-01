#!/bin/sh
# 7b2g4d (737): every reader, into out/ here.   sh all.sh
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; for p in part0 part2 part3 part1; do python3 -I -B -W ignore $p.py > out/$p.txt 2> /root/w/$p.err || tail -n 3 /root/w/$p.err; done; for s in 631 632 633 634; do python3 -I -B -W ignore proof.py /root/w/s737/joined-$s.f32; done > out/proof.txt; rm -f /root/w/s737/*.out /root/w/s737/*.mv
