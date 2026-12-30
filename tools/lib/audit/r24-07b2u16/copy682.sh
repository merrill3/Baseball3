#!/bin/sh
# 7b2u16: 7b2u13's two copies with patch682.py on top.   sh copy682.sh PLAIN REC
set -e; cd "$(dirname "$0")"; sh ../r24-07b2u13/copy676.sh $1 $2 > /dev/null; for c in $1 $2; do python3 -I patch682.py $c; done
(cd $1/js/core; sha256sum manager.js tune.js ball.js ratings.js game.js | cut -c1-16,65-); for f in manager.js tune.js ratings.js game.js; do cmp $1/js/core/$f $2/js/core/$f; done
