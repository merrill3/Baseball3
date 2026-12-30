#!/bin/sh
# 7b2u18: the second verdict in two moves, a commit and push between them (from 7b2u9's judge670.sh).   sh judge684.sh play|read SEED ..      T= where the papers go (out/verdict; out/prove-N on the build seeds)
#   play (in the background): e4 and `who`, then their hashes in $T/hashes.txt.  read: stops unless hashes.txt is committed and the seasons still have those hashes, or if it was read before; prints every row and the verdict, once.
W=$1; shift; cd "$(dirname "$0")"; A=e4; T=${T:-out/verdict}; export D=${D:-/root/w/r668}; C=${C:-/root/w/r684c}; export OPENBLAS_NUM_THREADS=1; AR=$PWD/../r24-07b2u17/arms
[ $# -gt 0 ] && [ -s $AR/$A.json ] && [ -s $AR/l$A.json ] && [ -s rule684.json ] || { echo "no arm $A, rule or seeds"; exit 1; }
sums() { (cd $D && for a in $A who; do for s in "$@"; do sha256sum $a-$s.st $a-$s.tr $a-$s.ch $a-$s.hz $a-$s.run $a-$s.hit $a-$s.gb; done; done | cut -c1-16,65-); }
case $W in
play) (cd $C/js/core; sha256sum manager.js tune.js ball.js ratings.js game.js | cut -c1-16,65-) | cmp - out/patched-rec.txt || { echo "the copy isn't 684's"; exit 1; }
 mkdir -p $T; sh ../r24-07b2u8/play670.sh $D $C "$AR/$A.json $PWD/../r24-07b2u4/arms/who.json" "$@"; for s in "$@"; do for a in $A who; do [ -e $D/$a-$s/ok ] || { echo "NOT PLAYED $a $s"; exit 1; }; done; done
 sums "$@" > $T/hashes.txt; wc -l $T/hashes.txt; echo "now commit and push $T/hashes.txt, then read";;
read) [ ! -s $T/read.txt ] || { echo "already read: $T/read.txt"; exit 1; }; git ls-files --error-unmatch $T/hashes.txt > /dev/null 2>&1 && git diff --quiet HEAD -- $T/hashes.txt || { echo "commit hashes.txt first"; exit 1; }; sums "$@" | cmp - $T/hashes.txt || { echo "the seasons are not those"; exit 1; }
 SV=$D/s614-$A-$1-$#.json; SAVE=$SV python3 -W ignore ../r24-07b2u4/save614.py $D $A who - "$@" > /dev/null 2> $D/s614-$1.err; python3 -W ignore ../r24-07b2u6/r614.py $D $A $SV "$@" > $T/614.txt 2> $D/r614-$1.err; grep -q 'past two errors' $T/614.txt || { echo "614's rows weren't read"; tail -3 $D/s614-$1.err $D/r614-$1.err; exit 1; }
 python3 -W ignore judge686.py $A $T/614.txt "$@" > $T/read.t 2> $D/judge-$1.err && mv $T/read.t $T/read.txt && cat $T/read.txt || { rm -f $T/read.t; tail -5 $D/judge-$1.err; exit 1; };;
esac
