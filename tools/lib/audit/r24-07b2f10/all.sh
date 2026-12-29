#!/bin/sh
# 7b2f10 (654): the readings in order, once the batters' lists are in; each writes out/. Run from this folder.   sh all.sh JOIN | LEVEL | CELLS
P="python3 -I -W ignore"; B=../r24-07b2f9b; O=$(pwd)/out
case $1 in
JOIN) cd $B; $P join651.py > $O/join.txt 2>&1; $P defl7.py > $O/defl7.txt 2>&1; cat $O/join.txt $O/defl7.txt;;
LEVEL) shift; for a in "$@"; do (cd $B; $P dir7.py $a DEFL=1 > $O/dir-$a.txt 2>&1); done; tail -n 40 $O/dir-*.txt;;
CELLS) cd $B; $P fitw.py > $O/fitw.txt 2>&1; sed 's/seeds=(607,608,609,610,631,632,633,634),\*\*kw) for s in range(1,6)/seeds=(631,632,633,634),**kw) for s in range(1,6)/' seas7.py > seas7_10.py; $P seas7_10.py CELLS RULE=fit ARM=like DEFL=1 > $O/cells.txt 2>&1; rm seas7_10.py; tail $O/cells.txt;;
esac
