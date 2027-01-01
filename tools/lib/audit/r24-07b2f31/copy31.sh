#!/bin/sh
# 7b2f31 (700): a new scratch copy after ../r24-07b2f30/copy30.sh. Two levers, both off when left out (not a draw more).   sh copy31.sh /root/w/c30 /root/w/c31
# BALL.two.bar = { at, feet?, away?, sd? }: seconds second, third and short ask for a force at second, in place of .12: at + feet x the throw's feet / 10 + away x his speed away from second (ft/s, never under 0) + sd x one normal draw (none when sd is left out).
# BALL.two.fail: the chance a play to second by first, second, third or short gets no out there, under two outs, on a fed ball only (not one he carries to the bag himself), after the race says out (one draw). No relay; the batter reaches on a fielder's choice with no out (play.noOut lets game.js take it), not a hit.
# S31 shows a recorder the race at second for every ball with a man on first (copy27.sh's 20), then his feet run, his speed away from second, and after the play: the base chosen, its margin, the flat failure. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js $2/js/core/game.js <<'P'
import sys
def edit(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
edit(sys.argv[1],[
("    const options = [];\n    for (let i = 2; i >= 0; i--) {\n      const rn = R[i];\n      if (!rn || plan[i] !== i + 2) continue;",
"""    const F31 = fd.pos === '2B' || fd.pos === '3B' || fd.pos === 'SS';
    const rx = Q0[0] - fd.at[0], ry = Q0[1] - fd.at[1], rd = len(rx, ry), bx = P0[0] - base(2)[0], by2 = P0[1] - base(2)[1]; // his run; the line from second out to him
    const away = rd < 0.5 || T0 - reachT(fd, P0) >= 0.1 ? 0 : Math.max(0, Math.min(fd.speed, Math.sqrt(2 * B.accel * rd)) * (rx * bx + ry * by2) / (rd * Math.max(1, len(bx, by2))));
    B3.S31 = null;
    const options = [];
    for (let i = 2; i >= 0; i--) {
      const rn = R[i];
      if (!rn || plan[i] !== i + 2) continue;"""),
("      options.push({ i: i, b: b, rn: rn, tBall: tBall,",
"""      if (i === 0) B3.S31 = [T0, up, carries(2) ? up : ready(2), dist(P0, base(2)), carries(2) ? 0 : throwTime(dist(P0, base(2)), fd.arm), cover(D, 2, [fd.pos]).t, tBall, rn.s0, tGo(rn), runT(rn, 2), rn.run.speed, rn.going ? 1 : 0, carries(2) ? 1 : 0, ran, lost, fd.xfer, P0[0], P0[1], rd, tb, away, forced[0] ? 1 : 0];
      options.push({ i: i, b: b, rn: rn, tBall: tBall,"""),
("        if (!PK || !o.force) return base0;\n",
"""        const BR = W.bar;
        if (BR && o.b === 2 && o.force && F31) return BR.at + (BR.feet || 0) * dist(P0, base(2)) / 10 + (BR.away || 0) * away + (BR.sd ? BR.sd * g.rng.normal(0, 1) : 0);
        if (!PK || !o.force) return base0;
"""),
("    const firstOut = !safeBy(g, -choice.margin);\n",
"""    let firstOut = !safeBy(g, -choice.margin);
    const noOut = !!(firstOut && W.fail && !twoOut && choice.b === 2 && choice.force && (F31 || fd.pos === '1B') && !carries(2) && g.rng.chance(W.fail)); // nothing came of it at the bag
    if (noOut) firstOut = false;
    if (B3.S31) B3.S31.push(noOut ? 1 : 0);
"""),
("    B3.G675 = [","    if (B3.S31) B3.S31.push(choice.b, choice.margin);\n    B3.G675 = ["),
("    else if (runnerOut) code = 'FC';\n","    else if (runnerOut || noOut) code = 'FC';\n"),
("rerr ? { err: rerr } : {});\n  }\n\n","rerr ? { err: rerr } : noOut ? { noOut: true } : {});\n  }\n\n"),
])
edit(sys.argv[2],[("(!reached || outs < 1)) fail('a fielder","(!reached || (outs < 1 && !play.noOut))) fail('a fielder")])
P
grep -c 'noOut\|S31' $2/js/core/ball.js
