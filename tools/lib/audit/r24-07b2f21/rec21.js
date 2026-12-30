// 7b2f21 (690): rec20.js's rows (rec19's OUT.q), and two files. Draws nothing.
// OUT.a, 66 floats, every fair ball with launch under -20.5 and 70 mph: ev, launch, lefty, who had it (-1), feet, seconds; then twice (as it is, and with no push) 16: first bounce feet, forward in, down in, forward out, up out, forward lost to the loss, highest after (ft), next landing feet, seconds from the first bounce to it, feet at .8 1.2 1.6 2.0 s, the end, 0 0;
//   then who and feet with every man's first step .2 .4 .6 s sooner (6), then feet had with the kept share .1 to 1.2 (12), then who in those .4 to .9 (6), then 4: path points before the pick-up where the pitcher was there in time by his own legs (25 ft out or more), the ball's lowest height at them, feet from home there, the height he can take it at.
// OUT.b, 12 floats, every fair ball at launch 9.5 to 16.5, 90 mph up: ev, launch, lefty, code, who had it, place it was had (x, y; a ball caught: where it comes down to 5 ft), side feet of its line at 55 ft, short's place (x, y), its direction at 150 ft (degrees), 0.
// OUT.c, 8 floats, every low ball (launch under 10): ev, launch, lefty, who, short's place (x, y), men on (0 none, 1 first, 2 other), 0.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2f20/rec20.js')(B3); if (!process.env.OUT || B3.rec21) return; B3.rec21 = 1;
  const A = [], L = [], C = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  const when = (P, t) => { for (const p of P) if (p[0] >= t) return p; return P[P.length - 1]; }, to = (P, r) => { for (const p of P) if (p[4] >= r) return p; return P[P.length - 1]; };
  B3.ball.inPlay = function (g, c, st) {
    const ob = g.bases.slice(), G = { bases: ob, outs: g.outs, rng: { chance: (p) => p > 0.5 } }, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park)) return o;
    const D = B3.D664, s = B3.S664, P0 = B3.P664, B = (B3.TUNE || B3.tune).BALL, K = B3.K666, f = PO.indexOf(o.fielder), ss = D.SS.at;
    if (c.la < 10) C.push(c.ev, c.la, c.L ? 1 : 0, f, ss[0], ss[1], ob[1] || ob[2] ? 2 : ob[0] ? 1 : 0, 0);
    if (c.la >= 9.5 && c.la < 16.5 && c.ev >= 90) {
      const h = s ? [0, s.p[0], s.p[1]] : K && (K[0] === 4 || K[0] === 1) ? when(P0.pts, K[1]) : K && K[0] === 5 ? (P0.pts.find((p, i) => i && p[3] <= 5 && p[3] < P0.pts[i - 1][3]) || [0, 0, 0]) : [0, 0, 0], q = to(P0.pts, 55), z = to(P0.pts, 150);
      L.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), f, h[1], h[2], 55 * q[1] / Math.max(1, Math.hypot(q[1], q[2])), ss[0], ss[1], Math.atan2(z[1], z[2]) * 57.29578, K ? K[0] : -1);
    }
    if (c.la < -20.5 && c.ev < 70) {
      const fly = (u) => { B3.PU20 = u; B3.H19 = []; const p = B3.F19(c, g.park), h = B3.H19; B3.PU20 = null; B3.H19 = null; return [p, h]; };
      const row = [c.ev, c.la, c.L ? 1 : 0, s ? PO.indexOf(s.fd.pos) : -1, s ? Math.hypot(s.p[0], s.p[1]) : 0, s ? s.t : 0]; let H0;
      const lossOf = (h) => { const Q = B.ground, l = Q.loss * (h[2] / Q.by) * (h[2] / Q.by) + (Q.circle && h[0] < Q.circle[0] ? Q.circle[1] : 0), up = 1 + (h[3] > 0 ? h[6] / h[3] : 0); return Math.min(l * up * h[3], Math.abs(h[2]) / 2); };
      for (const u of [null, { share: 0 }]) {
        const [p, H] = fly(u), h = H[0] || [0, 0, 1, 0, 0, 1, 0], n = H[1] || h; if (!u) H0 = h;
        row.push(h[0], h[2], h[3], h[5], h[6], lossOf(h), h[6] * h[6] / 64.4, n[0], n[1] - h[1], ...[0.8, 1.2, 1.6, 2].map((t) => when(p.pts, t)[4]), p.pts[p.pts.length - 1][4], 0, 0);
      }
      const ask = (p) => { const z = p.fair ? B3.IS18(G, p, D) : null; return z ? [PO.indexOf(z.fd.pos), Math.hypot(z.p[0], z.p[1])] : [-1, 0]; }, base = fly(null)[0], M = Object.values(D), R0 = M.map((m) => m.react);
      for (const x of [0.2, 0.4, 0.6]) { M.forEach((m, i) => { m.react = R0[i] - x; }); row.push(...ask(base)); } M.forEach((m, i) => { m.react = R0[i]; });
      let ov = 0, lo = 99, t0 = 0; for (const p of base.pts) { if (s && p[0] >= s.t || p[4] > 130) break; if (p[4] < 25 || B3.RT19(D.P, [p[1], p[2]]) > p[0]) continue; ov++; if (p[3] < lo) { lo = p[3]; t0 = p[4]; } } const over = [ov, lo, t0, B.fieldHeight];
      const W = [], F = [], l = lossOf(H0) / H0[2];
      for (let k = 1; k <= 12; k++) { let n = 0; const u = { get grip() { return n < 1 ? undefined : B.push.grip; }, get fwd() { return ++n <= 2 ? k / 10 + l - 1 : undefined; } }, z = ask(fly(u)[0]); W.push(z[0]); F.push(z[0] < 0 ? -1 : z[1]); }
      row.push(...F, ...W.slice(3, 9), ...over); if (row.length !== 66) throw Error('row ' + row.length); A.push(...row);
    }
    return o;
  };
  process.on('exit', () => { for (const [k, v] of [['a', A], ['b', L], ['c', C]]) fs.writeFileSync(process.env.OUT + '.' + k, Buffer.from(Float32Array.from(v).buffer)); });
};
