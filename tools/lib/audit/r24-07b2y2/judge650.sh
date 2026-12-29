#!/bin/sh
# 7b2y2: the verdict in two moves, with a push between them.   sh judge650.sh play|read OUTDIR SEASONS COPY SEED ..        (OUTDIR: where the hashes and the read go)
W=$1; T=$(realpath $2); D=$3; C=$4; shift 4; cd "$(dirname "$0")"
case $W in
play) sh play650.sh $D $C "arms/err.json ../r24-07b2w/arms/hbfw2.json" "$@"; (cd $D && sha256sum *.er *.run *.hit *.gb *.ev *.past */*.gz | cut -c1-16,65-) > $T/hashes.txt; wc -l $T/hashes.txt; echo "commit and push hashes.txt before any other step";;
read) (SAVE=$D/g11.json python3 -W ignore ../r24-07b2r8/read614.py $D err hbfw2 - "$@" > $T/read-614.txt) & python3 -W ignore read650.py $D "$@" > $T/read.txt; wait; python3 -W ignore expect650.py $D "$@" >> $T/read.txt; python3 -W ignore going650.py $D "$@" >> $T/read.txt; python3 -W ignore g11.py $D/g11.json "$@" > $T/read-g11.txt;;
esac
