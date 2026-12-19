// R2.4c1 steps 1-2 (fork.md sections 3-4): MLB's bands and the head's numbers on 73-75 (and 91-93), with decidability.
//   node step12.js MLB_MEASURE_JSON LEDGER_DIR   (measure.js --json on cache v2; LEDGER_DIR has ledger-mlb2024..2026.json)
// -> out/bands.json, out/head.json, out/step12.md
'use strict';
const fs = require('fs'), path = require('path');
const { summarize } = require('./measure');
const { OUT, TARGETS, HELD, READ, ledgerVals, rawOf, headCut, armSeed, mean, sd } = require('./lib');
const [mlbFile, ledDir] = process.argv.slice(2);
const M = JSON.parse(fs.readFileSync(mlbFile, 'utf8'));
const LGM = {}; for (const y of ['2024', '2025', '2026']) LGM[y] = ledgerVals(JSON.parse(fs.readFileSync(path.join(ledDir, 'ledger-mlb' + y + '.json'), 'utf8')));
const bands = {};
for (const id of TARGETS.concat(HELD, READ)) {
  if (id === 'ifh_level') { bands[id] = { lo: 2.52, hi: 2.96, src: 'runningdefense.js table, 2024-25 (two seasons)', seasons: null }; continue; }
  if (id === 'ifh_slope') { bands[id] = { lo: 0.30, hi: 0.34, src: 'runningdefense.js: 0.30 end to end, 0.34 fitted (two seasons)', seasons: null }; continue; }
  if (id === 'runs') { bands[id] = { lo: 4.3, hi: 4.6, src: 'DESIGN.md section 7 (cache v2 has no score columns)', seasons: null }; continue; }
  if (/^lg_/.test(id)) {
    const s = ['2024', '2025', '2026'].map((y) => LGM[y][id]); if (!s.every(Number.isFinite)) continue;
    bands[id] = { lo: Math.min(0, ...s), hi: Math.max(0, ...s), src: 'each MLB season against the pooled weights, joined with 0', seasons: s, pooled: 0 }; continue;
  }
  const s = M.labels.map((l) => M.seasons[l][id]); if (!s.every(Number.isFinite)) continue;
  const p = M.pooled[id], se = M.se[id] || 0;
  bands[id] = { lo: Math.min(...s, p - se), hi: Math.max(...s, p + se), src: 'cache v2 2024-26 range, widened to pooled +- bootstrap SE', seasons: s, pooled: p, se };
}
for (const id in bands) { const b = bands[id]; b.centre = (b.lo + b.hi) / 2; b.half = (b.hi - b.lo) / 2; }
// the head
const cut = headCut();
const seeds = { fit: [73, 74, 75], fresh: [91, 92, 93] }, H = { cut, seeds: {}, fit: {}, fresh: {} };
for (const s of seeds.fit.concat(seeds.fresh)) H.seeds[s] = armSeed('head', s, cut);
const ids = Object.keys(H.seeds[73]).filter((k) => typeof H.seeds[73][k] === 'number');
for (const set of ['fit', 'fresh']) for (const id of ids) { const xs = seeds[set].map((s) => H.seeds[s][id]); H[set][id] = { mean: mean(xs), sd: sd(xs), se3: sd(xs) / Math.sqrt(3) }; }
// pooled bootstrap SE of the head on 73-75 (batter-seasons), and the binomial SE for ifh
const R = { seasons: {} }; for (const s of seeds.fit) Object.assign(R.seasons, rawOf('head', s).seasons);
const HB = summarize(R, { cut, boot: 200 });
const binom = (() => {
  const j = seeds.fit.map((s) => H.seeds[s]._ifh), sum = (L, k) => j.reduce((a, x) => a + x.L[L][k], 0);
  const p = (L) => sum(L, 'ifh') / sum(L, 'bip'), v = (L) => p(L) * (1 - p(L)) / sum(L, 'bip');
  return { ifh_level: 100 * Math.sqrt(v(50)), ifh_slope: 100 * Math.sqrt(v(70) + v(30)) / (j[0].L[70].ft - j[0].L[30].ft) };
})();
const dec = {};
for (const id of TARGETS.concat(HELD)) {
  const b = bands[id]; if (!b) continue;
  const se = Math.max(H.fit[id].se3, HB.se[id] || 0, binom[id] || 0);
  dec[id] = { se, half: b.half, powered: b.half >= 2 * se, miss: (H.fit[id].mean - b.centre) / b.half };
}
fs.writeFileSync(path.join(OUT, 'bands.json'), JSON.stringify(bands, null, 1) + '\n');
fs.writeFileSync(path.join(OUT, 'head.json'), JSON.stringify({ cut, fit: H.fit, fresh: H.fresh, bootSE: HB.se, binom, decidability: dec, seeds: Object.fromEntries(Object.entries(H.seeds).map(([s, m]) => [s, Object.fromEntries(Object.entries(m).filter(([k]) => k[0] !== '_'))])) }, null, 1) + '\n');
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const dp = (id) => (/^(avg|obp|slg|babip|bloop|weakfb)|babip_|^obp_|^slg_|earned/.test(id) ? 3 : /^(hr_la|hr_ld|hr_fb|lg_|hr$|gidp|dp$|roe|triples|errors|ifh_slope)/.test(id) ? 3 : 2);
let md = '# R2.4c1 steps 1-2: MLB\'s bands and the head (seeds 73-75; fresh 91-93)\n\nThe low tercile\'s fixed cut (the head\'s EV p90, 73-75): ' + cut + ' mph (MLB\'s own: ' + M.cut + ').\n\n';
md += '| id | MLB 2024 / 2025 / 2026 | band | head 73 / 74 / 75 | head mean (SD) | 91-93 mean | SE used | half-width | powered | std. miss |\n|---|---|---|---|---|---|---|---|---|---|\n';
for (const id of TARGETS.concat(HELD, READ)) {
  const b = bands[id], h = H.fit[id], d = dec[id]; if (!h) continue; const k = dp(id);
  md += '| `' + id + '` | ' + (b && b.seasons ? b.seasons.map((x) => f(x, k)).join(' / ') : '') + ' | ' + (b ? f(b.lo, k) + '–' + f(b.hi, k) : '') + ' | ' + seeds.fit.map((s) => f(H.seeds[s][id], k)).join(' / ') + ' | ' + f(h.mean, k) + ' (' + f(h.sd, k) + ') | ' + f(H.fresh[id].mean, k) + ' | ' + (d ? f(d.se, k + 1) : '') + ' | ' + (d ? f(d.half, k) : '') + ' | ' + (d ? (d.powered ? 'yes' : '**under**') : '') + ' | ' + (d ? f(d.miss, 2) : '') + ' |\n';
}
fs.writeFileSync(path.join(OUT, 'step12.md'), md);
console.log(md);
