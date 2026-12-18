// R2.3j3c (phase2-r23.md 6.3 item 1b (c)): fit SWING.depthLA offline. node fitla.js ECACHE MLBMIX.json [--lambda=0.05] [--json=FILE]
// ECACHE/terms.tsv (point.js) gives each ball in play's mapped depth and launch angle (with the point's own depthLA, the dla column).
// The curve's knots sit at MLB's balls-in-play depth fifths' edges (MLBMIX.json's edges, mix.js); each ball's new launch angle is its
// launch angle - its own dla + the new curve at its depth, so the fit is linear: the five fifths' mean launch angle set to MLB's, with
// a small penalty (lambda) on the curve's second differences for the sixth degree of freedom. Measuring only (Claude's defaults: the
// mean by fifth as the target, not the whole distribution; a ball's depth, direction and exit speed held as played).
'use strict';
const fs = require('fs');
const path = require('path');

const dir = process.argv[2], mlb = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const lambda = parseFloat(arg('lambda', '0.05')), cu = parseFloat(arg('cu', '1')), tg = parseFloat(arg('tg', '0'));
// --cu=R: the under-side curve scaled by R offline (curve is linear in launchCurveUnder; a ball met under carries curve = lift - lin),
// exit speed and the rest held as played. --tg=N: team-games, to print the predicted mix a team-game (offline, after the new curve).
const E = mlb.edges, tgt = mlb.depth.map((b) => b.la);
const rows = fs.readFileSync(path.join(dir, 'terms.tsv'), 'utf8').trim().split('\n');
const head = rows.shift().split('\t'), ix = Object.fromEntries(head.map((k, i) => [k, i]));
const B = rows.map((l) => l.split('\t')).filter((c) => c[ix.depth] !== '').map((c) => ({ d: +c[ix.depth], ev: +c[ix.ev], la: +c[ix.la] - (+c[ix.dla] || 0) + (+c[ix.under] ? (+c[ix.curve]) * (cu - 1) : 0) }));
const K = E.length; // knots at the edges
const basis = (x) => { const w = new Array(K).fill(0); if (x <= E[0]) { w[0] = 1; return w; } if (x >= E[K - 1]) { w[K - 1] = 1; return w; }
  let i = 1; while (E[i] < x) i++; const t = (x - E[i - 1]) / (E[i] - E[i - 1]); w[i - 1] = 1 - t; w[i] = t; return w; };
const fifth = (x) => { for (let i = 1; i < 5; i++) if (x < E[i]) return i - 1; return 4; };
const W = Array.from({ length: 5 }, () => new Array(K).fill(0)), m0 = new Array(5).fill(0), n = new Array(5).fill(0);
for (const o of B) { const f = fifth(o.d), w = basis(o.d); n[f]++; m0[f] += o.la; for (let k = 0; k < K; k++) W[f][k] += w[k]; }
for (let f = 0; f < 5; f++) { m0[f] /= n[f]; for (let k = 0; k < K; k++) W[f][k] /= n[f]; }
// normal equations: (W'W + lambda D'D) x = W'(tgt - m0)
const A = Array.from({ length: K }, () => new Array(K).fill(0)), b = new Array(K).fill(0), r = tgt.map((t, f) => t - m0[f]);
for (let f = 0; f < 5; f++) for (let i = 0; i < K; i++) { b[i] += W[f][i] * r[f]; for (let j = 0; j < K; j++) A[i][j] += W[f][i] * W[f][j]; }
for (let i = 1; i + 1 < K; i++) { const d = [[i - 1, 1], [i, -2], [i + 1, 1]]; for (const [p, a] of d) for (const [q, c] of d) A[p][q] += lambda * a * c; }
// solve (Gauss)
const M = A.map((row, i) => row.concat([b[i]]));
for (let c = 0; c < K; c++) { let p = c; for (let i = c + 1; i < K; i++) if (Math.abs(M[i][c]) > Math.abs(M[p][c])) p = i; [M[c], M[p]] = [M[p], M[c]];
  for (let i = 0; i < K; i++) if (i !== c) { const f = M[i][c] / M[c][c]; for (let j = c; j <= K; j++) M[i][j] -= f * M[c][j]; } }
const deg = M.map((row, i) => Math.round(row[K] / row[i] * 100) / 100);
const fit = W.map((w, f) => m0[f] + w.reduce((s, x, k) => s + x * deg[k], 0));
const mean = B.reduce((s, o) => s + o.la, 0) / B.length, meanNew = B.reduce((s, o) => s + o.la + basis(o.d).reduce((a, x, k) => a + x * deg[k], 0), 0) / B.length;
console.log('balls in play with depth ' + B.length + '; lambda ' + lambda);
console.log('  knots (in) ' + E.join(' / '));
console.log('  depthLA deg ' + deg.join(' / '));
console.log('  mean LA by fifth, before (no depthLA): ' + m0.map((x) => x.toFixed(2)).join(' / '));
console.log('  after (offline): ' + fit.map((x) => x.toFixed(2)).join(' / ') + '   MLB ' + tgt.map((x) => x.toFixed(2)).join(' / '));
console.log('  overall mean LA ' + mean.toFixed(2) + ' -> ' + meanNew.toFixed(2) + ' (MLB ' + mlb.all.la.toFixed(2) + ')');
const grp = (ev, la) => la < 10 ? (ev < 90 ? 0 : 1) : la < 25 ? 2 : la < 50 ? (ev < 95 ? 3 : 4) : 5;
const mixOf = (f) => { const c = new Array(6).fill(0); for (const o of B) c[grp(o.ev, f(o))]++; return c.map((x) => tg ? (x / tg).toFixed(3) : (100 * x / B.length).toFixed(1)); };
const nm = 'softGB hardGB LD softFB hardFB PU'.split(' ');
console.log('  mix ' + (tg ? 'a team-game' : '%') + ' (offline; ' + nm.join(' ') + '): no depthLA ' + mixOf((o) => o.la).join(' ') + ' | with the fit ' +
  mixOf((o) => o.la + basis(o.d).reduce((a, x, k) => a + x * deg[k], 0)).join(' '));
const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify({ at: E, deg }) + '\n');
