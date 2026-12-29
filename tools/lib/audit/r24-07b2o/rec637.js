// 7b2o (637): with the levers (tweak.js), every finished regular game's log but its pitches, and every ball in play as the engine resolved it, one JSON line each, to OUT's name + .ev. Draws nothing.
//   {k:'g',...} a game; {k:'x', ab: ball in play n of the game, o, on:[ids], bat, foul, code, fd, caught, bt, rn:[ends], ex:[[event, pos, base, id, by]..], err, ev, la, sp, at, kn: knocked down} ; {k:'e', ...log event}
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ev'), 'w'); let buf = [], cur = [];
  const out = (o) => { buf.push(JSON.stringify(o)); if (buf.length > 5000) flush(); }, flush = () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; };
  process.on('exit', flush);
  const F = B3.ball, was = F.inPlay, sim = B3.game.sim;
  F.inPlay = function (g, c, st) {
    const on = g.bases.map((r) => (r ? r.id : null)), outs = g.outs, bat = g.teams[g.half].lineup[g.teams[g.half].spot], o = was(g, c, st), E = o.script ? o.script.events : [];
    const b = o.script && o.script.ball, f = E.find((e) => e.e === 'field' || e.e === 'catch' || e.e === 'error');
    let p = null; if (f && b) { let best = null; for (const q of b) if (!best || Math.abs(q[0] - f.t) < Math.abs(best[0] - f.t)) best = q; p = best; }
    const z = b && b[b.length - 1], kn = o.code === '1B' && p && z && E.length < 9 && Math.abs(z[1] - p[1] - 15) < 0.25 && Math.abs(z[2] - p[2] - 10) < 0.25 ? 1 : 0; // errorPlay's own last mark of the ball: a ball knocked down
    const cr = c.ev === undefined ? null : Math.round(c.ev * 10) / 10;
    cur.push({ k: 'x', i: g.inning, h: g.half, o: outs, on, going: (st || []).map((s) => s.from + 1), bat, foul: o.foul ? 1 : 0, code: o.code, bb: o.bb, fd: o.fielder, c: o.caught ? 1 : 0, bt: o.batter, rn: o.runners, ex: E.map((e) => [e.e, e.pos || null, e.base === undefined ? null : e.base, e.id || null, e.by || null, Math.round(e.t * 100) / 100, e.dive ? 1 : 0]), err: o.err || null, ev: cr, la: Math.round(c.la * 10) / 10, sp: o.sp, at: p ? [p[1], p[2]] : null, kn, free: o.meta && o.meta.free ? o.meta.free.pos : null });
    return o; };
  B3.game.sim = function (opts) { cur = []; const g = sim.apply(this, arguments), n = cur; cur = [];
    if (opts.type !== 'regular') return g; out({ k: 'g', a: g.teams[0].id, h: g.teams[1].id, park: g.park ? g.park.name || g.teams[1].id : null, inn: g.inning, log: g.log.filter((e) => e.e !== 'pitch' || e.fe), pos: g.teams.map((t) => t.pos) });
    for (const x of n) out(x); return g; };
};
