#!/bin/sh
# 7b2r3 (551): every reader on the judged seasons, today, l1, c1 (readings in out/*-judge.txt).   sh read51.sh       about 3 minutes
cd "$(dirname "$0")"; O=$PWD/out; S="457 458 459 460"; W="python3 -W ignore"; R=../r24-07b2r2; mkdir -p /tmp/b51
($W steps51.py /root/w/r8 "$S" l1 c1 today > $O/steps-judge.txt 2>&1) & (cd $R; $W rows50.py /root/w/r8 "$S" l1 c1 today > $O/rows-judge.txt 2>&1) & (cd $R; $W cases50.py /root/w/r8 "$S" l1 c1 today > $O/cases-judge.txt 2>&1) & (cd ../r24-07b2f2-turn; $W season48.py "$S" l1 c1 today > $O/season-judge.txt 2>&1) & wait
(cd $R; $W nomtl50.py /root/w/r8 "$S" l1 c1 today > $O/nomtl-judge.txt 2>&1; python3 chance50.py /root/w/r8 "$S" l1 c1 today > $O/chance-judge.txt 2>&1); sed "s#^O=.*/out; cd .*r24-07b2d\"; #O=$O; cd $PWD/../r24-07b2d; #" $R/judge.sh > /tmp/b51/j.sh; sh /tmp/b51/j.sh judge "$S" today l1 c1
