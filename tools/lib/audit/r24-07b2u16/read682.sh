#!/bin/sh
# 7b2u16: reads both arms, two at a time.   sh read682.sh
cd "$(dirname "$0")"; D=/root/w/r668; S="675 676 677 678 679 680 681 682"; export OPENBLAS_NUM_THREADS=1
for a in e3 e3h; do ( python3 -W ignore read682.py $a $S > out/$a-read.txt 2>&1; SAVE=$D/s614-$a.json python3 -W ignore ../r24-07b2u4/save614.py $D $a who - $S > /dev/null 2> $D/s614-$a.err; python3 -W ignore ../r24-07b2u6/r614.py $D $a $D/s614-$a.json $S > out/$a-614.txt 2>&1; EMU=0 python3 -W ignore hold682.py $a $S > out/hold-$a.txt 2>&1 ) & done; wait
python3 table682.py > out/table.txt 2>&1; tail -1 out/e3-614.txt out/e3h-614.txt
