// 7b2f9 (651): with the levers (tweak.js), every ball in play under 10 degrees, one row of floats to OUT. Draws nothing.
// 0 ev, 1 la, 2 left-handed, 3 code, 4 who had it (P 0 .. RF 8), 5 park (-1 Montreal, -3 the other above 5,000 ft), 6 bases, 7 outs, 8 fair line drives caught, 9 the batter's speed rating, 10 seconds when had, 11 12 where the ball was had (x right +, y), 13-20 where 1B 2B 3B SS stood (x y), 21 22 pitcher,
// 23 bunt, then the ball's path at 40, 45 .. 230 ft from home: seconds and direction (39 pairs; -1 where it never got there).
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], D = 180 / Math.PI;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec651) return; B3.rec651 = 1;
  const fd = fs.openSync(process.env.OUT, 'w'); let R = []; const flush = () => { fs.writeSync(fd, Buffer.from(Float32Array.from(R).buffer)); R = []; }; process.on('exit', flush);
  const was = B3.ball.inPlay, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' ? -1 : t.park.elevation > 5000 ? -3 : i]));
  B3.ball.inPlay = function (g, c, st) { const bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs, o = was(g, c, st);
    if (!o.foul && c.la < 10 && o.script && o.script.fielders) {
      const f = B3.ball.flight(c, g.park).pts, E = o.script.events, e = E.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0; let h = f[f.length - 1]; for (const v of f) if (v[0] >= t - 1e-6) { h = v; break; }
      const S = ['1B', '2B', '3B', 'SS', 'P'].flatMap((z) => o.script.fielders[z][0].slice(1, 3)), rn = o.script.runners && o.script.runners[0];
      const P = []; let k = 0; for (let r = 40; r <= 230; r += 5) { while (k < f.length && f[k][4] < r) k++; if (k >= f.length) P.push(-1, -99); else { const a = f[Math.max(0, k - 1)], b = f[k], w = b[4] > a[4] ? Math.min(1, Math.max(0, (r - a[4]) / (b[4] - a[4]))) : 1; P.push(a[0] + w * (b[0] - a[0]), Math.atan2(a[1] + w * (b[1] - a[1]), a[2] + w * (b[2] - a[2])) * D); } }
      R.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), PO.indexOf(o.fielder), id.has(g.park) ? id.get(g.park) : -2, bs, ou, o.caught ? 1 : 0, B3.pitch.who(g).b.speed || -1, t, h[1], h[2], ...S, c.bunt ? 1 : 0, ...P); if (R.length > 4e5) flush(); }
    return o; };
};
