#!/bin/sh
# 7b2f53 (721): c49 with the two recorders of the doubled-off race (S44 and S46; `BALL.off` is left out of the arm, so nothing moves).   sh copy53.sh /root/w/c49 /root/w/c53
set -e; H=$(cd "$(dirname "$0")/.." && pwd); sh $H/r24-07b2f44/copy44.sh $1 ${2}a; sh $H/r24-07b2f46/copy46.sh ${2}a $2
