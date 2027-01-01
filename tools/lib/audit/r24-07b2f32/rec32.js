// 7b2f32 (701): every fair ball or caught foul, bunts and the two high parks out (rec30's rule): OUT.b, 16 floats a row: speed, launch, left-handed batter, code, who ended with it (-1 none), caught, on base (bits), outs, feet and direction where first had (script event catch or field; -1 none), first landing feet and direction had nobody touched it (-1 none), catch in foul ground, kind (K666: 5 caught, 2 race, 3 fumble, 4 through, 1 knocked), seconds when had, home run. Draws nothing.
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], D = 180 / Math.PI;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec32) return; B3.rec32 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const bs = g.bases.reduce((s, b, i) => s + (b ? 1 << i : 0), 0), ou = g.outs; B3.K666 = B3.P664 = null; const o = was(g, c, st), p = B3.P664, l = p && p.land, k = B3.K666 || [0, 0];
    if (o.foul || c.bunt || high.has(g.park)) return o;
    let t = -1, h = null; const s = o.script; if (s) { const e = s.events.find((e) => e.e === 'catch' || e.e === 'field'); if (e) { t = e.t; const b = s.ball; let i = 0; while (i < b.length - 1 && b[i + 1][0] <= t) i++; h = b[i]; const n = b[i + 1]; if (n && n[0] > h[0]) { const f = Math.max(0, (t - h[0]) / (n[0] - h[0])); h = [t, h[1] + f * (n[1] - h[1]), h[2] + f * (n[2] - h[2])]; } } }
    R.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), PO.indexOf(o.fielder), o.caught ? 1 : 0, bs, ou, h ? Math.hypot(h[1], h[2]) : -1, h ? Math.atan2(h[1], h[2]) * D : -99, l ? l.r : -1, l ? Math.atan2(l.x, l.y) * D : -99, o.caught && h && Math.abs(h[1]) > h[2] + 1 ? 1 : 0, k[0], t, o.code === 'HR' ? 1 : 0); return o;
  };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.b', Buffer.from(Float32Array.from(R).buffer)));
};
