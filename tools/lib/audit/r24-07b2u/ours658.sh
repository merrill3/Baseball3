#!/bin/sh
# 7b2u: our side. Makes the copy (7b2r8's hooks, and one more in askAt), proves the checksum, replays 651 to 654 on hbfw2 four at once into /root/w/r658.   sh ours658.sh
set -e; A=$(cd "$(dirname "$0")/.." && pwd); V=/root/w/c658; D=/root/w/r658; mkdir -p $D; cd $A; [ -d $V ] || { sh r24-07b2r5/copy75.sh $V; python3 -I r24-07b2q/build98.py $V; python3 -I r24-07b2r8/past614.py $V
python3 -I - $V/js/core/ball.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="        if (B.second && !o.force && o.i === 1) {"; assert s.count(a)==1; open(p,'w').write(s.replace(a,a+" if (B3.hook658) B3.hook658(o.rn, fd.pos);"))
P
}
for f in r24-07b2q/rec623.js r24-07b2o/rec637.js r24-07b2r8/rec614.js r24-07b2u/rec658.js; do mkdir -p $V/tools/lib/audit/$(dirname $f); cp $f $V/tools/lib/audit/$f; done
L="$(cat r24-07b2w/arms/hbfw2.json)"; cd $V; export LEVERS="$L" B3_TWEAK=$V/tools/lib/audit/r24-07b2u/rec658.js
OUT=/root/w/gt.f32 node tools/gametest.js 1000 7 | tail -2
for s in 651 652 653 654; do echo $s; done | D=$D xargs -P 4 -I{} sh -c 'd=$D/hbfw2-{}; [ -e $d/ok ] && exit 0; mkdir -p $d; OUT=$d.f32 node tools/audit.js engine-cache --seasons=1 --seed={} --out=$d > $d.log 2>&1 && touch $d/ok && echo "{} done" || { echo "FAILED {}"; tail -3 $d.log; }'
