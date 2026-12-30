#!/bin/sh
# 7b2f24 (693): a scratch copy that shows the recorder the double play's legs. No lever, no draw.   sh copy24.sh /root/w/c20 /root/w/c24
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read(); a="relay = { t: t1b, release: release, piv: piv, cv1: cv1 };"
assert s.count(a)==1; s=s.replace(a,a+" B3.R24 = [T0, up, carries(choice.b) ? 1 : 0, carries(choice.b) ? up : ready(choice.b), throwD, cover(D, choice.b, [fd.pos]).t, choice.tBall, release, throwTime(dist(base(choice.b), base(1)), piv.arm), cv1.t, t1b, tb, bt.late || 0, turn - piv.release, len(P0[0], P0[1]), fd.xfer, ran, lost, choice.b];")
open(p,'w').write(s)
P
grep -c 'B3.R24' $2/js/core/ball.js
