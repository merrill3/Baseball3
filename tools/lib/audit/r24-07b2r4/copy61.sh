#!/bin/sh
# 7b2r4 (561): the scratch copy of the game this step tosses with (never js/ here): 7b2r2's copy, 7b2f3's switches, and three more parts handed out.   sh copy61.sh COPY
set -e; cd "$(dirname "$0")"; [ -e $1/js ] || sh ../r24-07b2r2/copy50.sh $1; python3 -I ../r24-07b2f3/scratch.py $1; python3 -I - $1/js/core/ball.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="    tagupOdds: tagupOdds, tagTimes"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"    cover: cover, unsure: unsure, turnShare: turnShare, tagupOdds: tagupOdds, tagTimes"))
P
