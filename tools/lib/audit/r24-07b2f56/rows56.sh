#!/bin/sh
# 7b2f56: 722's and 723's readers on the composites, in the copy of the audit folder; tables copied to our out/.   sh rows56.sh   (after proof56.py)
A=${AUD:-/root/w/aud}; O=/home/user/Baseball3/tools/lib/audit/r24-07b2f56/out; export SEEDS="631 632 633 634" KD=3 KF=2; cd $A/r24-07b2f50
sed 's/^g=F$/raise SystemExit/' other50.py > other56.py   # a composite has no runs and no games: its last lines are left out
for K in k75 P Q R; do python3 -I -W ignore other56.py t16f t16f $K $K _54$K > /dev/null & done; wait
for K in k75 P Q R; do python3 -I -W ignore read50.py t16f t16fn $K ${K}n rows54_$K > /dev/null & done; wait
python3 -I -W ignore read50.py t16f t16fn t16fn t16f rows54_t16fn > /dev/null; python3 -I -W ignore read50.py t16f t16fn Pn P rows54_Pn > /dev/null
cp out/other50_54*.txt out/rows54_*.txt ../r24-07b2f54/out/; cd ../r24-07b2f54
sed "s/('k50','k75','k150')/('k75','P','Q','R')/; s/if a=='k50'/if a=='k75'/" over90.py > over56.py; sed "s/('k50','k75','k150')/('k75','P','Q','R','t16fn','Pn')/" moves.py > moves56.py
python3 ./over56.py > $O/over90.txt; python3 moves56.py > /dev/null; cp out/moves.txt $O/moves.txt
for K in k75 P Q R; do cp out/other50_54$K.txt $O/other_$K.txt; cp out/rows54_$K.txt $O/rows_$K.txt; done
