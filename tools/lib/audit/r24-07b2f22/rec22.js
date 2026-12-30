// 7b2f22 (691): rec20.js's rows (its PAPER20 left out), and with PAPER22 (a JSON list of BALL.reach.P sets, null first) OUT.r: for every fair ball under launch 10 (no bunt, high parks out): ev, launch, code, who had it in play, how far his hands are from average, then for each set 5 floats:
// who would have it (P 0 .. SS 5, -1 nobody on the ground), x, y, when, his margin at first held clean (as rec20.js). Asks the game's own infieldStop on the same ball; draws nothing (a dive's draw is its even chance, a late start's draw is one fixed random number a ball).
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2f20/rec20.js')(B3); if (!process.env.OUT || !process.env.PAPER22 || B3.rec22) return; B3.rec22 = 1; let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const R = [], was = B3.ball.inPlay, SET = JSON.parse(process.env.PAPER22), high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  // OUT.d: chops at -65 to -51, 40 to 70 mph: set, ev, who has it; the first point under glove height after the first hop's top: seconds, feet from home, feet from his spot, seconds he needs to be there; and the degrees between the ball and his line
  const DN = []; function down(c, p, P, set, s) {
    const H = (B3.TUNE || B3.tune).BALL.fieldHeight; let i = 1; while (i < p.pts.length - 1 && !(p.pts[i][3] <= p.pts[i - 1][3] && p.pts[i][3] < p.pts[i + 1][3])) i++; // the first bounce
    while (i < p.pts.length - 1 && p.pts[i + 1][3] > p.pts[i][3]) i++; while (i < p.pts.length - 1 && p.pts[i][3] > H) i++;
    const q = p.pts[i]; DN.push(set, c.ev, s ? PO.indexOf(s.fd.pos) : -1, q[0], q[4], Math.hypot(q[1] - P.at[0], q[2] - P.at[1]), B3.RT19(P, [q[1], q[2]]), Math.abs(Math.atan2(q[1], q[2]) - Math.atan2(P.at[0], P.at[1])) * 57.29578);
  }
  B3.ball.inPlay = function (g, c, st) {
    const G = { bases: g.bases.slice(), outs: g.outs, rng: { chance: (p) => p > 0.5, next: () => 0.5 } }, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park) || c.la >= 9.5 || !B3.P664) return o;
    const D = B3.D664, tb = B3.C15, B = (B3.TUNE || B3.tune).BALL, p = B3.P664; R.push(c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder), D.P.hands); p.LZ = -Math.log(1 - rnd());
    for (const u of SET) {
      B3.RP22 = u; let pp = p; if (u && u.keep && c.la > -65.5 && c.la <= -50.5) { B3.KP22 = { k: Math.max(0.55, Math.min(0.85, 0.69 - 0.0065 * (c.ev - 55))), n: 0 }; pp = B3.F19(c, g.park); B3.KP22 = null; } const s = pp.fair ? B3.IS18(G, pp, D) : null; if (c.la > -65.5 && c.la <= -50.5 && c.ev >= 40 && c.ev < 70 && !(u && u.take)) down(c, pp, D.P, u ? 1 : 0, s); B3.RP22 = null; if (!s) { R.push(-1, 0, 0, 0, -9); continue; }
      const f = s.fd, d = Math.hypot(s.p[0] - 63.64, s.p[1] - 63.64), ran = B.onRun * Math.min(B.onRunCap, Math.max(0, Math.hypot(f.at[0] - s.p[0], f.at[1] - s.p[1]) - B.onRunFree));
      R.push(PO.indexOf(f.pos), s.p[0], s.p[1], s.t, tb - (s.t + f.xfer + ran + B3.TT20(d, f.arm)));
    }
    return o;
  };
  process.on('exit', () => { fs.writeFileSync(process.env.OUT + '.r', Buffer.from(Float32Array.from(R).buffer)); fs.writeFileSync(process.env.OUT + '.d', Buffer.from(Float32Array.from(DN).buffer)); });
};
