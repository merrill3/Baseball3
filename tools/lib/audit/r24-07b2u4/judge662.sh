#!/bin/sh
# 7b2u4: the verdict in two moves, with a push between them.   sh judge662.sh play|read DIR REC SEED ..      (play: the arm and hbfw2, eight seasons, about 5 minutes, then their hashes; read: once)
W=$1; D=$2; C=$3; shift 3; cd "$(dirname "$0")"; T=${T:-out}; A=${A:-who}; F=${F:-.435}; export OPENBLAS_NUM_THREADS=1
case $W in
play) sh play662.sh $D $C "arms/$A.json ../r24-07b2w/arms/hbfw2.json" "$@"; (cd $D && sha256sum $(for s in "$@"; do ls -d $A-$s.* hbfw2-$s.* $A-$s/*.gz hbfw2-$s/*.gz; done | grep -v 'log$\|f32$\|pk$') | cut -c1-16,65-) > $T/hashes.txt; wc -l $T/hashes.txt; echo "commit and push hashes.txt before any other step";;
read) SAVE=$D/s614-$A.json python3 -W ignore save614.py $D $A hbfw2 - "$@" && python3 -W ignore judge662.py $D $A $F $D/s614-$A.json "$@" > $T/read.txt; grep "PASS\|MISS\|SHEET" $T/read.txt;;
esac
