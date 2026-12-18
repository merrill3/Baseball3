'use strict';
// R2.3k4, the engine side. Usage: node tools/lib/audit/r23k4/engine.js [--seed=1] [--json=FILE]
// One season of a generated league (seasontest's: B3.league.create(seed), B3.season.sim) with B3.pitch.throw and B3.pitch.resolve
// wrapped to log (no random draw, play unchanged). A B3_TWEAK (tools/lib/load.js) applies first. Reads:
//   spots    each type's plate spot (and target) relative to the same pitcher's four-seamer, x mirrored (+ = glove side), feet,
//            weighted by pitches, units with 30+ of each: the same measure as mlb-spot.js on MLB.
//   groups   k1b's matched shares (formH3 = H3's definition on the engine's formula, the rule's measure; form30 = k2's reading).
//   byPair   k1b's per-pair table (formH3): the matched share and each term's gap; 'l' is the plate spot's (the spot gap).
//   tunnel   k2's chase reading: second+ pitches of a PA by the form30 distance to the previous pitch (same / matched <= 5.213 in /
//            middle / unmatched > 8.747 in); each group's chase (a swing at a pitch in R2.3k1's attack zones chase or waste) less its
//            expected from the type x count x attack-zone stratum, points (MLB 2024: +1.12 / +4.27 / +0.84 / -4.23, k2 267).
const fs = require('fs');
const { loadCore } = require('../../load');
const C = require('../r23k1b/common');
const Z = require('../zones');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 }, pad = 1.45 / 12;

function run(seed) {
  const B3 = loadCore(), S = C.store(900000, ['formH3', 'form30']);
  const sw = new Int8Array(900000).fill(-1), zn = new Int8Array(900000).fill(-1), iz = new Int8Array(900000).fill(-1);
  const T = B3.tune.PITCH, F = { breakFt: T.approach.breakFt, frontFt: T.approach.frontFt, g: T.approach.g, avgSpeedShare: T.avgSpeedShare };
  const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve, pits = new Map(); let pa = 0, num = 0;
  B3.pitch.throw = function (g, a) {
    if (g.balls === 0 && g.strikes === 0) { pa++; num = 0; }
    num++;
    const out = throw0(g, a), w = B3.pitch.who(g), t = C.typeIndex(a.type);
    const key = (1 - g.half) + ':' + g.teams[1 - g.half].pitcher; let p = pits.get(key); if (p === undefined) { p = pits.size; pits.set(key, p); }
    g.__k4i = -1;
    if (t >= 0) g.__k4i = C.add(S, F, { pit: p, pa, num, t, m: w.throws === 'L' ? -1 : 1, spd: out.speed, ext: out.ext === undefined ? B3.tune.PIT.ext : out.ext, rx: out.rx || 0, rz: out.rz === undefined ? 6 : out.rz,
      px: out.x, pz: out.z, hx: out.hx, ivb: out.vz, tx: a.x, tz: a.z, cc: g.balls * 3 + g.strikes });
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), i = g.__k4i;
    if (i !== undefined && i >= 0) { sw[i] = swing && swing.swing ? 1 : 0; zn[i] = ZN[Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad)]; iz[i] = B3.data.inZone(pitch.x, pitch.z) ? 1 : 0; g.__k4i = -1; }
    return r;
  };
  const L = B3.league.create(seed), SS = B3.season.create(L, {}); B3.season.sim(L, SS);
  return { B3, S, sw, zn, iz };
}

function spots(S, col) {
  const acc = new Map();
  for (let i = 0; i < S.n; i++) {
    const x = col === 't' ? S.tx[i] : S.px[i], z = col === 't' ? S.tz[i] : S.pz[i]; if (!Number.isFinite(x + z)) continue;
    const k = S.pit[i] * 8 + S.t[i]; let o = acc.get(k); if (!o) { o = [0, 0, 0]; acc.set(k, o); } o[0]++; o[1] += x; o[2] += z;
  }
  const out = {};
  for (let t = 0; t < 8; t++) {
    let w = 0, sx = 0, sz = 0, n = 0;
    for (const [k, o] of acc) {
      if (k % 8 !== t || o[0] < 30) continue;
      const f = acc.get(Math.floor(k / 8) * 8); if (!f || f[0] < 30) continue;
      const dx = o[1] / o[0] - f[1] / f[0], dz = o[2] / o[0] - f[2] / f[0];
      w += o[0]; sx += o[0] * dx; sz += o[0] * dz; n++;
    }
    if (n) out[C.TY[t]] = { x: C.sig(sx / w), z: C.sig(sz / w), units: n, pitches: w };
  }
  return out;
}

// The league's zone % (B3.data.inZone, the rulebook zone as tools/plate.js reads it) and chase % (swings at pitches out of it), and
// both by type.
function plate(S, sw, iz) {
  const a = [0, 0, 0, 0], by = {};
  for (let i = 0; i < S.n; i++) {
    if (iz[i] < 0) continue; const t = C.TY[S.t[i]]; const b = by[t] || (by[t] = [0, 0, 0, 0]);
    for (const o of [a, b]) { o[0]++; o[1] += iz[i]; if (!iz[i]) { o[2]++; o[3] += sw[i]; } }
  }
  const f = (o) => ({ zone_pct: C.sig(100 * o[1] / o[0]), chase_pct: C.sig(100 * o[3] / o[2]), n: o[0] });
  return Object.assign(f(a), { byType: Object.fromEntries(Object.entries(by).map(([t, o]) => [t, f(o)])) });
}

function tunnel(S, sw, zn) {
  const strat = new Map(), rec = [];
  for (let i = 1; i < S.n; i++) {
    if (sw[i] < 0 || zn[i] < 3) continue; // chase and waste only
    const k = S.t[i] * 100 + S.cc[i] * 10 + zn[i]; let o = strat.get(k); if (!o) { o = [0, 0]; strat.set(k, o); } o[0]++; o[1] += sw[i];
    if (S.pa[i] !== S.pa[i - 1] || S.num[i] !== S.num[i - 1] + 1 || S.t[i - 1] < 0) continue;
    const d = C.dist(S, 'form30', i, i - 1);
    rec.push([i, S.t[i] === S.t[i - 1] ? 0 : d <= C.CUT[0] ? 1 : d > C.CUT[1] ? 3 : 2]);
  }
  const g = [[0, 0], [0, 0], [0, 0], [0, 0]];
  for (const [i, j] of rec) { const o = strat.get(S.t[i] * 100 + S.cc[i] * 10 + zn[i]); g[j][0]++; g[j][1] += sw[i] - o[1] / o[0]; }
  const names = ['same', 'matched', 'middle', 'unmatched'], out = { n: rec.length };
  names.forEach((nm, j) => { out[nm] = C.sig(100 * g[j][1] / g[j][0]); out[nm + '_n'] = g[j][0]; });
  return out;
}

if (require.main === module) {
  const seed = arg('seed', '1'), t0 = Date.now(), { S, sw, zn, iz } = run(seed), P = C.pairs(S);
  const R = { seed, pitches: S.n, groups: {} };
  for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
  R.spots = spots(S, 'p'); R.targets = spots(S, 't');
  R.byPair = C.byPair(S, P, 'formH3');
  R.tunnel = tunnel(S, sw, zn); R.plate = plate(S, sw, iz);
  R.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
  console.log(JSON.stringify({ groups: R.groups.formH3, spots: R.spots, tunnel: R.tunnel, plate: { zone: R.plate.zone_pct, chase: R.plate.chase_pct }, runtime_s: R.runtime_s }));
}
module.exports = { run, spots, tunnel, plate };
