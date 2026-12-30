// 7b2f18 (683): rec17.js's rows, and OUT.p: for every row of OUT.y: side feet of the ball's line at 55 ft from home (as Savant's angle: x, + to first), where and when the first man met it (x, y, s; 0 0 0 if none on the ground path), the pitcher's spot (x, y), the seconds the ball takes to where it passes nearest his spot, how near, where the ball's own path ends (feet from home) and when;
// then for every lever set in PAPER18 ([[late, side, yield, first step added], ..]) who would have it first (P 0 .. SS 5, -1 nobody, -2 never asked: caught in the air or not on the ground path) and when. Asks the game's own infieldStop on the same ball with levers swapped for the question; draws nothing (a dive's draw is read as its even chance).
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'];
module.exports = function (B3) {
  require('../r24-07b2f17/rec17.js')(B3); if (!process.env.OUT || B3.rec18) return; B3.rec18 = 1; const R = [], was = B3.ball.inPlay, SET = JSON.parse(process.env.PAPER18 || '[]'), high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const G = { bases: g.bases.slice(), outs: g.outs, rng: { chance: (p) => p > 0.5 } }, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park)) return o;
    const path = B3.P664, D = B3.D664, s = B3.S664, P = D.P.at, B = (B3.TUNE || B3.tune).BALL; let near = 1e9, tn = 0, q = path.pts[path.pts.length - 1];
    for (const p of path.pts) { const d = Math.hypot(p[1] - P[0], p[2] - P[1]); if (d < near) { near = d; tn = p[0]; } }
    for (const p of path.pts) if (p[4] >= 55) { q = p; break; }
    const row = [55 * q[1] / Math.max(1, Math.hypot(q[1], q[2])), s ? s.p[0] : 0, s ? s.p[1] : 0, s ? s.t : 0, P[0], P[1], tn, near, path.pts[path.pts.length - 1][4], path.pts[path.pts.length - 1][0]];
    const A = B.after, W = B.way;
    for (const L of SET) { if (!s && c.la >= 9.5) { row.push(-2, 0); continue; } B.after = Object.assign({}, A, { P: [L[0], L[1]] }); B.way = Object.assign({}, W, { yield: L[2] }); const re = D.P.react; D.P.react = re + (L[3] || 0); const z = s || c.la < 9.5 ? B3.IS18(G, path, D) : null; D.P.react = re; row.push(s === null && (o.code === 'LO' || o.code === 'FO' || o.code === 'PO') ? -2 : z ? PO.indexOf(z.fd.pos) : -1, z ? z.t : 0); }
    B.after = A; B.way = W; R.push(...row); return o;
  };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.p', Buffer.from(Float32Array.from(R).buffer)));
};
