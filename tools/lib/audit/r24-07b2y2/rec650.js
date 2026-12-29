// 7b2y2 (650): 614's recorders (.run .hit .gb .ev .past) and file.er: every fair ball in play with 645's notes, who was charged, what kind, a choice with an error or not. Numbers and ids, no names. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  if (B3.rec650) return; B3.rec650 = 1; require('../r24-07b2r8/rec614.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'er'), 'w'); let buf = [], cur = [], said = 0; const flush = () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; }; process.on('exit', flush);
  const F = B3.ball, was = F.inPlay, sim = B3.game.sim, r3 = (x) => (typeof x === 'number' ? Math.round(x * 1000) / 1000 : Array.isArray(x) ? x.map(r3) : x);
  const say = () => { said = 1; const l = JSON.parse(process.env.LEVERS || '{}'); for (const k in l) { const v = k.split('.').reduce((o, x) => o && o[x], B3.tune); if (JSON.stringify(v) !== JSON.stringify(l[k])) throw new Error('lever not applied: ' + k); } buf.push(JSON.stringify({ k: 'levers', n: Object.keys(l).length, on: B3.tune.ERR.grounder ? 1 : 0 })); };
  F.inPlay = function (g, c, st) {
    if (!said) say();
    const n = B3.note645 = {}, on = g.bases.map((r) => (r ? 1 : 0)), outs = g.outs, o = was(g, c, st); B3.note645 = null; if (o.foul) return o;
    const E = o.script ? o.script.events : [], er = E.filter((e) => e.e === 'error'); for (const k in n) n[k] = r3(n[k]);
    cur.push(Object.assign(n, { i: g.inning, o: outs, on, code: o.code, fl: o.fielder, bb: o.bb, ev: r3(c.ev), la: r3(c.la), bt: o.batter, rn: o.runners, fc: o.fc ? 1 : 0, x: o.err && o.err.adv ? o.err.pos : null, er: er.length ? er[0].pos : null, no: E.filter((e) => e.e === 'out').length }));
    return o; };
  B3.game.sim = function (opts) { cur = []; const g = sim.apply(this, arguments), x = cur; cur = [];
    if (opts.type !== 'regular') return g; buf.push(JSON.stringify({ k: 'game', h: g.teams[1].id })); for (const q of x) buf.push(JSON.stringify(q)); if (buf.length > 5000) flush(); return g; };
};
