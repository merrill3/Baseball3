// R2.3j3m summary: reads out/runs/ARM-SEED.json (run.js) and out/mlb.json (mlb.js); prints the tables and writes out/summary.txt.
// Rules as fork.md. SE of an arm value = SD over the three seeds / sqrt(3) (max with the binomial SE of the pooled count);
// SE of a difference = SD of the paired seed differences / sqrt(3) (common random numbers); the share a part removes =
// (comb - arm) / (comb - head), SE by the delta method on the paired differences (the head's denominator treated as fixed-ratio of its own SE).
'use strict';
const fs = require('fs'), path = require('path');
const dir = path.join(__dirname, 'out/runs'), SEEDS = [55, 56, 57];
const B3 = require('/home/user/Baseball3/tools/lib/load').loadCore();
const ft = {}; for (const L of [30, 50, 70]) ft[L] = B3.ratings.inputs({ id: 'x', ratings: { speed: L } }).run.speed;
const dft = ft[70] - ft[30];
const R = {}; for (const f of fs.readdirSync(dir)) { const m = /^(.*)-(\d+)\.json$/.exec(f); if (m) (R[m[1]] = R[m[1]] || {})[m[2]] = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')); }
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length, sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1)); };
const stat = (a) => ({ m: mean(a), se: sd(a) / Math.sqrt(a.length), v: a });
const per = (arm, f) => SEEDS.map((s) => f(R[arm][s]));
const lvl = (k) => (r) => 100 * r.L[50].ifh / r.L[50]['bip_' + k];
const slope = (k) => (r) => (100 * r.L[70].ifh / r.L[70]['bip_' + k] - 100 * r.L[30].ifh / r.L[30]['bip_' + k]) / dft;
const band = (r) => { let n = 0; for (const k in r.L[50].cells) { const ev = k.split('|')[0]; if (ev === '70' || ev === '75' || ev === '80' || ev === '85') n += r.L[50].cells[k]; } return 100 * n / r.L[50].fair; };
const dp = (r) => 100 * r.L[50].dp / r.L[50].bip_in;
const runs = (r) => r.L[50].runs / r.L[50].g;
const M = { lvl_out: lvl('out'), lvl_in: lvl('in'), slope_out: slope('out'), slope_in: slope('in'), band, dp, runs };
const arms = Object.keys(R).filter((a) => Object.keys(R[a]).length === 3);
const out = [];
const P = (s) => { out.push(s); console.log(s); };
P('Speed ft/s: ' + [30, 50, 70].map((L) => L + ' ' + ft[L].toFixed(2)).join(', ') + '; games a cell ' + R.comb[55].games + ', seeds 55-57');
P('\n== Arms (mean +- SE over 3 seeds). lvl = infield hits % of balls in play at Speed 50 (out: HBP, CI out; in: counted in); slope = points a ft/s, 70 vs 30; band = 70-90 mph grounders % of fair balls; dp = DP % of bip_in; runs a team-game (away lineup at 50)');
P('arm'.padEnd(14) + ['lvl_out', 'lvl_in', 'slope_out', 'slope_in', 'band', 'dp', 'runs'].map((x) => x.padStart(14)).join(''));
const order = ['head', 'comb', 'alloff', 'alloff_ball'].concat(arms.filter((a) => /^no_/.test(a)).sort());
const S = {};
for (const a of order) { if (!R[a]) continue; S[a] = {}; let line = a.padEnd(14); for (const k in M) { S[a][k] = stat(per(a, M[k])); line += (S[a][k].m.toFixed(k.startsWith('slope') ? 3 : 2) + '+-' + S[a][k].se.toFixed(k.startsWith('slope') ? 3 : 2)).padStart(14); } P(line); }
const diff = (a, b, k) => stat(SEEDS.map((_, i) => S[a][k].v[i] - S[b][k].v[i]));
P('\n== Paired differences from comb (arm - comb), SE of the paired difference; share removed = (comb - arm) / (comb - head), against comb - head: ' +
  ['lvl_out', 'lvl_in', 'slope_out', 'slope_in', 'band'].map((k) => k + ' ' + (S.comb[k].m - S.head[k].m).toFixed(3)).join(', '));
P('arm'.padEnd(14) + ['lvl_out', 'lvl_in', 'slope_out', 'slope_in', 'band'].map((x) => (x + ' d').padStart(16) + ' (share)'.padStart(10)).join(''));
const SHARE = {};
for (const a of order.filter((x) => /^no_/.test(x) || x === 'alloff' || x === 'alloff_ball')) {
  let line = a.padEnd(14); SHARE[a] = {};
  for (const k of ['lvl_out', 'lvl_in', 'slope_out', 'slope_in', 'band']) {
    const d = diff(a, 'comb', k), den = S.comb[k].m - S.head[k].m, sh = -d.m / den; SHARE[a][k] = { sh, se: d.se / Math.abs(den), d: d.m, dse: d.se };
    line += ((d.m >= 0 ? '+' : '') + d.m.toFixed(3) + '+-' + d.se.toFixed(3)).padStart(16) + ((sh * 100).toFixed(0) + '%').padStart(10);
  }
  P(line);
}
P('\nGrows the band (back-off lowers it by >= 1 point and >= 2 SE): ' + order.filter((a) => SHARE[a] && /^no_/.test(a) && SHARE[a].band.d <= -1 && -SHARE[a].band.d >= 2 * SHARE[a].band.dse).join(', ') || 'none');
// (a): cells
const mlb = JSON.parse(fs.readFileSync(path.join(__dirname, 'out/mlb.json'), 'utf8'));
const pool = (arm) => { const c = {}; let fair = 0; for (const s of SEEDS) { const r = R[arm][s].L[50]; fair += r.fair; for (const k in r.cells) c[k] = (c[k] || 0) + r.cells[k]; } return { cells: c, fair }; };
const E = { head: pool('head'), comb: pool('comb') }, MM = { cells: mlb.cells, fair: mlb.fair };
const bins = ['u60'].concat(Array.from({ length: 10 }, (_, i) => String(60 + 5 * i)), ['110+']);
const sum = (X, f) => { let n = 0; for (const k in X.cells) if (f(k.split('|'))) n += X.cells[k]; return 100 * n / X.fair; };
P('\n== (a) Grounders (la < 10) as % of fair balls in play, by exit speed bin (5 mph) x direction (all launch bands): MLB | head | comb');
P('bin'.padEnd(6) + ['pull', 'ctr', 'opp', 'all'].map((d) => d.padStart(24)).join(''));
for (const b of bins) { let line = b.padEnd(6); for (const d of ['pull', 'ctr', 'opp', 'all']) line += [MM, E.head, E.comb].map((X) => sum(X, (p) => p[0] === b && (d === 'all' || p[2] === d)).toFixed(2)).join(' | ').padStart(24); P(line); }
P('total'.padEnd(6) + ['pull', 'ctr', 'opp', 'all'].map((d) => [MM, E.head, E.comb].map((X) => sum(X, (p) => d === 'all' || p[2] === d).toFixed(2)).join(' | ').padStart(24)).join(''));
P('\nBy launch band (all speeds, all directions): MLB | head | comb');
for (const l of ['a<-10', 'b-10..0', 'c0..10']) P(l.padEnd(10) + [MM, E.head, E.comb].map((X) => sum(X, (p) => p[1] === l).toFixed(2)).join(' | '));
P('\n70-90 mph band, by direction (% of fair balls): MLB | head | comb');
for (const d of ['pull', 'ctr', 'opp']) P(d.padEnd(6) + [MM, E.head, E.comb].map((X) => sum(X, (p) => ['70', '75', '80', '85'].indexOf(p[0]) >= 0 && p[2] === d).toFixed(2)).join(' | '));
P('\nMLB band 70-90 by season: ' + Object.keys(mlb.bySeason).sort().map((y) => y + ' ' + (100 * mlb.bySeason[y].band7090 / mlb.bySeason[y].fair).toFixed(2)).join(', '));
const f1 = (k) => S.comb[k].m / S.head[k].m;
P('comb / head: lvl_out ' + f1('lvl_out').toFixed(2) + ', slope_out ' + f1('slope_out').toFixed(2));
P('\nMLB references (runningdefense.js REAL, FanGraphs + Savant 2024-25): infield hits 2.10 / 2.28 / 2.51 / 3.07 / 3.58 % of bip at 24.86 / 25.97 / 26.96 / 27.96 / 28.85 ft/s (end-to-end slope 0.30; fitted 0.34).');
fs.writeFileSync(path.join(__dirname, 'out/summary.txt'), out.join('\n') + '\n');
fs.writeFileSync(path.join(__dirname, 'out/summary.json'), JSON.stringify({ S: Object.fromEntries(Object.entries(S).map(([a, o]) => [a, Object.fromEntries(Object.entries(o).map(([k, v]) => [k, { m: v.m, se: v.se }]))])), SHARE }));
