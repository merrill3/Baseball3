#!/bin/sh
# 7b2h2 (557): the seasons, in /root/w/r8, copy /root/w/copy57 (r24-07b2r2/copy50.sh).   sh judge.sh try | judge | base 
cd "$(dirname "$0")"; export COPY=${COPY-/root/w/copy57}; P=../r24-07b2r2/play50.sh; case $1 in try) S="104 105 106 107";; judge) S="537 538 539 540";; esac; shift; for a in "$@"; do sh $P /root/w/r8 $a arms/$a.json $S; done
