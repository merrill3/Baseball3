#!/bin/sh
# 7b2u8: play an arm of this folder in the 670 copy, read it, 614's rows less `who`.   sh round.sh ARM   (675 to 678 only)
cd "$(dirname "$0")"; A=$1; S="675 676 677 678"; D=/root/w/r668; export OPENBLAS_NUM_THREADS=1; [ -s arms/$A.json ] && [ -s arms/l$A.json ] || { echo "no arm $A"; exit 1; }
sh play670.sh $D /root/w/r670c $PWD/arms/$A.json $S; [ $(ls $D/$A-67[5678]/ok | wc -l) = 4 ] || { echo "NOT ALL PLAYED"; exit 1; }
python3 -W ignore read670.py $D $A .435 $S > out/$A-read.txt 2>&1 & (SAVE=$D/s614-$A.json python3 -W ignore ../r24-07b2u4/save614.py $D $A who - $S > /dev/null 2> $D/s614.err; python3 -W ignore ../r24-07b2u6/r614.py $D $A $D/s614-$A.json $S > out/$A-614.txt 2>&1) & wait
(cd $D; sha256sum $A-67[5678].st $A-67[5678].tr $A-67[5678].ch $A-67[5678].hz | cut -c1-16,65-) > out/$A-hashes.txt; tail -3 out/$A-614.txt | cut -c1-300
