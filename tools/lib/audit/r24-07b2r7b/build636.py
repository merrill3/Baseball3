# 7b2r7b: the runner behind the lead tags up, on a scratch copy (copy75.sh, then r24-07b2q/build98.py, r24-07b2r6/build632.py).   python3 -I build636.py COPY
#   BALL.clock.trail, absent: the game as it is, no draw moved.  { on: 'stop' } the throw is for the lead: he stays.  { on: 'turn' } he has until the ball has come to the lead's base and been sent on to his.
#   { on: 'cut', at: FEET } as 'turn', but it may also be cut that many feet short of the lead's base, by the infielder on that side, and sent on from there (part 4 only).
#   B3.hook636 hands out each tag-up's race. Nothing is drawn for it.
import sys; p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put("    return { rn: rn, run: run, free: free, fd: fd, leave:","    return { D: D, rn: rn, run: run, free: free, fd: fd, leave:")
put("  function tagup(g, play, from) {\n","""  // 7b2r7b. NOTHROW: a hit's own rule (hit(): m < 0.4), the most seconds to spare a throw is made at.
  const NOTHROW = 0.4;
  // When the ball, held at base b0 by `by` from t0 (the tag made there), is at base b, sent on: caughtBall's own way.
  function sentOn(D, t0, b0, by, b, busy, seen) {
    const th = D[by], cv = cover(D, b, busy.concat(by)), rel = t0 + th.xfer;
    return { rel: rel, cv: cv, by: by, from: base(b0), t: Math.max(rel + throwTime(dist(base(b0), base(b)), seen ? th.armSeen : th.arm), cv.t) };
  }
  // The same for a throw toward base b0 cut `at` feet short of it: the infielder on that side has it there and throws to b (a step, if b is his own bag).
  function cutAt(L, b0, b, at, seen) {
    const from = L.free.at, d = dist(from, base(b0)); if (d <= at) return Infinity;
    const p = lerp(from, base(b0), (d - at) / d), who = b0 === 4 && p[0] >= 0 ? '1B' : b0 === 4 ? '3B' : 'SS', th = L.D[who];
    return Math.max(L.tRel + throwTime(d - at, seen ? L.fd.armSeen : L.fd.arm) + th.xfer + throwTime(dist(p, base(b)), seen ? th.armSeen : th.arm), cover(L.D, b, [L.fd.pos, who]).t);
  }
  // Who goes behind the lead, front to back: [{ from, t (his race as it is), est, ask }].
  function trailGoers(g, play, lead, TR) {
    const B = T().BALL, K = B.clock, L = tagTimes(g, play, lead, true), forLead = L.tBall + B.tag - L.tRun < NOTHROW, out = [];
    for (let f = lead - 1; f >= 1; f--) {
      if (!g.bases[f - 1] || play.runners[f - 1] !== f) continue;
      const t = tagTimes(g, play, f, true), busy = [play.meta.fielder, t.free.pos]; let ball = t.tBall;
      if (forLead) {
        if (TR.on === 'stop') break;
        ball = sentOn(L.D, L.tBall + B.tag, lead + 1, L.cv.fd.pos, f + 1, busy, true).t;
        if (TR.on === 'cut') ball = Math.min(ball, cutAt(L, lead + 1, f + 1, TR.at, true));
      } else if (out.length) { // the man ahead of him goes too: the throw is at the closer play
        const a = out[0]; if (a.seen.tBall - a.seen.tRun < t.tBall - t.tRun) ball = sentOn(L.D, a.seen.tBall + B.tag, a.from + 1, a.seen.cv.fd.pos, f + 1, busy, true).t;
      }
      const q = f === 1 ? { ask: clockAsk(2, g.outs + 1, K.sure), sd: clockErr(t.run, K.sure) } : tagupAsk(g, f, t.run);
      const est = ball + B.tag - t.tRun + g.rng.normal(0, q.sd), r = { from: f, seen: t, est: est, ask: q.ask, t: tagTimes(g, play, f), go: est >= q.ask };
      if (B3.hook636) B3.hook636(r);
      if (!r.go) break;
      out.push(r);
    }
    return out;
  }

  function tagup(g, play, from) {
    const TR = T().BALL.clock && T().BALL.clock.trail, back = TR ? trailGoers(g, play, from, TR) : []; play.trail = null;
""")
put("    const safe = safeBy(g, tBall + B.tag - tRun);\n    // The script:","""    const past = back.length > 0 && ball + B.tag - tRun >= NOTHROW; // too much to spare: the throw goes behind him
    const safe = past || safeBy(g, tBall + B.tag - tRun);
    const dest = [null, null, null], more = []; let lastOut = null, outsNow = g.outs + 1 + (safe ? 0 : 1);
    if (B3.hook636) B3.hook636({ lead: from, m: ball + B.tag - tRun, past: past, safe: safe });
    if (back.length && outsNow < 3) {
      const by = (l) => l.reduce((a, b) => (b.m < a.m ? b : a)), busy = [play.meta.fielder, free.pos]; let left = back.slice(), at0 = null;
      for (const r of back) dest[r.from - 1] = r.from + 1;
      const race = (r) => { const ok = safeBy(g, r.m); if (!ok) { dest[r.from - 1] = 0; outsNow++; lastOut = r.b.t + B.tag; } more.push({ r: r, ok: ok }); left = left.filter((x) => x !== r); at0 = { t: r.b.t + B.tag, b: r.from + 1, by: r.b.cv.fd.pos }; if (B3.hook636) B3.hook636({ at: r.from, m: r.m, first: more.length === 1 && past, ok: ok }); };
      if (past) { for (const r of left) { r.b = { t: r.t.tBall, rel: r.t.tRel, cv: r.t.cv, by: r.t.fd.pos, from: r.t.free.at }; r.m = r.b.t + B.tag - r.t.tRun; } race(by(left)); }
      else at0 = { t: tBall + B.tag, b: from + 1, by: cv.fd.pos };
      if (left.length && outsNow < 3) { // sent on, for a close play only
        const D = tagTimes(g, play, from).D; for (const r of left) { r.b = sentOn(D, at0.t, at0.b, at0.by, r.from + 1, busy, false); r.m = r.b.t + B.tag - r.t.tRun; }
        const c = by(left); if (c.m < NOTHROW) race(c);
      }
      if (outsNow === 3) play.runsCount = from === 3 && safe && tRun < lastOut;
      play.trail = dest;
    }
    // The script:""")
put("      push(S.ball, tRel, free.at, 6);\n      push(S.ball, tBall, base(from + 1), 4);\n      const ft = S.fielders[cv.fd.pos];\n      push(ft, cv.t, base(from + 1));\n      push(ft, tBall + B.tag, base(from + 1));\n      S.events.push({ t: r2(tRel), e: 'throw', pos: fd.pos, base: from + 1 });","""      if (!past) {
      push(S.ball, tRel, free.at, 6);
      push(S.ball, tBall, base(from + 1), 4);
      const ft = S.fielders[cv.fd.pos];
      push(ft, cv.t, base(from + 1));
      push(ft, tBall + B.tag, base(from + 1));
      S.events.push({ t: r2(tRel), e: 'throw', pos: fd.pos, base: from + 1 });
      }
      for (const x of more) { const r = x.r, b = r.from + 1; // rough: the throws and the outs behind the lead, for the putouts
        S.events.push({ t: r2(r.b.rel), e: 'throw', pos: r.b.by, base: b }); push(S.ball, r.b.rel, r.b.from, 5); push(S.ball, r.b.t, base(b), 4);
        S.events.push(x.ok ? { t: r2(r.t.tRun), e: 'safe', id: r.t.rn.id, base: b } : { t: r2(r.b.t + B.tag), e: 'out', id: r.t.rn.id, base: b, by: r.b.cv.fd.pos }); }""")
open(p,'w').write(s)
p=sys.argv[1]+'/js/core/game.js'; s=open(p).read()
put("      dest[tag.from] = tag.ok ? tag.from + 2 : 0;\n","      dest[tag.from] = tag.ok ? tag.from + 2 : 0;\n      if (play.trail) play.trail.forEach((d, i) => { if (d !== null) dest[i] = d; });\n")
open(p,'w').write(s)
