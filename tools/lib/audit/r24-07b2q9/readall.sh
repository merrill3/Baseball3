#!/bin/sh
# 7b2q9: every read of one set of seasons, into out/TAG-*.txt.   sh readall.sh TAG "ARMS FOR read646 (comma)" SEED ..      (hbfw, second3 and second3s must be played)
export OPENBLAS_NUM_THREADS=1; T=$1; R=$2; shift 2; D=/root/w/r642; Q=../r24-07b2q7
for a in hbfw second3 second3s; do f=; for s in "$@"; do f="$f $D/$a-$s.ev"; done; python3 -I -W ignore ../r24-07b2q4/ours639.py $a $f > /root/w/log/ours-$a.txt 2>&1; done
python3 -I -W ignore $Q/beside642.py second3,second3s "$@" > out/$T-beside-second3.txt 2>/root/w/log/b1 &
python3 -I -W ignore read646.py $R "$@" > out/$T-read.txt 2>/root/w/log/r & wait
python3 -I -W ignore $Q/beside642.py second3s,second3 "$@" > out/$T-beside-second3s.txt 2>/root/w/log/b2 &
python3 -W ignore $Q/gates642.py second3 "$@" > out/$T-gates-second3.txt 2>/root/w/log/g1; wait
python3 -W ignore $Q/gates642.py second3s "$@" > out/$T-gates-second3s.txt 2>/root/w/log/g2 /root/w/log/h
python3 -I -W ignore hr646.py "$@" > out/$T-hr.txt 2>/root/w/log/h
wc -l out/$T-*; tail -n 3 /root/w/log/b1 /root/w/log/b2 /root/w/log/r /root/w/log/g1 /root/w/log/g2 /root/w/log/h
