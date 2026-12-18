'use strict';
// R2.3k1b item (b): where the engine's gap to MLB's matched share comes from, on the same formula and H3's definition (formH3).
// Usage: node tools/lib/audit/r23k1b/analyse.js --mlb=TABLE.json --engine=TABLE.json [--json=FILE]
// (tables from mlb.js --table and engine.js --table: per different-type pair, its key and the eight term gaps, inches).
// One at a time, per ordered type pair: the engine's term (r release, l plate spot, b induced break, g gravity / speed; x' and z apart)
// set to MLB's mean gap (offset) or scaled to MLB's SD around its own mean (spread); the matched share of different-type pairs re-read
// on the engine's own pair mix. Then the pair mix itself: the engine's per-pair matched shares on MLB's mix, and MLB's on the engine's.
const fs = require('fs');
const C = require('./common');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const NAMES = ['rx', 'rz', 'lx', 'lz', 'bx', 'bz', 'gx', 'gz'];

function stats(tab) {
  const by = new Map();
  tab.keys.forEach((k, i) => { let o = by.get(k); if (!o) { o = { n: 0, s: new Float64Array(8), q: new Float64Array(8), m: 0 }; by.set(k, o); } const g = tab.G[i]; o.n++; for (let j = 0; j < 8; j++) { o.s[j] += g[j]; o.q[j] += g[j] * g[j]; } if (Math.hypot(g[0] + g[2] + g[4] + g[6], g[1] + g[3] + g[5] + g[7]) <= C.CUT[0]) o.m++; });
  const out = {}; for (const [k, o] of by) { const mean = Array.from(o.s, (v) => v / o.n); out[k] = { n: o.n, matched: o.m / o.n, mean, sd: Array.from(o.q, (v, j) => Math.sqrt(Math.max(1e-9, v / o.n - mean[j] ** 2))) }; }
  return out;
}

function main() {
  const M = JSON.parse(fs.readFileSync(arg('mlb'))), E = JSON.parse(fs.readFileSync(arg('engine')));
  const sm = stats(M), se = stats(E), both = (k) => sm[k] && se[k] && sm[k].n >= 300;
  const mixE = {}, mixM = {}; for (const k in se) if (both(k)) mixE[k] = se[k].n; for (const k in sm) if (both(k)) mixM[k] = sm[k].n;
  const base = C.cfShare(E, null, mixE), baseM = C.cfShare(M, null, mixM);
  const res = { note: 'matched share of different-type pairs, formH3; pairs present on both sides (MLB n >= 300)', engine: C.sig(base), mlb: C.sig(baseM), offset: {}, spread: {}, groups: {}, mix: {} };
  // Each term alone.
  NAMES.forEach((nm, j) => {
    res.offset[nm] = C.sig(C.cfShare(E, (k, g) => { if (!both(k)) return g; const h = g.slice(); h[j] = g[j] - se[k].mean[j] + sm[k].mean[j]; return h; }, mixE) - base);
    res.spread[nm] = C.sig(C.cfShare(E, (k, g) => { if (!both(k)) return g; const h = g.slice(); h[j] = se[k].mean[j] + (g[j] - se[k].mean[j]) * sm[k].sd[j] / se[k].sd[j]; return h; }, mixE) - base);
  });
  // Groups of terms: both of a term's axes, offset and spread together; and every term at once.
  const grp = (js, off, spr) => C.cfShare(E, (k, g) => { if (!both(k)) return g; const h = g.slice(); for (const j of js) { let v = g[j]; if (spr) v = se[k].mean[j] + (v - se[k].mean[j]) * sm[k].sd[j] / se[k].sd[j]; if (off) v = v - se[k].mean[j] + sm[k].mean[j]; h[j] = v; } return h; }, mixE) - base;
  for (const [nm, js] of Object.entries({ release: [0, 1], spot: [2, 3], break: [4, 5], gravity: [6, 7], all: [0, 1, 2, 3, 4, 5, 6, 7] })) res.groups[nm] = { offset: C.sig(grp(js, true, false)), spread: C.sig(grp(js, false, true)), both: C.sig(grp(js, true, true)) };
  // The pair mix: the engine's per-pair matched shares weighted by MLB's mix, and MLB's by the engine's.
  res.mix.engine_on_mlb_mix = C.sig(C.cfShare(E, null, mixM)); res.mix.mlb_on_engine_mix = C.sig(C.cfShare(M, null, mixE));
  // MLB with the release gap removed (the engine's release is one point for every type).
  res.mlb_release_zero = C.sig(C.cfShare(M, (k, g) => { const h = g.slice(); h[0] = 0; h[1] = 0; return h; }, mixM));
  // The main pairs: share of the engine's / MLB's different-type pairs, matched, and each term's mean gap (x', z) on both sides.
  const keys = Object.keys(se).filter(both).sort((a, b) => se[b].n + sm[b].n * mixE.__ - (se[a].n)).sort((a, b) => (sm[b].n / M.keys.length + se[b].n / E.keys.length) - (sm[a].n / M.keys.length + se[a].n / E.keys.length));
  res.pairs = keys.slice(0, 16).map((k) => ({ pair: k, share_e: C.sig(se[k].n / E.keys.length), share_m: C.sig(sm[k].n / M.keys.length), matched_e: C.sig(se[k].matched), matched_m: C.sig(sm[k].matched),
    mean_e: se[k].mean.map(C.sig), mean_m: sm[k].mean.map(C.sig), sd_e: se[k].sd.map(C.sig), sd_m: sm[k].sd.map(C.sig) }));
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  console.log(JSON.stringify(Object.assign({}, res, { pairs: undefined }), null, 1));
  console.log('pair      sh_e  sh_m  mt_e  mt_m | mean gap e/m (in): rel x,z | spot x,z | break x,z | grav z || sd e/m spot x,z');
  for (const p of res.pairs) console.log(p.pair.padEnd(7), p.share_e.toFixed(3), p.share_m.toFixed(3), p.matched_e.toFixed(3), p.matched_m.toFixed(3), '|',
    [0, 1, 2, 3, 4, 5, 7].map((j) => p.mean_e[j].toFixed(1) + '/' + p.mean_m[j].toFixed(1)).join(' '), '||', [2, 3].map((j) => p.sd_e[j].toFixed(1) + '/' + p.sd_m[j].toFixed(1)).join(' '));
}
main();
