#!/bin/sh
# 7b2f26 (695): a new scratch copy after ../r24-07b2f24/copy24.sh. Two levers, both off when left out (not a draw more).   sh copy26.sh /root/w/c24 /root/w/c26
# BALL.misplay.four = { at: {1B 2B 3B SS}, ev, err }: the four infielders' own misplay, in place of at, ev, err (P and C keep theirs).
# BALL.nil: true: one more draw a ground ball, used for nothing (691's null pair).
# BALL.two.back: seconds a foot of the feed x (1 + cos A) / 2, A the angle at the bag between the feeder's ball and first; takes wide's place.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("const M = B.misplay, MY = M && fd.pos === 'P' && M.P ? M.P : M,","const M = B.misplay, F4 = M && M.four && M.four.at[fd.pos] !== undefined ? { at: M.four.at[fd.pos], ev: M.four.ev, err: M.four.err, time: M.time } : null, MY = F4 || (M && fd.pos === 'P' && M.P ? M.P : M),")
sub("MY.at * Math.exp(M.ev * (c.ev - 90) / 10)","MY.at * Math.exp((F4 ? F4.ev : M.ev) * (c.ev - 90) / 10)")
sub("    if (!M && g.rng.chance(E.ground","    B3.M26 = [fd.hands * (stop.dive ? E.hard : 1), stop.lost ? 1 : 0, lost, 0];\n    if (!M && g.rng.chance(E.ground")
sub("const turn = W.pivot + W.wide * Math.max(0, throwD - 40) +","const bk = base(choice.b), b1 = base(1), ax = P0[0] - bk[0], ay = P0[1] - bk[1], cx = b1[0] - bk[0], cy = b1[1] - bk[1], backFt = throwD * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;\n        const turn = W.pivot + (W.back !== undefined ? W.back * backFt : W.wide * Math.max(0, throwD - 40)) +")
sub("    B3.K666 = [3, stop.t, 0, 0, stop.dive ? 1 : 0];\n","    B3.K666 = [3, stop.t, 0, 0, stop.dive ? 1 : 0]; if (T().BALL.nil) g.rng.next();\n")
sub("lost, choice.b];","lost, choice.b]; B3.B26 = [backFt, piv.release];")
sub("else { bad = lost > 0","else { if (lost > 0 && clean > 0) B3.M26[3] = 1; bad = lost > 0")
open(p,'w').write(s)
P
grep -c 'F4\|M26\|B26\|W.back' $2/js/core/ball.js
