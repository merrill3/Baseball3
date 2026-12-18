// R2.3j3c (phase2-r23.md 6.3 item 1b (b)): where the engine's pop-ups come from. node poptab.js ECACHE [--json=FILE] [--edges=...]
// Reads ECACHE/terms.tsv (point.js, under tweak.js): each ball in play's launch angle split into its terms:
//   base (SWING.attack + pathLA x Swing Path + the type's lift - the shape), lin (launchK x the where error: met under above 0),
//   curve (the cubic's part: launchCurveUnder under the ball, launchCurve over it), h (heightLA x the pitch's height off 2.55 ft),
//   dla (depthLA), n (the launch noise).
// Pop-ups are 50+ deg (the run ledger's group). For pop-ups and all balls in play: each term's mean; the met-under share; which term
// sent each pop-up up (its largest push above the term's league mean); and the pop-up share with each term held at its league mean
// (the counterfactual "without it"), with the curve at 0 too. By pitch type and by mapped depth fifth (MLB's edges). Measuring only.
'use strict';
const fs = require('fs');
const path = require('path');

const dir = process.argv[2];
const arg = (k, d) => { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; };
const E = (arg('edges', '-5,23.51,27.98,31.92,36.58,71.59')).split(',').map(Number);
const T = ['base', 'lin', 'curve', 'h', 'dla', 'n'];
const rows = fs.readFileSync(path.join(dir, 'terms.tsv'), 'utf8').trim().split('\n');
const head = rows.shift().split('\t'), ix = Object.fromEntries(head.map((k, i) => [k, i]));
const B = rows.map((l) => {
  const c = l.split('\t'), o = { la: +c[ix.la], ev: +c[ix.ev], type: c[ix.type], under: +c[ix.under], depth: c[ix.depth] === '' ? null : +c[ix.depth] };
  for (const k of T) o[k] = +c[ix[k]] || 0;
  return o;
});
const pct = (x) => (100 * x).toFixed(1);
const mean = (a, k) => a.reduce((s, o) => s + o[k], 0) / Math.max(1, a.length);
const M = Object.fromEntries(T.map((k) => [k, mean(B, k)]));
const pu = (o) => o.la >= 50;

function block(a, label) {
  const p = a.filter(pu), n = a.length;
  const r = { n, pu: p.length / Math.max(1, n), under: a.filter((o) => o.under).length / Math.max(1, n), puUnder: p.filter((o) => o.under).length / Math.max(1, p.length),
    means: Object.fromEntries(T.map((k) => [k, mean(p, k)])), allMeans: Object.fromEntries(T.map((k) => [k, mean(a, k)])), sent: {}, without: {} };
  // la is rounded to 0.1 and clamped (-80..89); the terms are unrounded, so a counterfactual reads la + (league mean - own term)
  for (const k of T) r.without[k] = a.filter((o) => o.la - o[k] + M[k] >= 50).length / Math.max(1, n);
  r.without.curve0 = a.filter((o) => o.la - o.curve >= 50).length / Math.max(1, n);
  for (const k of T) r.sent[k] = 0;
  for (const o of p) { let best = null, bv = -1e9; for (const k of T) { const v = o[k] - M[k]; if (v > bv) { bv = v; best = k; } } r.sent[best]++; }
  for (const k of T) r.sent[k] /= Math.max(1, p.length);
  console.log(label + ': ' + n + ' balls in play, pop-ups ' + pct(r.pu) + ' % (met under: all ' + pct(r.under) + ' %, pop-ups ' + pct(r.puUnder) + ' %)');
  console.log('   term means, pop-ups (all): ' + T.map((k) => k + ' ' + r.means[k].toFixed(1) + ' (' + r.allMeans[k].toFixed(1) + ')').join('  '));
  console.log('   sent up by (largest push over the league mean): ' + T.map((k) => k + ' ' + pct(r.sent[k])).join('  '));
  console.log('   pop-up share with the term at its league mean: ' + T.map((k) => k + ' ' + pct(r.without[k])).join('  ') + '  curve at 0 ' + pct(r.without.curve0));
  return r;
}

console.log('league means (all balls in play): ' + T.map((k) => k + ' ' + M[k].toFixed(2)).join('  '));
const O = { means: M, all: block(B, 'all'), type: {}, depth: [] };
for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) { const a = B.filter((o) => o.type === t); if (a.length) O.type[t] = block(a, t); }
const D = B.filter((o) => o.depth !== null);
if (D.length) for (let i = 0; i < 5; i++) {
  const a = D.filter((o) => (i === 0 || o.depth >= E[i]) && (i === 4 || o.depth < E[i + 1]));
  O.depth.push(Object.assign({ lo: E[i], hi: E[i + 1], of: a.length / D.length }, block(a, 'depth ' + E[i] + '..' + E[i + 1] + ' (' + pct(a.length / D.length) + ' %)')));
}
const j = arg('json', null); if (j) fs.writeFileSync(j, JSON.stringify(O, null, 1) + '\n');
