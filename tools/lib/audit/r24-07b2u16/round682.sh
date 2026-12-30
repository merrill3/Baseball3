#!/bin/sh
# 7b2u16: plays both arms on the eight build seeds from the copy with patch682.py, proves them.   sh round682.sh
cd "$(dirname "$0")"; HERE=$PWD; D=/root/w/r668; export OPENBLAS_NUM_THREADS=1
sh ../r24-07b2u8/play670.sh $D /root/w/r682c "$HERE/arms/e3.json $HERE/arms/e3h.json" 675 676 677 678 679 680 681 682; [ $(ls $D/e3-6*/ok $D/e3h-6*/ok | wc -l) = 16 ] || { echo "NOT ALL PLAYED"; exit 1; }
for a in e3 e3h; do (cd $D; sha256sum $a-6??.st $a-6??.tr $a-6??.ch $a-6??.hz | cut -c1-16,65-) > out/$a-hashes.txt; sh ../r24-07b2u6/prove668.sh /root/w/p682 arms/$a.json | grep -o 'checksum.*' >> out/prove.txt; done; tail -2 out/prove.txt
