#!/bin/sh
# 7b2f49 (718): a new scratch copy after ../r24-07b2f47/copy47.sh; ball.js only. Levers off when absent, no draw more or moved.   sh copy49.sh /root/w/c47 /root/w/c49
# ERR.far {at, pow}: a throw's chance of going wild at x (ft/100)^pow; or {q, floor}: floor + the share of a normal spread of q x ft/100 past 1. ERR.throwBy {pos: x}. ERR.throwIn {ft, by}: the pitcher under ft from home. BALL.misplay.P.err {at, v}: logistic in exit speed.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("  function groundBall(g, c, path, D, off, S, stop) {","""  function normTail(z) { // the two-sided share of a normal spread past z (Abramowitz and Stegun 7.1.26)
    const x = z / Math.SQRT2, t = 1 / (1 + 0.3275911 * x);
    return t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429)))) * Math.exp(-x * x);
  }
  function wildAt(E, fd, P0, d, hard) { // the chance a throw of d feet goes wild
    const F = E.far; let p = F ? (F.pow !== undefined ? F.at * Math.pow(d / 100, F.pow) : F.floor + normTail(1 / Math.max(1e-6, F.q * d / 100))) * fd.hands : E.throw * fd.hands * d / 100;
    if (E.throwBy && E.throwBy[fd.pos] !== undefined) p *= E.throwBy[fd.pos];
    if (E.throwIn && fd.pos === 'P' && Math.hypot(P0[0], P0[1]) < E.throwIn.ft) p *= E.throwIn.by;
    return p * hard;
  }
  function groundBall(g, c, path, D, off, S, stop) {""")
H="(stop.dive ? E.hard : 1)"
r("E.throw * fd.hands * d2 / 100 * "+H,"wildAt(E, fd, P0, d2, "+H+")")
r("E.throw * fd.hands * dist(P0, k1) / 100 * "+H,"wildAt(E, fd, P0, dist(P0, k1), "+H+")")
r("E.throw * fd.hands * throwD / 100 * "+H,"wildAt(E, fd, P0, throwD, "+H+")")
r("g.rng.chance(MY.err === undefined ? M.err : MY.err)","g.rng.chance(MY.err === undefined ? M.err : typeof MY.err === 'object' ? 1 / (1 + Math.exp(-(MY.err.at + MY.err.v * (c.ev - 90) / 10))) : MY.err)")
open(p,'w').write(s)
P
grep -c "wildAt(E" $2/js/core/ball.js
