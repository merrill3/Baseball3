#!/bin/sh
# 7b2f15 (677): a new scratch copy with the misplay that costs time. After ../r24-07b2f13/copy13.sh and ../r24-07b2f14/copy14.sh on /root/w/c651 (which also write /root/w/arms/hb3.json and shut.json).   sh copy15.sh /root/w/c651 /root/w/c15
# BALL.misplay = { at, ev, time, err }: at, the chance of a misplay on a ball off the bat at 90 mph; ev, its slope (e to the ev for each 10 mph); time, the mean seconds lost (exponential); err, the scorer's share of errors among misplays that cost an out. Times the man's Hands and ERR.hard on a dive, as the fumble was.
# After a misplay he throws as fast as he can whoever runs: the infield's hurry for the runner (BALL.adapt) is left out (keep: true keeps it, a switch to read what that does).
# With the lever: no fumble (ERR.ground), no ball knocked down for a sure hit (BALL.quick's; the balls that get by the glove stay). Lever left out: the game as it was, not a draw more.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
H=$(cd "$(dirname "$0")" && pwd); D=$2; rm -rf $D; cp -r $1 $D; rm -rf $D/tools/lib/audit/r24-07b2f15; cp -r $H $D/tools/lib/audit/; python3 - $D/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
sub("        if (missed === 1 && p > 0.5) return knocked(","        if (missed === 1 && p > 0.5 && B.misplay) return groundBall(g, contact, path, D, off, S, { fd: best.fd, t: bp[0], p: [bp[1], bp[2]], k: best.k, dive: false, lost: true });\n        if (missed === 1 && p > 0.5) return knocked(")
sub("      if (missed === 1) return knocked(","      if (missed === 1 && !B.misplay) return knocked(")
sub("    if (g.rng.chance(E.ground * fd.hands * (stop.dive ? E.hard : 1))) {","""    const M = B.misplay; let lost = 0;
    if (M && (stop.lost || g.rng.chance(Math.min(0.9, M.at * Math.exp(M.ev * (c.ev - 90) / 10) * fd.hands * (stop.dive ? E.hard : 1))))) lost = -M.time * Math.log(1 - g.rng.next());
    if (!M && g.rng.chance(E.ground * fd.hands * (stop.dive ? E.hard : 1))) {""")
sub("    const up = T0 + (stop.dive ? B.diveLoss : 0);","    let up = T0 + (stop.dive ? B.diveLoss : 0) + lost;")
sub("    const hurry = B.adapt * (avgT - tb);","    let hurry = B.adapt * (avgT - tb); const hurry0 = hurry;")
sub("(stop.dive ? B.diveLoss : 0) + lost;","(stop.dive ? B.diveLoss : 0) + lost; if (lost && !M.keep) hurry = 0;")
sub("    // A wild throw: the out isn't made and everyone moves up.\n","""    let clean = 0; if (lost) { const h = hurry; up -= lost; hurry = hurry0; clean = tb - ballAt(1); up += lost; hurry = h; } // his margin at first had he held it
    B3.L15 = [lost, clean];
    // A wild throw: the out isn't made and everyone moves up.
""")
sub("    let code;\n    const runnerOut","    let code, bad = false;\n    const runnerOut")
sub("    else code = '1B';\n    // The third out","    else { bad = lost > 0 && clean > 0 && g.rng.chance(M.err); code = bad ? 'E' : '1B'; if (bad) S.event(T0, 'error', { pos: fd.pos }); }\n    // The third out")
sub("fo = forcedOn(g);\n","fo = forcedOn(g); B3.C15 = arrive(bt, 1, boxTime(bt.run.speed, bt.bats), 0, 0); B3.L15 = null;\n")
open(p,'w').write(s)
P
grep -c misplay $D/js/core/ball.js
