#!/bin/sh
# 7b2u17: plays both arms on the eight build seeds from the copy with patch684.py.   sh round684.sh
cd "$(dirname "$0")"; HERE=$PWD; D=/root/w/r668; export OPENBLAS_NUM_THREADS=1
sh ../r24-07b2u8/play670.sh $D /root/w/r684c "$HERE/arms/e4.json $HERE/arms/e4h.json" 675 676 677 678 679 680 681 682; [ $(ls $D/e4-6*/ok $D/e4h-6*/ok | wc -l) = 16 ] || { echo "NOT ALL PLAYED"; exit 1; }
for a in e4 e4h; do (cd $D; sha256sum $a-6??.st $a-6??.tr $a-6??.ch $a-6??.hz | cut -c1-16,65-) > out/$a-hashes.txt; done
printf '%s\n' ../r24-07b2u15/arms/e2.json ../r24-07b2u16/arms/e3.json ../r24-07b2u16/arms/e3h.json arms/e4.json arms/e4h.json | xargs -P 4 -L1 sh ../r24-07b2u6/prove668.sh /root/w/p684 | grep -o 'checksum.*' >> out/prove.txt; tail -5 out/prove.txt
