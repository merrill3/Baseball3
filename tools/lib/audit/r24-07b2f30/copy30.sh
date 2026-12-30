#!/bin/sh
# 7b2f30 (699): a new scratch copy after ../r24-07b2f29/copy29.sh. One lever, off when left out (not a draw more).   sh copy30.sh /root/w/c29 /root/w/c30
# BALL.misplay.P.airLost: seconds added to what a ball the pitcher knocks down in the air by BALL.misplay.P.air already costs him (one exponential draw, mean P.time). Not on BALL.quick's knocked-down ball, nor on a ball lost after a bounce.
# A30 shows a recorder that ball's clock before the wild throw's draw: seconds lost, batter to first, his throw's arrival at first if somebody is there, when first is covered, the base he chose, its margin, his margin at first had he held it, P(hold) unused. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("g.rng.chance(AIR)) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true });",
    "g.rng.chance(AIR)) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true, air: true });")
sub("    B3.M26 = [fd.hands","    if (stop.air && M && M.P && M.P.airLost) lost += M.P.airLost;\n    B3.M26 = [fd.hands")
sub("    B3.L15 = [lost, clean];\n","    B3.L15 = [lost, clean];\n    B3.A30 = stop.air ? [lost, tb, carries(1) ? t1 : ready(1) - hurry + throwTime(dist(P0, base(1)), fd.arm), carries(1) ? 0 : cover(D, 1, [fd.pos]).t, choice.b, choice.margin, clean, 1] : null;\n")
open(p,'w').write(s)
P
grep -c 'stop.air' $2/js/core/ball.js
