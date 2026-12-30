#!/bin/sh
# 7b2u9: the verdict in two moves, with a commit and push between them.   sh judge670.sh play|read SEED ..      A= the arm (c4); T= where the papers go (out/verdict; out/prove on the build seeds)
#   play (about 5 minutes for eight seasons, in the background): the arm and `who`, then their hashes in $T/hashes.txt.  read: stops unless hashes.txt is committed and the seasons still have those hashes; prints every row and the verdict, once.
W=$1; shift; cd "$(dirname "$0")"; A=${A:-c4}; T=${T:-out/verdict}; D=${D:-/root/w/r668}; C=${C:-/root/w/r670c}; export OPENBLAS_NUM_THREADS=1; [ $# -gt 0 ] && [ -s arms/$A.json ] && [ -s arms/l$A.json ] && [ -s rule670.json ] || { echo "no arm $A, rule or seeds"; exit 1; }
sums() { (cd $D && for a in $A who; do for s in "$@"; do sha256sum $a-$s.st $a-$s.tr $a-$s.ch $a-$s.hz $a-$s.run $a-$s.hit $a-$s.gb; done; done | cut -c1-16,65-); }
case $W in
play) (cd $C/js/core; sha256sum manager.js tune.js ball.js ratings.js game.js | cut -c1-16,65-) | cmp - out/patched-rec.txt || { echo "the copy isn't 670's"; exit 1; }
 mkdir -p $T; sh ../r24-07b2u8/play670.sh $D $C "$PWD/arms/$A.json $PWD/../r24-07b2u4/arms/who.json" "$@"; for s in "$@"; do for a in $A who; do [ -e $D/$a-$s/ok ] || { echo "NOT PLAYED $a $s"; exit 1; }; done; done
 sums "$@" > $T/hashes.txt; wc -l $T/hashes.txt; echo "now commit and push $T/hashes.txt, then read";;
read) git ls-files --error-unmatch $T/hashes.txt > /dev/null 2>&1 && git diff --quiet HEAD -- $T/hashes.txt || { echo "commit hashes.txt first"; exit 1; }; sums "$@" | cmp - $T/hashes.txt || { echo "the seasons are not those"; exit 1; }
 SV=$D/s614-$A-$1.json; SAVE=$SV python3 -W ignore ../r24-07b2u4/save614.py $D $A who - "$@" > /dev/null 2> $D/s614.err & python3 -W ignore -c "import sys; sys.path.insert(0,'.'); from read671 import *; ourrows('$D','$A',[int(s) for s in '$*'.split()])" & wait
 python3 -W ignore judge671.py $D $A $SV "$@" > $T/read.txt; cat $T/read.txt;;
esac
