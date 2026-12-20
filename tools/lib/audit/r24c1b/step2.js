// R2.4c1b step 2 (fork.md 3, 4.1, 5.1, 6.1, 9): MLB's side of every new measure and the head on 73-75: values, bands, the head's SE at
// this N, decidability per part, the residual weights (R_A, R_B, R_C) and part A's prototype means (protoA-means.json, from the head's
// own balls on 73-75). Writes out/head.json, out/protoA-means.json, out/step2.md.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const X = require('./lib');
const bl = require('./balls');
const SEEDS = [73, 74, 75];
const H = X.armMean('head', SEEDS);
const A_T = ['ev_95_105', 'ev_110p', 'gb_ev_95_105'], B_T = ['gb_pull', 'gb_ctr', 'gb_opp'], C_T = ['babip_ld', 'lg_liners'], C_CO = ['lg_hard_fb', 'doubles'];
const HELD = ['runs', 'hr', 'k_pct', 'bb_pct', 'doubles', 'triples', 'gidp', 'earned_share'];
const row = (k) => {
  const b = X.band(k), h = H.mean[k], se = X.headSE(H, k);
  return { id: k, lo: b && b.lo, hi: b && b.hi, centre: b && b.centre, half: b && b.half, head: h, se, under: b ? b.half < 2 * se : null, miss: b ? (h - b.centre) / b.half : null, inBand: b ? h >= b.lo && h <= b.hi : null };
};
const out = { seeds: SEEDS, targets: {}, held: {}, weights: {}, cells: {} };
for (const k of A_T.concat(B_T, C_T, C_CO)) out.targets[k] = row(k);
for (const k of HELD) out.held[k] = row(k);
// residual cells and weights (fork.md 4.1, 5.1, 6.1): w = max(half, 2 x head SE); cells with MLB pooled share < 0.05 % left out (A)
const M = X.mlb(), Mf = bl.flat(M.pooled);
function cellSet(keys, keep) {
  const o = [];
  for (const k of keys) { const b = X.band(k); if (!b || !keep(k, Mf[k])) continue; const se = X.headSE(H, k); o.push({ id: k, centre: b.centre, half: b.half, lo: b.lo, hi: b.hi, w: Math.max(b.half, 2 * se), head: H.mean[k], se, under: b.half < 2 * se }); }
  return o;
}
out.cells.A = cellSet(Array.from({ length: 60 }, (_, i) => 'evh_' + i), (k, v) => X.fin(v) && v >= 0.05);
out.cells.B = cellSet(Array.from({ length: 13 }, (_, i) => ['gbP_' + i, 'gbO_' + i]).flat(), (k, v) => X.fin(v));
out.cells.C = cellSet(Array.from({ length: 21 }, (_, i) => 'ldR_' + i), (k, v) => X.fin(v) && M.pooled.ldN[+k.split('_')[1]] >= 100);
const resid = (cells, m) => cells.reduce((s, c) => s + ((m[c.id] - c.centre) / c.w) ** 2, 0);
out.resid = { A: resid(out.cells.A, H.mean), B: resid(out.cells.B, H.mean), C: resid(out.cells.C, H.mean) };
// part A's prototype means: the head's mean EV by LA group over its balls in play on 73-75 (the side files kept by batch.js)
const sum = [0, 0, 0, 0], n = [0, 0, 0, 0];
for (const s of SEEDS) {
  const lines = zlib.gunzipSync(fs.readFileSync(path.join(process.env.C1B_KEEP || '/root/c1b/keep', 'head', 's' + s + '.balls.tsv.gz'))).toString().split('\n');
  for (let i = 1; i < lines.length; i++) { if (!lines[i]) continue; const v = lines[i].split('\t'), ev = +v[3], la = +v[4]; const g = la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3; sum[g] += ev; n[g]++; }
}
const PM = { m: sum.map((x, i) => Math.round(x / n[i] * 100) / 100), mAll: Math.round(sum.reduce((a, b) => a + b, 0) / n.reduce((a, b) => a + b, 0) * 100) / 100, n, src: 'the head on 73-75: mean EV by LA group < 10 / 10-25 / 25-50 / 50+ over its fair balls in play (run.js side files); fork.md 4.3' };
fs.writeFileSync(path.join(X.OUT, 'protoA-means.json'), JSON.stringify(PM, null, 1) + '\n');
out.protoA = PM;
out.head = H.mean; out.headPer = H.per;
fs.writeFileSync(path.join(X.OUT, 'head.json'), JSON.stringify(out) + '\n');
// the report table
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
const dg = (k) => (/^(babip|lg_|earned|avg|obp|slg)/.test(k) ? 3 : /^(hr|doubles|triples|gidp|runs)$/.test(k) ? 3 : 2);
let md = '# R2.4c1b step 2: MLB (cache v2, 2024–26) and the head (seeds 73–75)\n\n';
md += '| part | target | MLB band | head (SE) | powered | std. miss |\n|---|---|---|---|---|---|\n';
const part = (k) => (A_T.indexOf(k) >= 0 ? 'A' : B_T.indexOf(k) >= 0 ? 'B' : C_T.indexOf(k) >= 0 ? 'C' : 'C co');
for (const k in out.targets) { const r = out.targets[k], d = dg(k); md += `| ${part(k)} | \`${k}\` | ${f(r.lo, d)}–${f(r.hi, d)} | ${f(r.head, d)} (${f(r.se, d + 1)}) | ${r.under ? '**under**' : 'yes'} | ${f(r.miss, 1)} |\n`; }
md += '\n**Held:** ' + HELD.map((k) => { const r = out.held[k], d = dg(k); return `${k} ${f(r.head, d)} (${f(r.lo, d)}–${f(r.hi, d)})`; }).join(', ') + '\n\n';
md += `**Residuals at the head:** R_A ${f(out.resid.A, 1)} over ${out.cells.A.length} cells (${out.cells.A.filter((c) => c.under).length} under-powered), R_B ${f(out.resid.B, 1)} over ${out.cells.B.length}, R_C ${f(out.resid.C, 1)} over ${out.cells.C.length}.\n\n`;
md += `**Part A's prototype means (protoA-means.json):** m = ${PM.m.join(' / ')} mph by LA group, m_all ${PM.mAll}.\n\n`;
// the histogram, MLB against the head, by LA group (shares of balls in play)
const EVL = ['<50'].concat(bl.EVB.slice(0, -1).map((e, i) => e + '–' + bl.EVB[i + 1]), ['115+']);
md += '## Exit speed by LA group: % of balls in play, MLB / head\n\n| mph | < 10 | 10–25 | 25–50 | 50+ |\n|---|---|---|---|---|\n';
for (let i = 0; i < 15; i++) md += `| ${EVL[i]} | ` + [0, 1, 2, 3].map((g) => `${f(Mf['evh_' + (g * 15 + i)], 2)} / ${f(H.mean['evh_' + (g * 15 + i)], 2)}`).join(' | ') + ' |\n';
fs.writeFileSync(path.join(X.OUT, 'step2.md'), md);
console.log(md);
