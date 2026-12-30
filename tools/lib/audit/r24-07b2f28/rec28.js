// 7b2f28 (697): OUT.p, 20 floats, one row for every row of rec26's (fair, no bunt, high parks out, launch under 9.5): ev, launch, who, code, K666 (what the play was: 2 a race after a pick-up, 3 a wild throw, 0 or 4 nobody got to it in time; its base; its margin), T0,
//   seconds lost, his margin at first had he lost none (L15), batter to first, ball at first, throw's feet to first, his feet to the ball, got by the pitcher first (1), dropped liner, Hands, chosen margin's base, stop's x, y. Draws nothing.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], Z = Array(15).fill(0);
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec28) return; B3.rec28 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    B3.K666 = B3.L15 = B3.G675 = B3.M26 = B3.PAST = B3.S664 = null; const o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park) || !(c.la < 9.5)) return o;
    const K = B3.K666 || [0, 0, 0, 0, 0], L = B3.L15 || [0, 0], G = B3.G675 || Z, M = B3.M26 || [0, 0, 0, 0], s = B3.S664;
    R.push(c.ev, c.la, PO.indexOf(o.fielder), CODE.indexOf(o.code), K[0], K[2], K[3], G[0], L[0], L[1], G[8], G[9], G[5], G[14], B3.PAST === 'P' ? 1 : 0, M[1], M[0], G[11], s ? s.p[0] : 0, s ? s.p[1] : 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.p', Buffer.from(Float32Array.from(R).buffer)));
};
