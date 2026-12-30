#!/bin/sh
# 7b2f29 (698): a new scratch copy after ../r24-07b2f26/copy26.sh. Two levers, both off when left out (not a draw more).   sh copy29.sh /root/w/c26 /root/w/c29
# BALL.misplay.P.by = { at, v, h, x }: the pitcher's own level, at x exp(v (exit speed - 90) / 10 + h X), in place of at, ev and slow. X by x: 'la' launch / 10, 'up' the ball's height in feet at his stop, 'fly' 1 before any bounce, 'fall' the degrees it is coming down (up: under 0) / 10.
# BALL.misplay.P.air: the chance that a ball launched under 10 that he would catch in the air is knocked down instead (he lost time on it, as BALL.quick's own knocked-down ball).
# H29 shows a recorder the ball at his stop; draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("    if (M && (stop.lost || g.rng.chance(Math.min(0.9, (SL !== undefined",
"""    const kp = Math.max(1, stop.k), pa = path.pts[kp - 1], pb = path.pts[kp], hz = Math.hypot(pb[1] - pa[1], pb[2] - pa[2]), X9 = { la: c.la / 10, up: pb[3], fly: path.land && path.land.t < stop.t - 1e-9 ? 0 : 1, fall: Math.atan2(pa[3] - pb[3], Math.max(1e-6, hz)) * 18 / Math.PI };
    const BY = M && fd.pos === 'P' && M.P && M.P.by; B3.H29 = [X9.up, X9.fly, X9.fall, hz / Math.max(1e-6, pb[0] - pa[0]) / MPH];
    if (M && (stop.lost || g.rng.chance(Math.min(0.9, (BY ? BY.at * Math.exp(BY.v * (c.ev - 90) / 10 + BY.h * X9[BY.x]) : SL !== undefined""")
sub("if (missed !== 2 && g.rng.chance(p)) return caughtBall(g, contact, path, D, off, S, best);",
"""if (missed !== 2 && g.rng.chance(p)) {
          const AIR = B.misplay && B.misplay.P && B.misplay.P.air;
          if (AIR && best.fd.pos === 'P' && contact.la < 10 && inFair(bp[1], bp[2]) && g.rng.chance(AIR)) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true });
          return caughtBall(g, contact, path, D, off, S, best);
        }""")
open(p,'w').write(s)
P
grep -c 'BY\b\|AIR\b\|H29' $2/js/core/ball.js
