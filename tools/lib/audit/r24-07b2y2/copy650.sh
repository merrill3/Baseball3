#!/bin/sh
# 7b2y2: the recording copy: 614's (r24-07b2r8/HANDOFF.md step 2), the patch, 645's notes, rec650.js; and the file 614's readers want.   sh copy650.sh COPY
set -e; V=$1; cd "$(dirname "$0")/.."; sh r24-07b2r5/copy75.sh $V > /dev/null; python3 -I r24-07b2y2/patch650.py $V; python3 -I r24-07b2q/build98.py $V; python3 -I r24-07b2r8/past614.py $V; python3 -I r24-07b2y2/note650.py $V
for f in r24-07b2q/rec623.js r24-07b2o/rec637.js r24-07b2r8/rec614.js r24-07b2y2/rec650.js; do mkdir -p $V/tools/lib/audit/$(dirname $f); cp $f $V/tools/lib/audit/$f; done
ln -sfn $V /root/w/copy623; node r24-07b2f2-turn/parks.js $V > /root/w/outparks; cat /root/w/outparks
