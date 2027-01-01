#!/bin/sh
# 7b2f44 (713): a new scratch copy after ../r24-07b2f40/copy40.sh. Levers, off when left out (not a draw more).   sh copy44.sh /root/w/c40 /root/w/c44
# BALL.off; each word may be left out:
#   split: {ft: [..], t: [..], v: [..], at}: seconds from a stand to each distance at sprint speed `at`, and what one ft/s more adds (backTime, every caller, after he stops his walk).
#   race: true: every runner races a ball under 25 degrees caught by the pitcher or an infielder.
#   after, sure, sd: a runner not going starts back `after` s past the catch (give or take sd), or `sure` s after contact if sooner. Left out: BALL.freeze.
#   look: a going runner brakes `look` s after contact (or `after` past the catch, if sooner), at `brake` ft/s each second, then runs back from a stand.
# S44 shows a recorder, levers or not: each runner's race as it stood at the catch. Draws nothing.
case "$(realpath -m $2)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
set -e; rm -rf $2; cp -r $1 $2; python3 - $2/js/core/ball.js <<'P'
import sys
def put(p,L):
    s=open(p).read()
    for a,b in L: assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    open(p,'w').write(s)
put(sys.argv[1],[
("  // Seconds for a runner s feet off his bag (moving","""  // Seconds from a stand to d feet, from the measured splits (BALL.off.split).
  function splitTime(X, d, v) {
    const F = X.ft, n = F.length; let k = 1;
    while (k < n - 1 && F[k] < d) k++;
    const u = (d - F[k - 1]) / (F[k] - F[k - 1]), at = (j) => X.t[j] + X.v[j] * (v - X.at);
    return Math.max(0, at(k - 1) + u * (at(k) - at(k - 1)));
  }

  // Seconds for a runner s feet off his bag (moving"""),
("    if (d <= 0.5) return dr.t;\n","    if (d <= 0.5) return dr.t;\n    const X = T().BALL.off && T().BALL.off.split;\n    if (X) return dr.t + splitTime(X, d, rn.run.speed);\n"),
("    let free = { t: tc, at: at, pos: fd.pos };","""    const F = B.off || null, race = !!(F && F.race && c.la < 25 && !OUTF[fd.pos]);
    B3.S44 = [0, 1, 2].map((i) => {
      const rn = off.runners[i]; if (!rn) return null;
      const k = base(i + 1), th = D[fd.pos], cv = cover(D, i + 1, [fd.pos]);
      return [rn.going ? 1 : 0, rn.s0, rn.v0, rn.run.speed, rn.run.read, Math.max(tc + th.xfer + throwTime(dist(at, k), th.arm), cv.t), tc + 0.1 + runTime(Math.max(0, dist(at, k) - 2), th.speed, 0)];
    });
    let free = { t: tc, at: at, pos: fd.pos };"""),
("      const froze = !rn.going && bb === 'line' && !OUTF[fd.pos];","      const froze = !rn.going && (race || bb === 'line' && !OUTF[fd.pos]);"),
("      const tOff = froze ? Math.min(tc,","""      const late = froze && F && F.after !== undefined, eyes = rn.going && F && F.look !== undefined;
      const tOff = late ? Math.max(0.15, Math.min(F.sure !== undefined ? F.sure : Infinity, tc + F.after + (F.sd ? F.sd * spread(g) : 0))) : eyes ? Math.min(F.look, tc + (F.after || 0)) : froze ? Math.min(tc,"""),
("      const sAt = froze ? rn.s0 : Math.min(","      const slow = eyes ? rn.run.speed / F.brake : 0; // seconds to stop from full speed\n      const sAt = froze ? rn.s0 : eyes ? Math.min(rn.s0 + rn.run.speed * (Math.max(0, tOff) + slow / 2), 88) : Math.min("),
("backTime(rn, sAt, rn.v0) : tc + 0.3 + runTime(sAt, rn.run.speed, 0);\n      back[i] = tBack;","backTime(rn, sAt, rn.v0) : eyes ? tOff + slow + backTime(rn, sAt, 0) : tc + 0.3 + runTime(sAt, rn.run.speed, 0);\n      const turnAt = eyes ? tOff + slow : tOff + 0.3; // when he is headed back (the picture)\n      back[i] = late || eyes ? Math.max(tc, tBack) : tBack;"),
("      S.put(tr.path, tOff, pathPt(rn.from, sAt));\n      if (outs < 3) {","      if (!late && !eyes) S.put(tr.path, tOff, pathPt(rn.from, sAt));\n      if (outs < 3) {"),
("runDist(tBall + B.tag - tOff - 0.3, rn.run.speed, 0));\n          S.put(tr.path, tOff + 0.3, pathPt(rn.from, sAt));","runDist(tBall + B.tag - turnAt, rn.run.speed, 0));\n          if (!(late || eyes) || turnAt < tBall + B.tag) S.put(tr.path, turnAt, pathPt(rn.from, sAt));"),
("      S.put(tr.path, tOff + 0.3, pathPt(rn.from, sAt));\n      S.put(tr.path, tBack, base(rn.from));","      S.put(tr.path, late ? Math.min(turnAt, tBack) : turnAt, pathPt(rn.from, sAt));\n      S.put(tr.path, tBack, base(rn.from));"),
])
P
grep -c 'splitTime\|S44\|eyes\|late ' $2/js/core/ball.js
