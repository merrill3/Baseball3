#!/bin/sh
# 7b2u13: one round: fits TO from FROM (played), plays it on the eight build seeds, reads it.   sh round676.sh FROM TO KAPPA     ; no TO: reads FROM's rows only
cd "$(dirname "$0")"; HERE=$PWD; F=$1; A=$2; K=$3; S="675 676 677 678 679 680 681 682"; D=/root/w/r668; W=/root/w/aud; export OPENBLAS_NUM_THREADS=1
rows() { [ -s $D/$1.rows.json ] && return; mkdir -p $W; for x in ../r24-*; do b=$(basename $x); [ $b = r24-07b2u8 ] || ln -sfn $(realpath $x) $W/$b; done; [ -d $W/r24-07b2u8 ] || cp -r ../r24-07b2u8 $W/
cp ../r24-07b2u9/arms/*c4.json arms/*.json $W/r24-07b2u8/arms/ 2>/dev/null; f=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['feet'])" $W/r24-07b2u8/arms/l$1.json); (cd $W/r24-07b2u8; python3 -W ignore read670.py $D $1 $f $S > out/$1-read.txt 2>&1 || tail -3 out/$1-read.txt); }
rows $F; [ "$A" ] || exit
[ -s arms/$A.json ] || python3 -u -W ignore fit676.py $F $A $D/$F.rows.json $K $S > out/fit-$A.txt 2>&1; [ -s arms/$A.json ] || { tail -3 out/fit-$A.txt; exit 1; }
sh ../r24-07b2u8/play670.sh $D /root/w/r676c $HERE/arms/$A.json $S; [ $(ls $D/$A-6*/ok | wc -l) = 8 ] || { echo "NOT ALL PLAYED"; exit 1; }
sh read676.sh $A
