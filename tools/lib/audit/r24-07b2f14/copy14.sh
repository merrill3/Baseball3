#!/bin/sh
# 7b2f14 (675): after ../r24-07b2f13/copy13.sh: groundBall shows the recorder its clock, before the wild throw's draw. Scratch copies only; draws nothing. Then the levers of both arms.   sh copy14.sh /root/w/c651
D=$(realpath $1); case "$D" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
H=$(cd "$(dirname "$0")/.." && pwd); for d in r24-07b2f6 r24-07b2f9b r24-07b2f10 r24-07b2f11 r24-07b2f12 r24-07b2f13 r24-07b2f14 r24-07b2w r24arch; do cp -r $H/$d $D/tools/lib/audit/; done
grep -q G675 $D/js/core/ball.js || python3 - $D/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="    // A wild throw: the out isn't made and everyone moves up.\n"; assert s.count(a)==1
s=s.replace(a,"    B3.G675 = [T0, up, ran, fd.xfer, hurry, dist(P0, base(1)), throwTime(dist(P0, base(1)), fd.arm), cover(D, 1, [fd.pos]).t, tb, t1, carries(1) ? 1 : 0, choice.b, choice.margin, fd.arm, dist(fd.at, Q0)];\n"+a); open(p,'w').write(s)
P
mkdir -p /root/w/arms; cd $D/tools/lib/audit/r24-07b2f13 && python3 make13.py > /dev/null && python3 -c "
import json; h=json.load(open('hb3.json')); json.dump(h,open('/root/w/arms/hb3.json','w')); h['BALL.way']={'one':True}; json.dump(h,open('/root/w/arms/shut.json','w'))"; ls /root/w/arms; grep -c G675 $D/js/core/ball.js
