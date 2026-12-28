#!/bin/sh
# 7b2p2 (555): the judged seasons, in /root/w/r8, copy /root/w/copy55 (r24-07b2r2/copy50.sh). d1: v3 with the hidden draws dealt by league; v3 beside it.   sh judge.sh
cd "$(dirname "$0")"; export COPY=${COPY-/root/w/copy55}; P=../r24-07b2r2/play50.sh; S="465 466 467 468 469 470 471 472"; sh $P /root/w/r8 d1 arms/d1.json $S; sh $P /root/w/r8 v3 ../r24-07b2p/arms/v3.json $S; sh $P /root/w/r8 v3 ../r24-07b2p/arms/v3.json 104 105 106 107
