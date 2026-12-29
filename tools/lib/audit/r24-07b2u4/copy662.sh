#!/bin/sh
# 7b2u4: 7b2u2's two copies outside the repository with patch662.py on top: PLAIN (the proof) and REC (the seasons). Prints the patched files' hashes.   sh copy662.sh PLAIN REC
set -e; cd "$(dirname "$0")"; sh ../r24-07b2u2/copy659.sh $1 $2 > /dev/null
for c in $1 $2; do python3 -I patch662.py $c; done
mkdir -p $2/tools/lib/audit/r24-07b2u4; cp rec662.js $2/tools/lib/audit/r24-07b2u4/
cd $1/js/core; sha256sum manager.js tune.js ball.js ratings.js | cut -c1-16,65-; cd - > /dev/null
for f in manager.js tune.js ratings.js; do cmp $1/js/core/$f $2/js/core/$f; done
