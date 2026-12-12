// The hidden timing draw's worth (ratings overhaul R2.2c; docs/overhaul/phase2-r22.md section 2, R2.2c's gate): each hitter's
// hidden early / late lean and timing consistency (B3.tune.TIMING.lean, cons; BAT.timingLean, timingCons, from his id in
// B3.ratings) set to +1 and -1 SD for every hitter, against both at 0, in paired replays (tools/lib/value.js: the same plate
// appearances, the same random numbers). The draws are meant to be worth about nothing (MLB's Timing is worth about 0, spec
// 6.1): the gate is within +-1 run per 600 PA each. Reads only.
// Usage: node tools/timingdraw.js [--games=2000] [--seed=1]
'use strict';
const { loadCore } = require('./lib/load');
const V = require('./lib/value');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function main() {
  const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1');
  const B3 = loadCore(), T = B3.tune.TIMING;
  // Every hitter's draws pinned (player.sim, the inputs' last layer): lean in SDs, consistency in SDs.
  const at = (l, c) => (p, kind) => { if (kind === 'hitter') p.sim = { bat: { timingLean: T.lean * l, timingCons: Math.exp(T.cons * c) } }; };
  const t0 = Date.now();
  const s = V.sample(B3, games, 'timingdraw:' + seed, at(0, 0));
  const base = V.measure(B3, s, at(0, 0));
  const per600 = (m) => Math.round((m.value - base.value) * 600 * 100) / 100;
  const out = { games, pa: base.n, lean: T.lean, cons: T.cons, rows: [] };
  for (const [name, l, c] of [['lean +1 SD (late)', 1, 0], ['lean -1 SD (early)', -1, 0], ['consistency +1 SD (wider)', 0, 1], ['consistency -1 SD (tighter)', 0, -1]]) {
    const m = V.measure(B3, s, at(l, c));
    out.rows.push({ name, runsPer600: per600(m), whiffPerSwing: Math.round((m.counts.whiff / m.counts.sw - base.counts.whiff / base.counts.sw) * 10000) / 100 });
  }
  console.log('TIMING.lean ' + T.lean + ' ms, TIMING.cons ' + T.cons + '; ' + games + ' games, ' + base.n + ' plate appearances replayed');
  for (const r of out.rows) console.log('  ' + r.name.padEnd(28) + (r.runsPer600 >= 0 ? '+' : '') + r.runsPer600 + ' runs per 600 PA, whiffs per swing ' + (r.whiffPerSwing >= 0 ? '+' : '') + r.whiffPerSwing + ' pts (gate: within +-1 run)');
  console.log('  ' + Math.round((Date.now() - t0) / 1000) + ' s');
}

if (require.main === module) main();
