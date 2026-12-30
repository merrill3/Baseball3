#!/bin/sh
# 7b2u17: reads both arms side by side.   sh read684.sh
cd "$(dirname "$0")"; D=/root/w/r668; S="675 676 677 678 679 680 681 682"; export OPENBLAS_NUM_THREADS=1
for a in e4 e4h; do python3 -W ignore read684.py $a $S > out/$a-read.txt 2>&1 & ( SAVE=$D/s614-$a.json python3 -W ignore ../r24-07b2u4/save614.py $D $a who - $S > /dev/null 2> $D/s614-$a.err; python3 -W ignore ../r24-07b2u6/r614.py $D $a $D/s614-$a.json $S > out/$a-614.txt 2>&1 ) & done; wait
python3 -W ignore hand684.py e2 e3h e4 e4h > out/hand.txt 2>&1; python3 table684.py > out/table.txt 2>&1
