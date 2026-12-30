#!/bin/sh
# 7b2u9: one round. 670's own scripts run from a scratch copy of their folder (they write beside themselves), so 670's folder stays as it was.   sh round671.sh FROM TO      (FROM played; fits TO, stops unless its arm file is there, plays it on 675 to 678, reads it)
cd "$(dirname "$0")"; HERE=$PWD; F=$1; A=$2; S="675 676 677 678"; D=/root/w/r668; Q=/root/w/aud; export OPENBLAS_NUM_THREADS=1
mkdir -p $Q; for x in ../r24-*; do b=$(basename $x); [ $b = r24-07b2u8 ] || ln -sfn $(realpath $x) $Q/$b; done; [ -d $Q/r24-07b2u8 ] || cp -r ../r24-07b2u8 $Q/; cp arms/*.json $Q/r24-07b2u8/arms/ 2>/dev/null; cd $Q/r24-07b2u8
[ -s $D/$F.rows.json ] || python3 -W ignore read670.py $D $F .435 $S > out/$F-read.txt; cmp out/$F-read.txt $HERE/../r24-07b2u8/out/$F-read.txt && echo "$F reads as 670's"
[ -s arms/$A.json ] || python3 -u -W ignore fit670.py $D $F $A $S > out/fit-$A.txt; [ -s arms/$A.json ] && [ -s arms/l$A.json ] || { echo "NO ARM $A"; exit 1; }
cp arms/$A.json arms/l$A.json $HERE/arms/; cp out/fit-$A.txt $HERE/out/; sh round.sh $A; cp out/$A-read.txt out/$A-614.txt out/$A-hashes.txt $HERE/out/; tail -2 $HERE/out/$A-614.txt
