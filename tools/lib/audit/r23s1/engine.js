'use strict';
// R2.3s1 (measure only; docs/overhaul/phase2-r23.md 6.2): every regular-season pitch of one seeded season, split into the cells of
// cells.js, with each whiff's cause (the *when* error past SWING.missMs, or the *where* error past the radius) and the *where* error's
// mean and spread (B3.pitch.expect) on each swing. A sweep's point comes in through B3_TWEAK (tools/lib/load.js); nothing in js/ moves.
//   node tools/lib/audit/r23s1/engine.js [--seed=1] [--json=FILE]
const fs = require('fs');
const { loadCore } = require('../../load');
const LL = require('../../leagueline');
const C = require('./cells');

const a = process.argv.slice(2);
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const seed = opt('seed', '1'), jsonOut = opt('json', null);

const t0 = Date.now();
const B3 = loadCore();
const Z = B3.data.ZONE, S = B3.tune.SWING;
const acc = {};
let cur = null;
const sim = B3.game.sim;
B3.game.sim = function (o) { const was = cur; cur = o && o.type; try { return sim.apply(this, arguments); } finally { cur = was; } };
const res = B3.pitch.resolve;
B3.pitch.resolve = function (g, pitch, swing) {
  if (cur !== 'regular') return res.apply(this, arguments);
  const w = B3.pitch.who(g);
  const e = swing.swing ? B3.pitch.expect(g, pitch) : null; // draws nothing
  const out = res.apply(this, arguments);
  const c = C.cell(pitch.x, pitch.z, Z.halfWidth, Z.bottom, Z.top, w.bats);
  const ks = C.keys(pitch.type, c, g.balls, g.strikes, w.bats === w.throws);
  if (!swing.swing) { C.add(acc, ks, false, false); return out; }
  const wh = out.r === 'S', late = Math.abs(swing.timing) > S.missMs;
  const ex = { mean: e.mean, absMean: Math.abs(e.mean), sd: e.sd, unread: pitch.read === undefined ? 0 : pitch.read ? 0 : 1,
    move: pitch.move === undefined ? 1 : pitch.move, whTime: wh && late ? 1 : 0, whWhere: wh && !late ? 1 : 0,
    whOver: wh && !late && out.off > 0 ? 1 : 0, absTm: Math.abs(swing.timing) };
  C.add(acc, ks, true, wh, ex);
  return out;
};
const L = B3.league.create(seed);
const Sn = B3.season.create(L, { user: null });
const w = LL.watch(B3);
B3.season.sim(L, Sn);
w.stop();
const line = LL.line(B3, L, Sn, w, Date.now() - t0, 0);
const out = {
  seed, tweak: process.env.B3_TWEAK || null, seconds: (Date.now() - t0) / 1000,
  league: { runs: line['league.runs'], avg: line['league.avg'], obp: line['league.obp'], slg: line['league.slg'], hr: line['league.hr'],
    k: line['league.k_pct'], bb: line['league.bb_pct'], ppa: line['league.pitches_per_pa'],
    ba300: (line['real.DL .300 hitters'] + line['real.UL .300 hitters']) / 2 },
  cells: acc
};
const txt = JSON.stringify(out, (k, v) => (typeof v === 'number' ? Math.round(v * 1000) / 1000 : v));
if (jsonOut) fs.writeFileSync(jsonOut, txt + '\n'); else console.log(txt.slice(0, 2000));
