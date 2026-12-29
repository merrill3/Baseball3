// 7b2x (644): with the levers (tweak.js), every ball caught in the air with a man on, one JSON line each, to OUT's name + .ev; and a count of every ball in play and who was going. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3);
  if (!process.env.OUT) return;
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ev'), 'w'); let buf = [], cur = [];
  const flush = () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; };
  process.on('exit', flush);
  const F = B3.ball, was = F.inPlay, sim = B3.game.sim, r3 = (x) => (typeof x === 'number' ? Math.round(x * 1000) / 1000 : x);
  F.inPlay = function (g, c, st) {
    const n = B3.note644 = { r: [] }, on = g.bases.map((r) => (r ? 1 : 0)), outs = g.outs, stole = (g.steal || []).map((s) => s.from + 1), balls = g.balls, strikes = g.strikes;
    const o = was(g, c, st); B3.note644 = null;
    if (!on.some(Boolean)) return o;
    for (const r of n.r) for (const k in r) r[k] = r3(r[k]);
    cur.push({ i: g.inning, o: outs, on, stole, going: (st || []).map((s) => s.from + 1), n: [balls, strikes], foul: o.foul ? 1 : 0, code: o.code, bb: o.bb, c: o.caught ? 1 : 0, fd: o.fielder,
      ev: r3(c.ev), la: r3(c.la), sp: o.sp, tc: r3(n.tc), at: n.at && n.at.map(r3), m: r3(n.m), h: r3(n.h), land: r3(n.land), r: n.r, rn: o.runners });
    return o; };
  B3.game.sim = function (opts) { cur = []; const g = sim.apply(this, arguments), x = cur; cur = [];
    if (opts.type !== 'regular') return g; buf.push('{"k":"g"}'); for (const q of x) buf.push(JSON.stringify(q)); if (buf.length > 5000) flush(); return g; };
};
