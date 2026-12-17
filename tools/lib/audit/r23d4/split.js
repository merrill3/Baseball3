'use strict';
// R2.3d4 (Claude's default design, from tools/swingpath.js): Lift +1 SD and Ground-ball -1 SD against 0 in paired replays
// (tools/lib/value.js), with each side's run change split by how the plate appearance ended: strikeouts, walks (BB and HBP),
// and balls in play by type (Statcast's bands: ground < 10 deg, line 10-25, fly 25-50, pop-up > 50) x outcome (out, 1B,
// 2B/3B, HR, error), fly balls also by distance band (feet, from B3.ball.flight in the standard park with no carry draws:
// where it lands, at the wall if it hits it, 350+ for a home run). Reads only; --set changes B3.tune for a sweep's point.
// Usage: node split.js [--games=2000] [--seed=1] [--set=SWING.attack=13.5 ...] [--json=FILE]
const fs = require('fs');
const { loadCore } = require('../../load');
const V = require('../../value');

const args = process.argv.slice(2);
const arg = (k, d) => { const a = args.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1');
const B3 = loadCore();
const sets = args.filter((s) => s.startsWith('--set=')).map((s) => s.slice(6));
for (const s of sets) {
  const [path, val] = s.split('='); const keys = path.split('.'); let o = B3.tune;
  for (const k of keys.slice(0, -1)) o = o[k];
  o[keys[keys.length - 1]] = Number(val);
}

function band(e) {
  const f = B3.ball.flight({ ev: e.ev, la: e.la, sp: e.sp });
  if (f.hr) return '350+';
  const r = f.wall ? f.fence : f.land ? f.land.r : 0;
  return r < 250 ? '<250' : r < 300 ? '250-300' : r < 350 ? '300-350' : '350+';
}
function cat(pa, x) {
  if (!pa) return 'other (no PA end)';
  if (pa.res === 'K') return 'K';
  if (pa.res === 'BB' || pa.res === 'HBP' || pa.res === 'IBB') return 'BB/HBP';
  if (!x || !pa.bb) return 'other ' + pa.res;
  const t = x.la < 10 ? 'ground' : x.la < 25 ? 'line' : x.la <= 50 ? 'fly' : 'popup';
  const o = pa.res === 'HR' ? 'HR' : pa.res === '1B' ? '1B' : pa.res === '2B' || pa.res === '3B' ? '2B/3B' : pa.res === 'E' ? 'E' : 'out';
  return t + (t === 'fly' ? ' ' + band(x) : '') + ' ' + o;
}

const at = (path) => (p, kind) => { if (kind === 'hitter') p.sim = { bat: { swingPath: path, aggressiveness: 0 } }; };
const t0 = Date.now();
const s = V.sample(B3, games, 'swingpath:' + seed, at(0));
function run(path) {
  const by = {};
  const m = V.measure(B3, s, at(path), { onPA: (n, pa, x, v) => { const c = cat(pa, x); const b = by[c] || (by[c] = [0, 0]); b[0] += v; b[1]++; } });
  return { m, by, la: m.counts.la / m.counts.laN };
}
const base = run(0), L = run(1), G = run(-1);
const N = base.m.n, r2 = (x) => Math.round(x * 100) / 100;
const per600 = (r) => (r.m.value - base.m.value) * 600;
const worth = (per600(L) - per600(G)) / (L.la - G.la) * 4.7;
const out = { sets, games, seed, n: N, baseLA: base.la, baseRunsPerPA: base.m.value, lift: { runs: per600(L), dLA: L.la - base.la }, ground: { runs: per600(G), dLA: G.la - base.la },
  worth, liftSide: per600(L) / (L.la - base.la) * 4.7, split: {} };
const cats = [...new Set([...Object.keys(base.by), ...Object.keys(L.by), ...Object.keys(G.by)])].sort();
for (const c of cats) {
  const b = base.by[c] || [0, 0], l = L.by[c] || [0, 0], g = G.by[c] || [0, 0];
  out.split[c] = { base: b[1] / N * 600, value: b[1] ? b[0] / b[1] : 0, liftN: (l[1] - b[1]) / N * 600, liftRuns: (l[0] - b[0]) / N * 600, groundN: (g[1] - b[1]) / N * 600, groundRuns: (g[0] - b[0]) / N * 600 };
}
console.log((sets.join(' ') || 'today\'s settings') + '; seed ' + seed + ', ' + games + ' games, ' + N + ' PA; base mean LA ' + r2(base.la));
console.log('  Lift +1 SD ' + r2(out.lift.runs) + ' runs/600 PA, dLA ' + r2(out.lift.dLA) + '; Ground-ball -1 SD ' + r2(out.ground.runs) + ', dLA ' + r2(out.ground.dLA) + '; worth ' + r2(worth) + ' per 4.7 deg (Lift side ' + r2(out.liftSide) + ')');
console.log('  ' + 'category'.padEnd(26) + 'per 600'.padStart(8) + ' run val' + '  Lift: dN   dRuns' + ' | Ground: dN  dRuns');
for (const c of cats) {
  const x = out.split[c];
  console.log('  ' + c.padEnd(26) + x.base.toFixed(2).padStart(8) + x.value.toFixed(3).padStart(8) + x.liftN.toFixed(2).padStart(10) + x.liftRuns.toFixed(2).padStart(8) + ' |' + x.groundN.toFixed(2).padStart(9) + x.groundRuns.toFixed(2).padStart(7));
}
console.log('  ' + Math.round((Date.now() - t0) / 1000) + ' s');
const j = arg('json'); if (j) fs.writeFileSync(j, JSON.stringify(out, null, 1));
