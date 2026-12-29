// 7b2y (645): with the levers (tweak.js), every ball in play and what its error chances read, one JSON line each, to OUT's name + .ev. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3);
  if (!process.env.OUT) return;
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ev'), 'w'); let buf = [], cur = [];
  const flush = () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; };
  process.on('exit', flush);
  const F = B3.ball, was = F.inPlay, sim = B3.game.sim, r3 = (x) => (typeof x === 'number' ? Math.round(x * 1000) / 1000 : Array.isArray(x) ? x.map(r3) : x);
  // the levers the arm carries, as the game holds them when the first ball is hit
  let said = 0; const say = () => { said = 1; const l = JSON.parse(process.env.LEVERS || '{}'); for (const k in l) { const v = k.split('.').reduce((o, x) => o && o[x], B3.tune); if (JSON.stringify(v) !== JSON.stringify(l[k])) throw new Error('lever not applied: ' + k); } buf.push(JSON.stringify({ k: 'levers', n: Object.keys(l).length, ERR: B3.tune.ERR })); };
  F.inPlay = function (g, c, st) {
    if (!said) say();
    const n = B3.note645 = {}, on = g.bases.map((r) => (r ? 1 : 0)), outs = g.outs;
    const o = was(g, c, st); B3.note645 = null;
    const E = o.script ? o.script.events : [], er = E.filter((e) => e.e === 'error');
    for (const k in n) n[k] = r3(n[k]);
    cur.push(Object.assign(n, { i: g.inning, o: outs, on, going: (st || []).map((s) => s.from + 1), foul: o.foul ? 1 : 0, code: o.code, bb: o.bb, c: o.caught ? 1 : 0, ev: r3(c.ev), la: r3(c.la), sp: o.sp, bt: o.batter, rn: o.runners,
      err: o.err ? (o.err.pos || o.err) : er.length ? er[0].pos : null, et: er.length ? r3(er[0].t) : null, x: o.err && o.err.adv ? 1 : 0, dv: E.some((e) => e.dive) ? 1 : 0 }));
    return o; };
  B3.game.sim = function (opts) { cur = []; const g = sim.apply(this, arguments), x = cur; cur = [];
    if (opts.type !== 'regular') return g; buf.push(JSON.stringify({ k: 'game', h: g.teams[1].id, pos: g.teams.map((t) => t.pos), fe: g.log.filter((e) => e.fe).length, sbe: g.log.filter((e) => e.e === 'sbe').length, poe: g.log.filter((e) => e.e === 'poe').length })); for (const q of x) buf.push(JSON.stringify(q)); if (buf.length > 5000) flush(); return g; };
};
