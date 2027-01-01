#!/bin/sh
# 7b2f40 (709): a new scratch copy after ../r24-07b2f38b/copy38.sh. Levers, off when left out (not a draw more).   sh copy40.sh /root/w/c38 /root/w/c40
# BALL.two.own1, the first baseman with a man forced off first, under two outs; each word may be left out:
#   tag: having stepped on first himself, he may throw to second, where the runner must be tagged (seconds added to the ball's arrival; the force is gone). One turn's spread drawn, then the close play.
#   choose: true: of the plays whose first out passes, the one likelier to make two; if none passes, the larger margin.   bar: {at, feet, bag}: what he asks for second first, seconds, per 10 ft of the throw, per 10 ft from first (the spread of BALL.two.pick kept).
#   late: seconds added to the relay to first after HIS throw to second.
# S40 shows a recorder, levers or not. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
def put(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
put(sys.argv[1],[
("        return x ? x[0] + x[1]","        if (x && O1 && O1.bar && o.b === 2) return O1.bar.at + (O1.bar.feet || 0) * dist(P0, base(2)) / 10 + (O1.bar.bag || 0) * dist(P0, base(1)) / 10 + x[1] * g.rng.normal(0, 1);\n        return x ? x[0] + x[1]"),
("    let choice = first;\n    if (twoOut) {","""    let choice = first;
    const O1 = fd.pos === '1B' && forced[0] && !twoOut ? W.own1 || {} : null, sec = O1 && options.find((o) => o.i === 0 && o.force);
    let two1 = null, pA = 0, pB = 0; B3.S40 = null; // the throw to second after his own step on first: when he lets go, its flight, the man at second
    if (sec) {
      const k2 = base(2), k1 = base(1), cz = cover(D, 2, ['1B']), pv = cz.fd, c1 = cover(D, 1, ['1B', pv.pos]).t, d2 = dist(P0, k2), d12 = dist(k2, k1);
      const ax = P0[0] - k2[0], ay = P0[1] - k2[1], cx = k1[0] - k2[0], cy = k1[1] - k2[1], bf = d2 * (1 + (ax * cx + ay * cy) / Math.max(1, len(ax, ay) * len(cx, cy))) / 2;
      const trn = W.pivot + (W.back !== undefined ? W.back * bf : W.wide * Math.max(0, d2 - 40)), fl = throwTime(d12, pv.arm), av = E.adv ? E.adv * (E.advIn !== undefined ? E.advIn : 0.5) * pv.hands : 0, rt = runT(R[0], 2);
      if (carries(1)) two1 = { turn: W.pivot - fd.release, fl: throwTime(d12, fd.arm), cv: cz, rt: rt };
      const close = (m) => (m > -0.25 ? logistic(m / B.playSd) : 0);
      pA = logistic(sec.margin / B.playSd) * (1 - (W.fail || 0)) * (1 - av) * close(tb - Math.max(sec.tBall + Math.max(0.2, trn - pv.release) + (O1.late || 0) + fl, c1));
      pB = two1 && O1.tag !== undefined ? logistic(first.margin / B.playSd) * close(rt - Math.max(t1 + Math.max(0.2, two1.turn) + two1.fl, cz.t) - O1.tag) : 0;
      B3.S40 = [sec.margin, first.margin, carries(1) ? 1 : 0, carries(2) ? 1 : 0, tb, sec.tBall, trn - pv.release, fl, c1, av, t1, W.pivot - fd.release, throwTime(d12, fd.arm), cz.t, rt, dist(P0, k1), d2, E.throw * fd.hands * dist(P0, k1) / 100 * (stop.dive ? E.hard : 1), 0, 0, 0, 0];
    }
    if (twoOut) {"""),
("    if (B3.S31) B3.S31.push(choice.b, choice.margin);\n","""    if (sec && O1.choose) {
      if (choice === sec) { if (first.margin > 0 && pB > pA) choice = first; }
      else if (choice === first && first.margin <= 0 && sec.margin > first.margin) choice = sec;
    }
    if (B3.S40) B3.S40[18] = choice.b;
    if (B3.S31) B3.S31.push(choice.b, choice.margin);
"""),
("(fd.pos === 'P' && choice.b === 2 && W.lateP || 0);","(fd.pos === 'P' && choice.b === 2 && W.lateP || 0) + (O1 && choice.b === 2 && O1.late || 0);"),
("    let relay = null;\n    if (firstOut) {","    let relay = null, back1 = null;\n    if (firstOut) {"),
("      } else if (choice === first) {\n        batterTo = 0;\n      }\n","""      } else if (choice === first) {
        batterTo = 0;
        if (two1 && O1.tag !== undefined && g.outs + 1 < 3) { // the force is gone: a throw and a tag
          const rel = choice.tBall + Math.max(0.2, two1.turn + W.sd * spread(g)), at2 = Math.max(rel + two1.fl, two1.cv.t), tg = at2 + O1.tag;
          if (two1.rt > tg - 0.25) {
            back1 = { rel: rel, at: at2, t: tg, cv: two1.cv, out: !safeBy(g, tg - two1.rt) };
            if (back1.out) { outs++; outsList.push({ who: 0, b: 2, t: tg, by: two1.cv.fd.pos }); }
          }
          B3.S40[19] = back1 ? 1 : 0; B3.S40[20] = back1 && back1.out ? 1 : 0;
        }
      }
"""),
("      if (firstOut && choice.i === i) runners[i] = 0;\n    }\n","      if (firstOut && choice.i === i) runners[i] = 0;\n    }\n    if (back1 && back1.out) runners[0] = 0;\n"),
("    // Who makes each out (Session 38","""    if (back1) {
      S.event(back1.rel, 'throw', { pos: fd.pos, base: 2 });
      S.ballAt(back1.rel, base(1), 4);
      S.throwTo(back1.at, base(2));
      coverAt(S, back1.cv, 2, back1.at);
    }
    // Who makes each out (Session 38"""),
("base: o.b, by: byAt(o) });\n    for (let i = 2; i >= 0; i--) {\n      const rn = R[i];\n      if (!rn) continue;\n      const o = outsList.find((x) => x.who === i);\n      runTrack(S, rn, tGo(rn)","base: o.b, by: o.by || byAt(o) });\n    for (let i = 2; i >= 0; i--) {\n      const rn = R[i];\n      if (!rn) continue;\n      const o = outsList.find((x) => x.who === i);\n      runTrack(S, rn, tGo(rn)"),
("    if (code === '1B') S.event(tb, 'safe', { id: bt.id, base: 1 });\n    return result(code, bb, fd, false, batterTo, runners, ferr","""    if (code === '1B') S.event(tb, 'safe', { id: bt.id, base: 1 });
    // The tag as the third out isn't a force: a man who scored before it counts.
    if (back1 && back1.out && g.outs + outs >= 3) return result(code, bb, fd, false, batterTo, runners, { runsCount: [1, 2].every((i) => !R[i] || runners[i] !== 4 || runT(R[i], 4) < back1.t) });
    return result(code, bb, fd, false, batterTo, runners, ferr"""),
])
P
grep -c 'O1\|S40\|back1' $2/js/core/ball.js
