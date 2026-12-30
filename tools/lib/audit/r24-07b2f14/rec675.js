// 7b2f14 (675): with the levers (tweak.js), one row of N floats to OUT for every fair ball in play under 9.5 degrees that isn't a bunt, the two high parks out. Draws nothing. Needs a scratch copy: copy13.sh, then copy14.sh.
// 0 ev, 1 la, 2 code (x GO FO LO PO DP FC E 1B 2B 3B HR), 3 who had it (P 0 .. RF 8), 4 bases, 5 outs, 6 batter's ft/s, 7 lefty, 8 the first man it got by (-1 none), 9 how decided (K666: 1 knocked down, 2 a play made, 3 fumble or wild throw, 4 past the stop, 5 caught),
// 10 the first man able to stop it (-1), 11 seconds there, 12 feet from home there, 13 diving, 14 feet he ran to it;
// from groundBall once a base is chosen (else 0): 15 set 1, 16 seconds had, 17 up, 18 lost on the run, 19 hands (xfer), 20 hurry, 21 feet of the throw to first, 22 its seconds, 23 first covered at, 24 runner's seconds to first, 25 ball at first, 26 he carries it to first, 27 base chosen, 28 margin there, 29 arm mph, 30 feet he ran.
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], N = 31;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec675) return; B3.rec675 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed, bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs; B3.PAST = B3.K666 = B3.G675 = B3.S664 = B3.P664 = B3.D664 = null;
    const o = was(g, c, st);
    if (!o.foul && c.la < 9.5 && !c.bunt && !high.has(g.park) && o.script && o.script.fielders) {
      const s = B3.S664, p = B3.P664, k = B3.K666 || [0], r = [c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder), bs, ou, v, c.L ? 1 : 0, B3.PAST ? PO.indexOf(B3.PAST) : -1, k[0]];
      if (s) { const m = p.pts[s.k], d = Math.hypot(m[1] - s.fd.at[0], m[2] - s.fd.at[1]); r.push(PO.indexOf(s.fd.pos), s.t, m[4], s.dive ? 1 : 0, Math.max(0, d - B3.tune.BALL.glove)); } else r.push(-1, 0, 0, 0, 0);
      if (B3.G675) r.push(1, ...B3.G675); while (r.length < N) r.push(0); if (r.length !== N) throw new Error('row'); R.push(...r.map((x) => { if (typeof x !== 'number' || isNaN(x)) throw new Error('nan'); return x; }));
    }
    return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(R).buffer)));
};
