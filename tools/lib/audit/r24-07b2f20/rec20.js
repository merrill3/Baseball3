// 7b2f20 (688): rec19.js's rows, and OUT.s: for every fair ball under -35 degrees and 70 mph, under each BALL.push of PAPER20 (a list; null: as it is) 5 floats: who has it (P 0 .. SS 5, -1 nobody), feet from home, when, his margin at first had he held it clean (the batter's seconds less his: transfer, the run's cost, the throw), feet at which the ball would end.
// Before them 4: ev, launch, code, who had it in play. The game's own flight and infieldStop asked again after the play; draws nothing (a dive's draw read as its even chance).
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2f19/rec19.js')(B3); if (!process.env.OUT || !process.env.PAPER20 || B3.rec20) return; B3.rec20 = 1;
  const R = [], was = B3.ball.inPlay, SET = JSON.parse(process.env.PAPER20), high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const G = { bases: g.bases.slice(), outs: g.outs, rng: { chance: (p) => p > 0.5 } }, o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park) || c.la >= -34.5 || c.ev >= 70) return o;
    const D = B3.D664, tb = B3.C15, B = (B3.TUNE || B3.tune).BALL; R.push(c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder));
    for (const u of SET) {
      B3.PU20 = u; const p = B3.F19(c, g.park); B3.PU20 = null; const s = p.fair ? B3.IS18(G, p, D) : null, e = p.pts[p.pts.length - 1];
      if (!s) { R.push(-1, e[4], e[0], -9, e[4]); continue; }
      const f = s.fd, d = Math.hypot(s.p[0] - 63.64, s.p[1] - 63.64), ran = B.onRun * Math.min(B.onRunCap, Math.max(0, Math.hypot(f.at[0] - s.p[0], f.at[1] - s.p[1]) - B.onRunFree));
      R.push(PO.indexOf(f.pos), Math.hypot(s.p[0], s.p[1]), s.t, tb - (s.t + f.xfer + ran + B3.TT20(d, f.arm)), e[4]);
    }
    return o;
  };
  process.on('exit', () => { fs.writeFileSync(process.env.OUT + '.s', Buffer.from(Float32Array.from(R).buffer)); });
};
