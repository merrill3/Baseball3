#!/bin/sh
# 7b2p (552): the judged seasons (the levers, the base, today's game), in /root/w/r8, copy /root/w/copy52.   sh judge.sh
cd "$(dirname "$0")"; export COPY=${COPY-/root/w/copy52}; P=../r24-07b2r2/play50.sh; S="461 462 463 464"; sh $P /root/w/r8 v3 arms/v3.json $S; sh $P /root/w/r8 c1 ../r24-07b2r3/arms/c1.json $S; sh $P /root/w/r8 today none $S
