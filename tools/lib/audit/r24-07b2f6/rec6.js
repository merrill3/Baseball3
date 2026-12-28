// 7b2f6j (615): rec5.js's row and where the ball was had and each infielder stood: ev la L code had foul park caught bases outs aa sp, direction (right +) and feet of the point he had it, 1B 2B 3B SS starts x y, the hitter's own lean of the ball (degrees toward right) (23 wide). park: -1 Montreal, -3 the other above 5,000 ft.
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], D = 180 / Math.PI;
module.exports = function (B3) {
  const J = JSON.parse(process.env.LEVERS); for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
  if (B3.rec6) return; B3.rec6 = 1; const R = [], was = B3.ball.inPlay, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' ? -1 : t.park.elevation > 5000 ? -3 : i]));
  B3.ball.inPlay = function (g, c, st) { const bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs, o = was(g, c, st); let q = 0, r = 0, S = Array(8).fill(0);
    if (!o.foul && c.la < 10 && o.script && o.script.fielders) { const f = B3.ball.flight(c, g.park).pts, e = o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0; let h = f[f.length - 1]; for (const v of f) if (v[0] >= t - 1e-6) { h = v; break; } q = Math.atan2(h[1], h[2]) * D; r = Math.hypot(h[1], h[2]); S = ['1B', '2B', '3B', 'SS'].flatMap((z) => o.script.fielders[z][0].slice(1, 3)); }
    R.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), PO.indexOf(o.fielder), o.foul ? 1 : 0, id.has(g.park) ? id.get(g.park) : -2, o.caught ? 1 : 0, bs, ou, c.aa === undefined ? 0 : c.aa, c.sp || 0, q, r, ...S, 1.94 * (B3.pitch.who(g).b.bat.swingPath || 0) * (c.L ? 1 : -1)); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(R).buffer)));
};
