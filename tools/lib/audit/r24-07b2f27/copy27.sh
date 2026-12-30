#!/bin/sh
# 7b2f27 (696): after ../r24-07b2f26/copy26.sh: shows the recorder the race at second for every ball with a man on first, thrown there or not. No lever, no draw.   sh copy27.sh /root/w/c26 /root/w/c27
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="      options.push({ i: i, b: b, rn: rn, tBall: tBall,"; assert s.count(a)==1
s=s.replace(a,"      if (i === 0) B3.S27 = [T0, up, carries(2) ? up : ready(2), dist(P0, base(2)), carries(2) ? 0 : throwTime(dist(P0, base(2)), fd.arm), cover(D, 2, [fd.pos]).t, tBall, rn.s0, tGo(rn), runT(rn, 2), rn.run.speed, rn.going ? 1 : 0, carries(2) ? 1 : 0, ran, lost, fd.xfer, P0[0], P0[1], dist(fd.at, Q0), tb];\n"+a)
a="    B3.G675 = ["; assert s.count(a)==1; s=s.replace(a,"    B3.C27 = [choice.b, choice.margin, t1];\n"+a); open(p,'w').write(s)
P
grep -c 'S27\|C27' $2/js/core/ball.js
