// 7b2f43 (712): OUT.a, 11 floats for every fair low ball (launch under 9.5, no bunt, high parks out): ev, launch, code, who had it (P 0 .. RF 8), degrees of its line at 55 ft, where the infield met it (x, y; 0 0: nobody), who met it (-1), when, his margin at first held clean, catcher's reaction.
// OUT.g, for those under -10: for each kept share K, catcher's start CS, yield YS: who would have it (-1 nobody), feet from home, when, margin. OUT.n: games, balls in play. Asks the game's own flight and infieldStop; draws nothing (a dive's draw is its even chance).
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], K = [1, 0.85, 0.7, 0.55, 0.4], CS = [0, 0.1, 0.2, 0.3, 0.4], YS = [-0.6, -0.3, 0, 0.3, 0.6];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec43) return; B3.rec43 = 1; const A = [], W = [], seen = new WeakSet(); let games = 0, bip = 0, was = B3.ball.inPlay;
  const high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const G = { bases: g.bases.slice(), outs: g.outs, rng: { chance: (p) => p > 0.5, next: () => 0.5 } }, o = was(g, c, st); if (!seen.has(g)) { seen.add(g); games++; } if (o.foul) return o; bip++;
    if (c.bunt || high.has(g.park) || c.la >= 9.5 || !B3.P664) return o;
    const B = (B3.TUNE || B3.tune).BALL, D = B3.D664, P = B3.P664, tb = B3.C15, S = B3.S664, q = P.pts.find((p) => p[4] >= 55) || P.pts[P.pts.length - 1];
    const mar = (s) => { const f = s.fd; return tb - (s.t + f.xfer + B.onRun * Math.min(B.onRunCap, Math.max(0, Math.hypot(f.at[0] - s.p[0], f.at[1] - s.p[1]) - B.onRunFree)) + B3.TT20(Math.hypot(s.p[0] - 63.64, s.p[1] - 63.64), f.arm)); };
    A.push(c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder), Math.atan2(q[1], q[2]) * 57.29578, S ? S.p[0] : 0, S ? S.p[1] : 0, S ? PO.indexOf(S.fd.pos) : -1, S ? S.t : 0, S ? mar(S) : -9, D.C.react);
    if (c.la >= -10) return o;
    const re = D.C.react, wy = B.way; let same = null;
    for (const k of K) { let p = P; if (k < 1) { B3.KP43 = { k: k, n: 0 }; p = B3.F19(c, g.park); B3.KP43 = null; }
      for (const s of CS) for (const y of YS) { D.C.react = Math.max(0, re - s); B.way = Object.assign({}, wy, { yield: y }); const z = p.fair ? B3.IS18(G, p, D) : null; W.push(z ? PO.indexOf(z.fd.pos) : -1, z ? Math.hypot(z.p[0], z.p[1]) : 0, z ? z.t : 0, z ? mar(z) : -9); } }
    D.C.react = re; B.way = wy; return o;
  };
  process.on('exit', () => { const w = (e, R) => fs.writeFileSync(process.env.OUT + e, Buffer.from(Float32Array.from(R).buffer)); w('.a', A); w('.g', W); fs.writeFileSync(process.env.OUT + '.n', games + ' ' + bip); });
};
