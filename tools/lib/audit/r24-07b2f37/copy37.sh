#!/bin/sh
# 7b2f37 (706): a new scratch copy after ../r24-07b2f36/copy36.sh. Levers, off when left out (not a draw more).   sh copy37.sh /root/w/c36 /root/w/c37
# BALL.two.near.two: true: second and short, ball inside 22 ft of second, a force there, under two outs: when the out at second passes his bar both ways (carried and fed), he takes the way whose relay he believes reaches first sooner (each turn without its luck; a tie: the sooner at second). Passing one way only, or with two outs: the sooner at second, as before. So whether he goes is not touched.
# BALL.two.own {"2B": s, "SS": s}: seconds from touching second himself to letting the relay go (less his own release, with the turn's luck BALL.two.sd and its floor of .2 s), in place of the pivot's turn. Those balls only.
# S37 shows a recorder, lever or not: the arrival carried, fed; the runner's time, as he sees it; his bar; feet turned back; then carried and fed: release, throw to first, the cover man there, the chance the relay goes astray; the batter's time; the feed's wild chance; carried or not. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
p=sys.argv[1]; s=open(p).read()
for a,b in [
("    const KN = F31 && !twoOut ? W.know : undefined, avgRun = T().RUN.speed;\n","""    const KN = F31 && !twoOut ? W.know : undefined, avgRun = T().RUN.speed;
    const OWN = near && W.own ? W.own[fd.pos] : undefined; B3.S37 = null;
    if (near) {
      const k2 = base(2), k1 = base(1), d2 = dist(P0, k2), rn = R[0], pz = cover(D, 2, [fd.pos]), pv = pz.fd, d21 = dist(k2, k1);
      const ax = P0[0] - k2[0], ay = P0[1] - k2[1], cx = k1[0] - k2[0], cy = k1[1] - k2[1], bf = d2 * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;
      const tC = up + runTime(dist(Q0, k2), fd.speed, NR ? (NR.keep || 0) * v36 : 0), tF = Math.max(ready(2) + throwTime(d2, fd.arm), pz.t), rt = runT(rn, 2);
      const see = KN === undefined ? rt : arrive({ from: rn.from, run: { speed: avgRun + KN * (rn.run.speed - avgRun) } }, 2, tGo(rn), rn.s0, rn.v0);
      const ask = W.bar ? W.bar.at + (W.bar.feet || 0) * d2 / 10 : 0, trn = W.pivot + (W.back !== undefined ? W.back * bf : 0);
      const c1 = cover(D, 1, [fd.pos]).t, f1 = cover(D, 1, [fd.pos, pv.pos]).t, fC = throwTime(d21, fd.arm), fF = throwTime(d21, pv.arm);
      const rC = Math.max(tC + Math.max(0.2, (OWN === undefined ? trn : OWN) - fd.release) + fC, c1), rF = Math.max(tF + Math.max(0.2, trn - pv.release) + fF, f1);
      if (NR && NR.two && !twoOut && see - tC > ask && see - tF > ask) fed36 = rF < rC || (rF === rC && tF < tC);
      if (B3.S36) B3.S36[8] = fed36 ? 1 : 0;
      const av = E.adv ? E.adv * (E.advIn !== undefined ? E.advIn : 0.5) : 0;
      B3.S37 = [tC, tF, rt, see, ask, bf, fd.release, fC, c1, av * fd.hands, pv.release, fF, f1, av * pv.hands, tb, E.throw * fd.hands * d2 / 100 * (stop.dive ? E.hard : 1), fed36 ? 0 : 1];
    }
"""),
("        const turn = W.pivot + (W.back !== undefined ? W.back * backFt : W.wide * Math.max(0, throwD - 40)) + W.sd * spread(g);\n",
 "        const turn = (OWN !== undefined && choice.b === 2 && carries(2) ? OWN : W.pivot + (W.back !== undefined ? W.back * backFt : W.wide * Math.max(0, throwD - 40))) + W.sd * spread(g);\n")]:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
open(p,'w').write(s)
P
grep -c 'OWN\|S37' $2/js/core/ball.js
