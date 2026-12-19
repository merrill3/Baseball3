'use strict';
// R2.3k4d step 0a (phase2-r23.md 6.3 item 3g; state.md 307, 310): each type's release offset against the same pitcher-season's
// four-seamer, its across-pitcher SD with the sampling noise taken out, from cache v2. Usage:
//   node tools/lib/audit/r23k4d/relsd.js --cache=DIR [--years=2024,2025,2026] [--json=FILE] [--out=rel-type.json]
// PRE-SET (Claude's defaults, written before the first number was read):
// - Unit: pitcher x season x type with 30+ pitches of the type (and 30+ four-seamers that season). x mirrored for a left-hander
//   (+ = glove side), z up, inches. Types and folds as k1b's common.js (KC/SV/CS -> CU, FO/SC -> FS).
// - The packet's formula: per unit pair d = mean(type) - mean(FF); true var = observed var of d across units - the mean over units
//   of (var_type / n_type + var_FF / n_FF) (the within-pitcher variance over n, both means' noise, since d is a difference).
//   true SD = sqrt(max(0, that)). Per season, then the three seasons' mean (as k4b's values.js), with the mean offset (dx, dz).
// - Beside it (information only, not the build's input): (a) the split-half estimate, the covariance of d between odd and even
//   games (removes game-to-game drift as well as pitch noise); (b) the across-type correlation of a pitcher's offsets (types
//   pooled), which the engine's independent draws don't carry.
const fs = require('fs'), path = require('path');
const cache = require('../cache');
const C = require('../r23k1b/common');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const MIN = 30, TY = C.TY;

async function season(dir, year) {
  const U = new Map(); // pitcher -> [type] -> {n, sx, sz, qx, qz, h: [ {n,sx,sz}, {n,sx,sz} ] }
  await cache.each(dir, (r) => {
    const t = C.typeIndex(r.pitch_type);
    if (t < 0 || !Number.isFinite(r.release_pos_x) || !Number.isFinite(r.release_pos_z)) return;
    const m = r.p_throws === 'L' ? -1 : 1, x = 12 * m * r.release_pos_x, z = 12 * r.release_pos_z, h = r.game_pk % 2;
    let p = U.get(r.pitcher); if (!p) { p = []; U.set(r.pitcher, p); }
    let u = p[t]; if (!u) u = p[t] = { n: 0, sx: 0, sz: 0, qx: 0, qz: 0, h: [{ n: 0, sx: 0, sz: 0 }, { n: 0, sx: 0, sz: 0 }] };
    u.n++; u.sx += x; u.sz += z; u.qx += x * x; u.qz += z * z; const hh = u.h[h]; hh.n++; hh.sx += x; hh.sz += z;
  }, { years: [year], cols: ['game_pk', 'pitcher', 'p_throws', 'pitch_type', 'release_pos_x', 'release_pos_z'] });
  const out = {};
  for (let t = 1; t < TY.length; t++) {
    const dx = [], dz = [], h = []; let sex = 0, sez = 0;
    for (const p of U.values()) {
      const a = p[t], b = p[0]; if (!a || !b || a.n < MIN || b.n < MIN) continue;
      const ma = [a.sx / a.n, a.sz / a.n], mb = [b.sx / b.n, b.sz / b.n];
      dx.push(ma[0] - mb[0]); dz.push(ma[1] - mb[1]);
      sex += Math.max(0, a.qx / a.n - ma[0] ** 2) / a.n + Math.max(0, b.qx / b.n - mb[0] ** 2) / b.n;
      sez += Math.max(0, a.qz / a.n - ma[1] ** 2) / a.n + Math.max(0, b.qz / b.n - mb[1] ** 2) / b.n;
      if (a.h[0].n >= 5 && a.h[1].n >= 5 && b.h[0].n >= 5 && b.h[1].n >= 5) {
        const half = (k) => [a.h[k].sx / a.h[k].n - b.h[k].sx / b.h[k].n, a.h[k].sz / a.h[k].n - b.h[k].sz / b.h[k].n];
        h.push([half(0), half(1)]);
      }
    }
    if (dx.length < 20) continue;
    const mean = (v) => v.reduce((s, y) => s + y, 0) / v.length, vr = (v) => { const m = mean(v); return v.reduce((s, y) => s + (y - m) ** 2, 0) / (v.length - 1); };
    const cov = (k) => { const A = h.map((q) => q[0][k]), B = h.map((q) => q[1][k]), ma = mean(A), mb = mean(B); return A.reduce((s, y, i) => s + (y - ma) * (B[i] - mb), 0) / (A.length - 1); };
    const n = dx.length;
    out[TY[t]] = { units: n, dx: mean(dx), dz: mean(dz), obsx: Math.sqrt(vr(dx)), obsz: Math.sqrt(vr(dz)),
      sdx: Math.sqrt(Math.max(0, vr(dx) - sex / n)), sdz: Math.sqrt(Math.max(0, vr(dz) - sez / n)),
      halfx: Math.sqrt(Math.max(0, cov(0))), halfz: Math.sqrt(Math.max(0, cov(1))), halfUnits: h.length };
  }
  // across-type correlation of one pitcher's offsets (pairs of types other than FF, each offset centred on its type's mean)
  const pr = { x: [], z: [] };
  for (const p of U.values()) {
    const ok = []; for (let t = 1; t < TY.length; t++) if (p[t] && p[0] && p[t].n >= MIN && p[0].n >= MIN && out[TY[t]]) ok.push(t);
    for (let i = 0; i < ok.length; i++) for (let j = i + 1; j < ok.length; j++) {
      const d = (t, k) => (k === 0 ? p[t].sx / p[t].n - p[0].sx / p[0].n - out[TY[t]].dx : p[t].sz / p[t].n - p[0].sz / p[0].n - out[TY[t]].dz);
      pr.x.push([d(ok[i], 0), d(ok[j], 0)]); pr.z.push([d(ok[i], 1), d(ok[j], 1)]);
    }
  }
  const corr = (a) => { const n = a.length, mx = a.reduce((s, q) => s + q[0], 0) / n, my = a.reduce((s, q) => s + q[1], 0) / n; let sxy = 0, sxx = 0, syy = 0; for (const q of a) { sxy += (q[0] - mx) * (q[1] - my); sxx += (q[0] - mx) ** 2; syy += (q[1] - my) ** 2; } return sxy / Math.sqrt(sxx * syy); };
  return { types: out, crossType: { x: corr(pr.x), z: corr(pr.z), pairs: pr.x.length } };
}

async function main() {
  const dir = arg('cache'), years = arg('years', '2024,2025,2026').split(',').map(Number), res = { years: {} };
  for (const y of years) { res.years[y] = await season(dir, y); console.error(y, 'done'); }
  const r3 = (x) => Math.round(x * 1000) / 1000, rel = {}, info = {};
  for (const t of TY.slice(1)) {
    const ys = years.filter((y) => res.years[y].types[t]); if (!ys.length) continue;
    const m = (k) => ys.reduce((s, y) => s + res.years[y].types[t][k], 0) / ys.length;
    rel[t] = { dx: r3(m('dx')), dz: r3(m('dz')), sdx: r3(m('sdx')), sdz: r3(m('sdz')) };
    info[t] = { obsx: r3(m('obsx')), obsz: r3(m('obsz')), halfx: r3(m('halfx')), halfz: r3(m('halfz')), units: ys.map((y) => res.years[y].types[t].units) };
  }
  res.rel = rel; res.info = info;
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1));
  if (arg('out')) fs.writeFileSync(arg('out'), JSON.stringify(rel, null, 1) + '\n');
  console.log(JSON.stringify({ rel, info, cross: years.map((y) => res.years[y].crossType) }, null, 1));
}
main();
