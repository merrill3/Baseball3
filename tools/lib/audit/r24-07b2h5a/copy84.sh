#!/bin/sh
# 7b2h5a (584): 574's scratch copy (copy66.sh, up.py, chopfix.py) of today's engine, with two more words.   sh copy84.sh COPY
#   bat: [grip, speed, pitch, fall, back]   the topspin off the bat from the push the bat gave (bat.py's rule), the ball's own launch, exit speed and bat's climb; one bat speed and pitch (mph, degrees down, rpm of backspin) for all
#   push: share     the share of the ground's grip a ball gets where its topspin runs faster than it does (1: today; 0: no push forward). A question, not a candidate
#   dent: loss      the first 13 ft's loss is at least this (the ground's push acting ahead of the ball's middle: 5/7 x offset / radius). A question too
#   rise: [la, share] the first bounce of balls launched under la gives back this share of the downward speed (590's question)
set -e; H=$(cd "$(dirname "$0")" && pwd); F=$H/../r24-07b2f6; git -C $H diff --quiet HEAD -- $F; sh $F/copy66.sh $1; git -C $H diff --stat -- $F; B=$1/js/core/ball.js; python3 -I $F/up.py $B; python3 -I $F/chopfix.py $B; python3 -I $H/batword.py $B
