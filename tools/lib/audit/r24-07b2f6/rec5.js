// 7b2f6i (605): a season's balls in play, one f32 row of 12 each: ev la L code had foul park out-of-the-air bases outs aa direction(first base side +); levers from LEVERS. OUT=file.f32
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  const J = JSON.parse(process.env.LEVERS); for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
  if (B3.rec5) return; B3.rec5 = 1; const R = [], was = B3.ball.inPlay, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' ? -1 : i]));
  B3.ball.inPlay = function (g, c, st) { const bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs, o = was(g, c, st); R.push(c.ev, c.la, c.L ? 1 : 0, CODE.indexOf(o.code), PO.indexOf(o.fielder), o.foul ? 1 : 0, id.has(g.park) ? id.get(g.park) : -2, o.caught ? 1 : 0, bs, ou, c.aa === undefined ? 0 : c.aa, c.sp || 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(R).buffer)));
};
