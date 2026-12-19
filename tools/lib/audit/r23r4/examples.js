// R2.3r4 (c) examples: plays seed 1's first season on the engine in --root and prints, per kind, the first few half-innings where the
// re-scoring (primary) says earned and the engine's flag says unearned, as a plain transcript (an 'E' / 'u' after a scorer is the engine's flag).
// METHOD: same as c_engine.js (rescore.js primary); kinds as c_engine.js's `disBy`. Usage: node examples.js --root=SCRATCH --per=4 > out/examples.txt
'use strict';
const path = require('path');
const { rescore } = require('./rescore');
const a = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const root = a('root', path.resolve(__dirname, '../../../..')), per = +a('per', 4);
const { loadCore } = require(path.join(root, 'tools/lib/load'));
const B3 = loadCore(); const L = B3.league.create('1'), S = B3.season.create(L, { user: null });
const sim = B3.game.sim, shown = {}; let n = 0;
const line = (e) => e.e === 'pa' ? e.res + (e.err ? '+err' + e.err.bases : '') + ' ' + e.b + ' (out ' + e.o + ') bases ' + e.bs.map((x) => x ? x.slice(1) : '-').join(',') + (e.sc.length ? '  RUNS ' + e.sc.map((s) => s.r.slice(1) + (s.er ? ' earned' : ' unearned')).join(', ') : '')
  : e.e + ' ' + (e.r || '') + (e.sc && e.sc.length ? '  RUNS ' + e.sc.map((s) => s.r.slice(1) + (s.er ? ' earned' : ' unearned')).join(', ') : '');
B3.game.sim = function (o) {
  const g = sim.apply(this, arguments); if (o.type !== 'regular') return g; n++;
  let half = null, evs = [];
  const flush = () => {
    if (!evs.length) return;
    const mine = rescore(evs), eng = []; evs.forEach((e) => (e.sc || []).forEach((s) => eng.push(!!s.er)));
    const halfErr = evs.some((x) => x.res === 'E' || x.err || x.e === 'pb' || x.e === 'poe' || x.e === 'placed');
    mine.forEach((m, k) => {
      if (m.earned === eng[k]) return;
      const play = evs[m.i];
      const kind = m.earned ? (!halfErr ? 'A. mine earned, engine unearned, no error or placed runner in the half' : play.res === 'E' ? 'B. mine earned, engine unearned, scored on a ROE play' : 'C. mine earned, engine unearned, other')
        : 'D. mine unearned (' + m.why + '), engine earned';
      if ((shown[kind] = (shown[kind] || 0) + 1) <= per) { console.log('--- ' + kind + ' (game ' + n + ', inning ' + evs[0].i + ', half ' + evs[0].h + '; scorer ' + m.r + ')'); evs.forEach((e) => console.log('   ' + line(e))); }
    });
    evs = [];
  };
  for (const e of g.log) {
    if (e.e === 'pitch' || e.e === 'sub' || e.e === 'end') continue;
    if (e.e === 'half') { flush(); continue; }
    const k = e.i + '.' + e.h; if (k !== half) { flush(); half = k; }
    evs.push(e);
  }
  flush();
  return g;
};
B3.season.sim(L, S);
