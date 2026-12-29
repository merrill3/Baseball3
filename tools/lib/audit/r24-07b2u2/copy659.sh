#!/bin/sh
# 7b2u2: two copies outside the repository: PLAIN (js/ and tools/ with the lever's patch: the proof) and REC (658's recording copy with the same patch: the seasons).   sh copy659.sh PLAIN REC
set -e; P=$1; V=$2; cd "$(dirname "$0")/.."; R=$(git rev-parse --show-toplevel)
mkdir -p $P; cp -r $R/js $R/tools $R/index.html $P/; python3 -I r24-07b2u2/patch659.py $P; (cd $P/js/core && sha256sum manager.js tune.js | cut -c1-16,65-)
sh r24-07b2r5/copy75.sh $V > /dev/null; python3 -I r24-07b2q/build98.py $V; python3 -I r24-07b2r8/past614.py $V; python3 -I r24-07b2u2/patch659.py $V
python3 -I - $V/js/core/ball.js <<'E'
import sys; p=sys.argv[1]; s=open(p).read(); a="        if (B.second && !o.force && o.i === 1) {"; assert s.count(a)==1; open(p,'w').write(s.replace(a,a+" if (B3.hook658) B3.hook658(o.rn, fd.pos);"))
E
for f in r24-07b2q/rec623.js r24-07b2o/rec637.js r24-07b2r8/rec614.js r24-07b2u/rec658.js; do mkdir -p $V/tools/lib/audit/$(dirname $f); cp $f $V/tools/lib/audit/$f; done
cmp $P/js/core/manager.js $V/js/core/manager.js; cmp $P/js/core/tune.js $V/js/core/tune.js
ln -sfn $V /root/w/copy623; node r24-07b2f2-turn/parks.js $V > /root/w/outparks; cat /root/w/outparks
