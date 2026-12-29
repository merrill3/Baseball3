#!/bin/sh
# 7b2u2: the verdict in two moves, with a push between them.   sh judge659.sh play|read OUTDIR SEASONS REC ARM.json SEED ..
W=$1; T=$(realpath $2); D=$3; C=$4; cd "$(dirname "$0")"; F=$5; A=$(basename $5 .json); shift 5
case $W in
play) sh play659.sh $D $C "$F ../r24-07b2w/arms/hbfw2.json" "$@"; (cd $D && sha256sum $(for s in "$@"; do ls -d $A-$s.* hbfw2-$s.* $A-$s/*.gz hbfw2-$s/*.gz; done | grep -v 'log$\|f32$') | cut -c1-16,65-) > $T/hashes.txt; wc -l $T/hashes.txt; echo "commit and push hashes.txt before any other step";;
read) SAVE=$D/s614.json python3 -W ignore ../r24-07b2r8/read614.py $D $A hbfw2 - "$@" > $T/read-614.txt; python3 -W ignore judge659.py $D $A $D/s614.json "$@" > $T/read.txt;;
esac
