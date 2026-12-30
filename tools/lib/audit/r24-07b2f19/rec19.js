// 7b2f19 (685): one row of 40 floats for every fair low ball (launch under 9.5, no bunt, the two high parks out), OUT.q. Draws nothing.
// 0 ev, 1 launch, 2 lefty, 3 the pitch's side feet (+ to first), 4 code (rec675's), 5 who had it (P 0 .. RF 8), 6 first man it got by (-1), 7 the infielder who met it (-1), 8 9 where (x, y), 10 when, 11 12 13 where and when an outfielder had it (0: no),
// 14 side feet of its line at 55 ft; the path if nobody touched it: 15 its end, feet, 16 when; 17 to 20 speed along the ground at 14 30 60 90 ft (0: never there), 21 seconds to 14 ft, 22 feet from home at the catcher's seconds to a ball 14 ft out + .24 (outside answer 23's quickest first step, .65 for the engine's .41), 23 those seconds;
// first bounce: 24 feet, 25 when, 26 forward speed in, 27 down, 28 the spin's rim speed, 29 forward out; 30 bounces by 30 ft; then with the push left out at 1 the first bounce, 2 the later ones, 3 all: end and speed at 14 ft each (31 to 36); 37 end with no push, seconds; 38 sprint; 39 batter's seconds to first
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2f18/rec18.js')(B3); if (!process.env.OUT || B3.rec19) return; B3.rec19 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  const at = (P, r) => { for (let k = 1; k < P.length; k++) if (P[k][4] >= r) { const a = P[k - 1], b = P[k], d = Math.max(1e-6, b[0] - a[0]); return [(b[4] - a[4]) / d, a[0] + d * (r - a[4]) / Math.max(1e-6, b[4] - a[4])]; } return [0, 0]; };
  const when = (P, t) => { for (const p of P) if (p[0] >= t) return p; return P[P.length - 1]; };
  B3.ball.inPlay = function (g, c, st) {
    const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed, px = g.pitch ? (g.pitch.px !== undefined ? g.pitch.px : g.pitch.x) : NaN, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park) || c.la >= 9.5) return o;
    const s = B3.S664, D = B3.D664, K = B3.K666, past = B3.PAST ? PO.indexOf(B3.PAST) : -1, f = PO.indexOf(o.fielder), c15 = B3.C15, P0 = B3.P664, of = f >= 6 && K && K[0] === 4 ? when(P0.pts, K[1]) : null;
    const fly = (x) => { B3.X19 = x; B3.H19 = []; const p = B3.F19(c, g.park), h = B3.H19; B3.X19 = 0; B3.H19 = null; return [p.pts, h]; }, [P, H] = fly(0), E = P[P.length - 1], q = when(P, at(P, 55)[1] || E[0]), a14 = at(P, 14);
    const u = 14 / Math.max(1, Math.hypot(q[1], q[2])), tc = B3.RT19(D.C, [q[1] * u, q[2] * u]) + 0.24, h = H[0] || [0, 0, 0, 0, 0, 0, 0], X = [1, 2, 3].map((x) => fly(x)[0]);
    R.push(c.ev, c.la, c.L ? 1 : 0, px, CODE.indexOf(o.code), f, past, s ? PO.indexOf(s.fd.pos) : -1, s ? s.p[0] : 0, s ? s.p[1] : 0, s ? s.t : 0, of ? of[1] : 0, of ? of[2] : 0, of ? of[0] : 0,
      55 * q[1] / Math.max(1, Math.hypot(q[1], q[2])), E[4], E[0], a14[0], at(P, 30)[0], at(P, 60)[0], at(P, 90)[0], a14[1], when(P, tc)[4], tc, h[0], h[1], h[2], h[3], h[4], h[5], H.filter((z) => z[0] < 30).length,
      ...X.flatMap((p) => [p[p.length - 1][4], at(p, 14)[0]]), X[2][X[2].length - 1][0], v, c15); return o;
  };
  process.on('exit', () => { const F = Float32Array.from(R); fs.writeFileSync(process.env.OUT + '.q', Buffer.from(F.buffer)); });
};
