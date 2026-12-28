#!/bin/sh
# 7b2r3 (551): the judged seasons, played (c1, l1, today) in /root/w/r8, copy /root/w/copy51.   sh judge.sh
cd "$(dirname "$0")"; export COPY=${COPY-/root/w/copy51}; P=../r24-07b2r2/play50.sh; S="457 458 459 460"; sh $P /root/w/r8 c1 arms/c1.json $S; sh $P /root/w/r8 l1 ../r24-07b2r2/arms/l1.json $S; sh $P /root/w/r8 today none $S
