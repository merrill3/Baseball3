#!/bin/sh
# 7b2f12 (666): 664's scratch copy (past.sh, then r24-07b2f11/copy.sh, first) also tells how each play was decided. Scratch copies only; draws nothing.   sh copy12.sh COPY
f=$1/js/core/ball.js; case "$(realpath $f)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
grep -q B3.K666 $f || python3 - $f <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,a+'\n'+b)
sub("  function playOut(g, contact, D, off, path, S) {","""    B3.K666 = [0, 0, 0, 0, 0]; { const bt = off.batter, B = T().BALL, tb = arrive(bt, 1, bt.box, 0, 0), av = arrive({ from: 0, run: { speed: T().RUN.speed } }, 1, boxTime(T().RUN.speed, bt.bats) + (bt.late || 0), 0, 0), fo = forcedOn(g);
      B3.T666 = [tb, B.adapt * (av - tb), cover(D, 1, []).t, cover(D, 1, ['1B']).t].concat([0, 1, 2].map((i) => { const rn = off.runners[i]; return rn && fo[i] ? arrive(rn, i + 2, rn.going ? 0 : rn.run.read, rn.s0, rn.v0) : -1; })); }""")
sub("  function knocked(g, c, D, off, S, path, fd, k) {","    B3.K666 = [1, path.pts[k][0], 0, 0, 0];")
sub("  function groundBall(g, c, path, D, off, S, stop) {","    B3.K666 = [3, stop.t, 0, 0, stop.dive ? 1 : 0];")
a="    const runners = [null, null, null];\n    let outs = 0, batterTo = 1, outAt = null;"
assert s.count(a)==1; s=s.replace(a,a+"\n    B3.K666 = [2, T0, choice.b, choice.margin, stop.dive ? 1 : 0];")
sub("  function hit(g, c, path, D, off, S, got, inAir, airMargin) {","    B3.K666 = [4, got.t, 0, 0, 0];")
sub("  function caughtBall(g, c, path, D, off, S, best) {","    B3.K666 = [5, 0, 0, 0, 0];")
open(p,'w').write(s)
P
grep -c 666 $f
