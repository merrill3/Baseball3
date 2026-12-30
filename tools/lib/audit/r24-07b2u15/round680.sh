#!/bin/sh
# 7b2u15: one round: fits TO from FROM (played) with FIT, plays it on the eight build seeds, reads it beside c4.   sh round680.sh FIT.py FROM TO
cd "$(dirname "$0")"; HERE=$PWD; F=$2; A=$3; S="675 676 677 678 679 680 681 682"; D=/root/w/r668; export OPENBLAS_NUM_THREADS=1
[ -s arms/$A.json ] || python3 -u -W ignore $1 $F $A $S > out/fit-$A.txt 2>&1; [ -s arms/$A.json ] || { tail -3 out/fit-$A.txt; exit 1; }
sh ../r24-07b2u8/play670.sh $D /root/w/r676c $HERE/arms/$A.json $S; [ $(ls $D/$A-6*/ok | wc -l) = 8 ] || { echo "NOT ALL PLAYED"; exit 1; }
(cd $D; sha256sum $A-6??.st $A-6??.tr $A-6??.ch $A-6??.hz | cut -c1-16,65-) > out/$A-hashes.txt
python3 -W ignore new680.py $A $S > out/$A-read.txt 2>&1
(SAVE=$D/s614-$A.json python3 -W ignore ../r24-07b2u4/save614.py $D $A who - $S > /dev/null 2> $D/s614.err; python3 -W ignore ../r24-07b2u6/r614.py $D $A $D/s614-$A.json $S > out/$A-614.txt 2>&1); tail -1 out/$A-614.txt | cut -c1-300
sh ../r24-07b2u6/prove668.sh /root/w/p676 arms/$A.json > out/prove-$A.txt 2>&1; cat out/prove-$A.txt
