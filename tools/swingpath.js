// Swing Path's and Aggressiveness's worth (ratings overhaul R2.2e; docs/overhaul/phase2-r22.md section 2, R2.2e): every hitter's
// tendency set to +1 and -1 SD (B3.tune.BAT.swingPath, aggressiveness: continuous from R2.2e, in SDs from 50) against 0, in paired
// replays (tools/lib/value.js: the same plate appearances, the same random numbers). Prints runs per 600 PA, the mean launch angle's
// change and, for Swing Path, runs per 600 PA per degree of mean launch angle: the size B4-SWPATH's C1 asks (MLB +3.8 runs per 600 PA
// per SD of hitters' mean launch angle, the SD about 4.7 degrees: about +0.81 a degree; Claude's default reading, R2.2e). Reads only.
// Usage: node tools/swingpath.js [--games=2000] [--seed=1]
'use strict';
const { loadCore } = require('./lib/load');
const V = require('./lib/value');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function main() {
  const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1');
  const B3 = loadCore();
  const at = (path, agg) => (p, kind) => { if (kind === 'hitter') p.sim = { bat: { swingPath: path, aggressiveness: agg } }; };
  const t0 = Date.now();
  const s = V.sample(B3, games, 'swingpath:' + seed, at(0, 0));
  const base = V.measure(B3, s, at(0, 0));
  const r2 = (x) => Math.round(x * 100) / 100;
  const per600 = (m) => (m.value - base.value) * 600, la = (m) => m.counts.la / m.counts.laN;
  const rate = (m, a, b) => 100 * m.counts[a] / m.counts[b];
  console.log('SWING.pathLA ' + r2(B3.tune.SWING.pathLA) + ', pathMiss fast ' + B3.tune.SWING.pathMiss.fast.join(' / ') + ', slow ' + B3.tune.SWING.pathMiss.slow.join(' / ') + '; ' + games + ' games, ' + base.n + ' plate appearances replayed; base mean LA ' + r2(la(base)));
  for (const [name, p, a] of [['Swing Path +1 SD (Lift)', 1, 0], ['Swing Path -1 SD (Ground-ball)', -1, 0], ['Aggressiveness +1 SD', 0, 1], ['Aggressiveness -1 SD', 0, -1]]) {
    const m = V.measure(B3, s, at(p, a)), d = la(m) - la(base);
    console.log('  ' + name.padEnd(32) + (per600(m) >= 0 ? '+' : '') + r2(per600(m)) + ' runs per 600 PA; mean LA ' + (d >= 0 ? '+' : '') + r2(d) + ' deg' +
      (p ? ' (' + r2(per600(m) / d) + ' runs a degree; target about +0.81)' : '') + '; zone swing ' + r2(rate(m, 'zsw', 'z') - rate(base, 'zsw', 'z')) + ', chase ' + r2(rate(m, 'ozsw', 'oz') - rate(base, 'ozsw', 'oz')) +
      ', whiff/swing ' + r2(rate(m, 'whiff', 'sw') - rate(base, 'whiff', 'sw')) + ' pts; BB ' + r2(rate(m, 'BB', 'pa') - rate(base, 'BB', 'pa')) + ', K ' + r2(rate(m, 'K', 'pa') - rate(base, 'K', 'pa')) + ' pts');
  }
  console.log('  ' + Math.round((Date.now() - t0) / 1000) + ' s');
}

if (require.main === module) main();
