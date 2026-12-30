// 7b2f22 (691): rec20.js's rows (its PAPER20 left out), and with PAPER22 (a JSON list of BALL.reach.P sets, null first) OUT.r: for every fair ball under launch 10 (no bunt, high parks out): ev, launch, code, who had it in play, how far his hands are from average, then for each set 5 floats:
// who would have it (P 0 .. SS 5, -1 nobody on the ground), x, y, when, his margin at first held clean (as rec20.js). Asks the game's own infieldStop on the same ball; draws nothing (a dive's draw is its even chance, a late start's draw is one fixed random number a ball).
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2f20/rec20.js')(B3); if (!process.env.OUT || !process.env.PAPER22 || B3.rec22) return; B3.rec22 = 1; let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const R = [], was = B3.ball.inPlay, SET = JSON.parse(process.env.PAPER22), high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const G = { bases: g.bases.slice(), outs: g.outs, rng: { chance: (p) => p > 0.5, next: () => 0.5 } }, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park) || c.la >= 9.5 || !B3.P664) return o;
    const D = B3.D664, tb = B3.C15, B = (B3.TUNE || B3.tune).BALL, p = B3.P664; R.push(c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder), D.P.hands); p.LZ = -Math.log(1 - rnd());
    for (const u of SET) {
      B3.RP22 = u; const s = B3.IS18(G, p, D); B3.RP22 = null; if (!s) { R.push(-1, 0, 0, 0, -9); continue; }
      const f = s.fd, d = Math.hypot(s.p[0] - 63.64, s.p[1] - 63.64), ran = B.onRun * Math.min(B.onRunCap, Math.max(0, Math.hypot(f.at[0] - s.p[0], f.at[1] - s.p[1]) - B.onRunFree));
      R.push(PO.indexOf(f.pos), s.p[0], s.p[1], s.t, tb - (s.t + f.xfer + ran + B3.TT20(d, f.arm)));
    }
    return o;
  };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.r', Buffer.from(Float32Array.from(R).buffer)));
};
