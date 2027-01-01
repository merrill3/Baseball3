#!/bin/sh
# 7b2f34 (703): a new scratch copy after ../r24-07b2f33/copy33.sh. Levers, all off when left out (not a draw more).   sh copy34.sh /root/w/c33 /root/w/c34
# BALL.two.failP: chance that a force at second the PITCHER feeds in time gets no out there (under two outs): a fielder's choice, no relay (BALL.two.fail is first's to short's).
# BALL.two.lateP: seconds added to the relay's release after the pitcher's feed to second (after the turn and its floor).
# BALL.two.barC: seconds the CATCHER asks over the runner for a force at second, under two outs (absent: leadMargin or .12).
# The pitcher's bar is the old BALL.two.pick.at.P [middle, spread]. S34 shows a recorder, for the pitcher and the catcher with a force at second under two outs, thrown there or not: the ball there, the turn without its luck, the pivot's release, his throw's flight, the man at first's arrival, the batter's, the margin as seen, the margin at first, the cover man's arrival at second. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
for a,b in [
("        if (!PK || !o.force) return base0;\n","        if (fd.pos === 'C' && W.barC !== undefined && o.b === 2 && o.force) return W.barC;\n        if (!PK || !o.force) return base0;\n"),
("    if (B3.S31) B3.S31.push(choice.b, choice.margin);\n","""    if (B3.S31) B3.S31.push(choice.b, choice.margin);
    B3.S34 = null; const o34 = !twoOut && (fd.pos === 'P' || fd.pos === 'C') ? options.find((o) => o.b === 2 && o.force) : null;
    if (o34) {
      const k2 = base(2), k1 = base(1), cz = cover(D, 2, [fd.pos]), pz = cz.fd, td = dist(P0, k2), ux = P0[0] - k2[0], uy = P0[1] - k2[1], vx = k1[0] - k2[0], vy = k1[1] - k2[1];
      const bf = td * (1 + (ux * vx + uy * vy) / Math.max(1, len(ux, uy) * len(vx, vy))) / 2;
      B3.S34 = [o34.tBall, W.pivot + (W.back !== undefined ? W.back * bf : W.wide * Math.max(0, td - 40)), pz.release, throwTime(dist(k2, k1), pz.arm), cover(D, 1, [fd.pos, pz.pos]).t, tb, o34.seen, first.margin, cz.t];
    }
"""),
("    const noOut = !!(firstOut && W.fail && !twoOut && choice.b === 2 && choice.force && (F31 || fd.pos === '1B') && !carries(2) && g.rng.chance(W.fail));",
 "    const flat = fd.pos === 'P' ? W.failP : F31 || fd.pos === '1B' ? W.fail : 0;\n    const noOut = !!(firstOut && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) && g.rng.chance(flat));"),
("        const release = choice.tBall + Math.max(0.2, turn - piv.release);\n","        const release = choice.tBall + Math.max(0.2, turn - piv.release) + (fd.pos === 'P' && choice.b === 2 && W.lateP || 0);\n")]:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w').write(s)
P
grep -c 'failP\|lateP\|barC\|S34' $2/js/core/ball.js
