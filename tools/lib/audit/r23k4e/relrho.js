'use strict';
// R2.3k4e step (i) (phase2-r23.md 6.3 item 3h; state.md 315): rho, the correlation of one pitcher's offsets across his types, from
// cache v2, per axis, with the sampling noise taken out. Measured before anything is fitted. Usage:
//   node tools/lib/audit/r23k4e/relrho.js --cache=DIR [--years=2024,2025,2026] [--json=FILE]
// PRE-SET (Claude's defaults, written before the first number was read):
// - Units as r23k4d/relsd.js: pitcher x season x type with 30+ pitches of the type and 30+ four-seamers that season; x mirrored for
//   a left-hander (+ = glove side), z up, inches; types folded as k1b's common.js. An offset d = mean(type) - mean(FF).
// - Two kinds, each its own rho: the release (release_pos_x / _z: the build's PITCH.relType offsets) and the plate spot (plate_x /
//   plate_z: the build's CPU.pitch.spotSd offsets). The build links each kind with its own measured rho (the packet's "rho per
//   axis", read per kind); option not taken: the release's rho for both.
// - rho over every pair of non-FF types of one pitcher-season, each offset centred on its type's (season) mean, pooled:
//   rho = (Sab - Nab) / sqrt((Saa - Naa)(Sbb - Nbb)), S the sums of products, N their sampling-noise expectation: both offsets
//   share the four-seamer's mean, so Nab = sum of var_FF / n_FF; Naa = sum of var_A / n_A + var_FF / n_FF (and Nbb alike).
//   The raw r (no correction) beside it. Per season, then the three seasons' mean (the build's input).
const fs = require('fs');
const cache = require('../cache');
const C = require('../r23k1b/common');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const MIN = 30, TY = C.TY, KINDS = { rel: ['release_pos_x', 'release_pos_z'], spot: ['plate_x', 'plate_z'] };

async function season(dir, year) {
  const U = new Map(); // pitcher -> [type] -> { n, s: [rel x, rel z, spot x, spot z], q: [...] }
  await cache.each(dir, (r) => {
    const t = C.typeIndex(r.pitch_type);
    if (t < 0) return;
    const v = [r.release_pos_x, r.release_pos_z, r.plate_x, r.plate_z];
    if (!v.every((x) => x !== null && Number.isFinite(x))) return;
    const m = r.p_throws === 'L' ? -1 : 1; v[0] *= 12 * m; v[1] *= 12; v[2] *= 12 * m; v[3] *= 12;
    let p = U.get(r.pitcher); if (!p) { p = []; U.set(r.pitcher, p); }
    let u = p[t]; if (!u) u = p[t] = { n: 0, s: [0, 0, 0, 0], q: [0, 0, 0, 0] };
    u.n++; for (let k = 0; k < 4; k++) { u.s[k] += v[k]; u.q[k] += v[k] * v[k]; }
  }, { years: [year], cols: ['pitcher', 'p_throws', 'pitch_type', 'release_pos_x', 'release_pos_z', 'plate_x', 'plate_z'] });
  // per unit: offset d[k] and its noise var e[k] (own mean's var/n), plus the FF mean's var/n f[k]
  const rows = []; // { p, t, d[4], e[4], f[4] }
  const tm = {}; // type -> sums for the season mean
  for (const [pid, p] of U) {
    const F = p[0]; if (!F || F.n < MIN) continue;
    const mf = F.s.map((s) => s / F.n), vf = F.q.map((q, k) => Math.max(0, q / F.n - mf[k] ** 2) / F.n);
    for (let t = 1; t < TY.length; t++) {
      const a = p[t]; if (!a || a.n < MIN) continue;
      const ma = a.s.map((s) => s / a.n), va = a.q.map((q, k) => Math.max(0, q / a.n - ma[k] ** 2) / a.n);
      const d = ma.map((x, k) => x - mf[k]);
      rows.push({ p: pid, t, d, e: va, f: vf });
      const o = tm[t] || (tm[t] = { n: 0, s: [0, 0, 0, 0] }); o.n++; for (let k = 0; k < 4; k++) o.s[k] += d[k];
    }
  }
  const mu = {}; for (const t in tm) mu[t] = tm[t].s.map((s) => s / tm[t].n);
  const by = new Map(); for (const r of rows) { let o = by.get(r.p); if (!o) { o = []; by.set(r.p, o); } o.push(r); }
  const acc = [0, 1, 2, 3].map(() => ({ sab: 0, saa: 0, sbb: 0, nab: 0, naa: 0, nbb: 0, pairs: 0 }));
  for (const list of by.values()) for (let i = 0; i < list.length; i++) for (let j = i + 1; j < list.length; j++) {
    const A = list[i], B = list[j];
    for (let k = 0; k < 4; k++) {
      const a = A.d[k] - mu[A.t][k], b = B.d[k] - mu[B.t][k], o = acc[k];
      o.sab += a * b; o.saa += a * a; o.sbb += b * b; o.nab += A.f[k]; o.naa += A.e[k] + A.f[k]; o.nbb += B.e[k] + B.f[k]; o.pairs++;
    }
  }
  const out = {}, names = ['rel_x', 'rel_z', 'spot_x', 'spot_z'];
  acc.forEach((o, k) => {
    out[names[k]] = { rho: (o.sab - o.nab) / Math.sqrt((o.saa - o.naa) * (o.sbb - o.nbb)), raw: o.sab / Math.sqrt(o.saa * o.sbb), pairs: o.pairs };
  });
  out.units = rows.length;
  return out;
}

async function main() {
  const dir = arg('cache'), years = arg('years', '2024,2025,2026').split(',').map(Number), res = { years: {} };
  for (const y of years) { res.years[y] = await season(dir, y); console.error(y, 'done'); }
  const r3 = (x) => Math.round(x * 1000) / 1000;
  res.mean = {};
  for (const k of ['rel_x', 'rel_z', 'spot_x', 'spot_z']) res.mean[k] = { rho: r3(years.reduce((s, y) => s + res.years[y][k].rho, 0) / years.length), raw: r3(years.reduce((s, y) => s + res.years[y][k].raw, 0) / years.length) };
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify(res, null, 1));
}
main();
