#!/bin/sh
# 7b2u12: one round on the eight build seeds. 670's reader and fit674.py run from a scratch copy of 670's folder (they write beside themselves).   sh round674.sh FROM TO      (FROM played; fits TO, stops unless both its arm files are there, plays it, reads it: 671's rows, the new rows, 614's)
cd "$(dirname "$0")"; HERE=$PWD; F=$1; A=$2; S="675 676 677 678 679 680 681 682"; D=/root/w/r668; Q=/root/w/aud; export OPENBLAS_NUM_THREADS=1
mkdir -p $Q; for x in ../r24-*; do b=$(basename $x); [ $b = r24-07b2u8 ] || ln -sfn $(realpath $x) $Q/$b; done; [ -d $Q/r24-07b2u8 ] || cp -r ../r24-07b2u8 $Q/
cp ../r24-07b2u9/arms/*c4.json arms/*.json $Q/r24-07b2u8/arms/ 2>/dev/null; cp fit674.py $Q/r24-07b2u8/; cd $Q/r24-07b2u8
[ -s $D/$F.rows.json ] || python3 -W ignore read670.py $D $F .435 $S > out/$F-read.txt 2>&1; [ -s $D/$F.rows.json ] || { echo "NO ROWS OF $F"; tail -3 out/$F-read.txt; exit 1; }
[ "$A" ] || { ONLY=1 python3 -W ignore fit674.py $D $F x $HERE/out/mlb674.json $S; exit; }
[ -s arms/$A.json ] || python3 -u -W ignore fit674.py $D $F $A $HERE/out/mlb674.json $S > out/fit-$A.txt 2>&1; [ -s arms/$A.json ] && [ -s arms/l$A.json ] || { echo "NO ARM $A"; tail -3 out/fit-$A.txt; exit 1; }
cp arms/$A.json arms/l$A.json $HERE/arms/; cp out/fit-$A.txt $HERE/out/; cd $HERE; sh ../r24-07b2u8/play670.sh $D /root/w/r670c $HERE/arms/$A.json $S; [ $(ls $D/$A-6*/ok | wc -l) = 8 ] || { echo "NOT ALL PLAYED"; exit 1; }
sh read674.sh $A
