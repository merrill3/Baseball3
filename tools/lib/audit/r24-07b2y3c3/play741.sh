#!/bin/sh
# 7b2y3c3 (741): 735's play735.sh with the hit recorder's copy and folder turned to 736's build (c740, r740). One play of a season for each of three recorders, no draw added, so the same games (same741.py). A season begun is never begun again.
#   SEEDS="695 696 697 698" sh play741.sh hit|gb|st ARM ..
H=$(cd "$(dirname "$0")" && pwd); t=/root/w/tool/r24-07b2y3b3; mkdir -p $t; for d in $H/../r24-07b2[a-z]*; do ln -sfn $(realpath $d) /root/w/tool/$(basename $d) 2>/dev/null; done
rm -f $t; mkdir -p $t; sed 's#/root/w/c733#/root/w/c740#; s#/root/w/r733#/root/w/r740#' $H/../r24-07b2y3b3/play735.sh > $t/play.sh; sh $t/play.sh "$@"
