// 7b2g5: a season's balls in play and where each was had, one f32 row of 9 each: ev la left foul park who(0 P .. 8 RF, -1) x y direction(+ right).  OUT, LEVERS as rec5.js
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  const J = JSON.parse(process.env.LEVERS); for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
  if (B3.wh9) return; B3.wh9 = 1; const R = [], was = B3.ball.inPlay, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' ? -1 : i]));
  B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st), e = !o.foul && o.script && o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'); let s = 0; if (e) { const f = B3.ball.flight(c, g.park).pts; s = (f.find((v) => v[0] >= e.t - 1e-6) || f[f.length - 1]).slice(1, 3); } R.push(c.ev, c.la, c.L ? 1 : 0, o.foul ? 1 : 0, id.has(g.park) ? id.get(g.park) : -2, PO.indexOf(o.fielder), s ? s[0] : NaN, s ? s[1] : NaN, c.sp || 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(R).buffer)));
};
