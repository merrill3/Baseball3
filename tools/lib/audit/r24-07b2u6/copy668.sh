#!/bin/sh
# 7b2u6: 7b2u4's two copies with patch668.py on top.   sh copy668.sh PLAIN REC
set -e; cd "$(dirname "$0")"; sh ../r24-07b2u4/copy662.sh $1 $2 > /dev/null
for c in $1 $2; do python3 -I patch668.py $c; done; mkdir -p $2/tools/lib/audit/r24-07b2u6; cp rec668.js $2/tools/lib/audit/r24-07b2u6/
(cd $1/js/core; sha256sum manager.js tune.js ball.js ratings.js game.js | cut -c1-16,65-); for f in manager.js tune.js ratings.js game.js; do cmp $1/js/core/$f $2/js/core/$f; done
