// 7b2h9: with the levers (tweak.js), every ball in play under 10 degrees, one row of 17 floats to OUT, the batter's own top speed among them. Draws nothing.
// 0 ev, 1 la, 2 left-handed, 3 code, 4 who had it (P 0 .. RF 8), 5 park (-1 Montreal, -3 the other above 5,000 ft), 6 bases, 7 outs, 8 batter's speed ft/s, 9 batter's number (any; the same man the same), 10 direction where the ball was had, + toward right, 11 12 there, 13 bunt, 14 seconds when had, 15 direction of the ball at 90 ft or its last point, 16 fair line drive caught
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], D = 180 / Math.PI;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec9) return; B3.rec9 = 1;
  const fd = fs.openSync(process.env.OUT, 'w'); let R = []; const flush = () => { fs.writeSync(fd, Buffer.from(Float32Array.from(R).buffer)); R = []; }; process.on('exit', flush);
  const was = B3.ball.inPlay, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' ? -1 : t.park.elevation > 5000 ? -3 : i])), men = new Map();
  B3.ball.inPlay = function (g, c, st) { const bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs, T = g.teams[g.half], me = T.lineup[T.spot], v = T.inp[me].run.speed, o = was(g, c, st);
    if (!o.foul && c.la < 10 && o.script && o.script.fielders) {
      const f = B3.ball.flight(c, g.park).pts, e = o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0; let h = f[f.length - 1], q = h; for (const w of f) if (w[0] >= t - 1e-6) { h = w; break; } for (const w of f) if (w[4] >= 90) { q = w; break; }
      if (!men.has(me)) men.set(me, men.size);
      R.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), PO.indexOf(o.fielder), id.has(g.park) ? id.get(g.park) : -2, bs, ou, v, men.get(me), Math.atan2(h[1], h[2]) * D, h[1], h[2], c.bunt ? 1 : 0, t, Math.atan2(q[1], q[2]) * D, o.caught ? 1 : 0); if (R.length > 4e5) flush(); }
    return o; };
};
