#!/bin/sh
# 7b2u13: reads a played arm beside c4: hashes, the rows, 614's rows less who.   sh read676.sh ARM
cd "$(dirname "$0")"; A=$1; S="675 676 677 678 679 680 681 682"; D=/root/w/r668; export OPENBLAS_NUM_THREADS=1
(cd $D; sha256sum $A-6??.st $A-6??.tr $A-6??.ch $A-6??.hz | cut -c1-16,65-) > out/$A-hashes.txt
python3 -W ignore new676.py c4,$A $S > out/$A-read.txt 2>&1
(SAVE=$D/s614-$A.json python3 -W ignore ../r24-07b2u4/save614.py $D $A who - $S > /dev/null 2> $D/s614.err; python3 -W ignore ../r24-07b2u6/r614.py $D $A $D/s614-$A.json $S > out/$A-614.txt 2>&1); tail -1 out/$A-614.txt | cut -c1-300
