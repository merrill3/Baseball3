#!/bin/sh
# 7b2e: 7b2c's copy of the engine, with the bat's direction as the rule in play reads it (steer's slopes, not dir's: see check1.py) and the rule's own insides.   rec.sh COPY
set -e; C=$1; cd "$(dirname "$0")"; sh ../r24-07b2c/rec.sh $C; mkdir -p $C/tools/lib/audit/r24-07b2e; cp rec.js $C/tools/lib/audit/r24-07b2e/
python3 - $C/js/core/pitch.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r("{ ad: S.dir.per * (front - S.dir.at) + S.dir.foot * inside + S.dir.mean,","{ ad: (S.steer || S.dir).per * (front - S.dir.at) + (S.steer || S.dir).foot * inside + (S.steer || S.dir).mean, lean: S.pathPull * (hitter.swingPath || 0), wild: hitter.sprayNoise / T().BAT.sprayNoise, dv: dv, tm: tm,",2)
r("    // That is where it is picked up or comes down;","    B3.st = [mid, y, p, b.wild * Math.exp(C.sd + C.lost * b.lost + C.turned * q / (1 + q))];\n    // That is where it is picked up or comes down;")
open(p,'w').write(s)
P
