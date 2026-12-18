'use strict';
// R2.3k1b (docs/overhaul/phase2-r23.md 6.3; state.md 270 ruling 2): shared pieces for the pairing-rate measure, MLB (mlb.js) and the
// engine (engine.js) read the same way. Measuring only: nothing here goes into js/ or tune.js.
//
// ---- PRE-REGISTRATION (Claude's defaults, written before any number of this packet was computed) ----
// - A pair: two consecutive pitches of one PA (MLB: pitch_number n, n + 1 of one at_bat_number; the engine: two throws in a row of one
//   PA), both of the eight types (MLB folds KC SV CS -> CU, FO SC -> FS, as H3). Groups as H3 / R2.3k1 / R2.3k2: same type; matched,
//   different types within CUT[0] = 5.213 in; middle; unmatched, beyond CUT[1] = 8.747 in (2024's terciles, k1's cuts).
// - The benchmark is H3's early path on MLB (release_pos + the y = 50 -> 30 ft path from vx0..az). Beside it, read the same way:
//     true30  MLB's real position at y = 30 ft (p50 solved back from plate_x / plate_z, then forward to y = 30);
//     form    the engine's flight formula (R2.3k2's earlyPath: a steady push, the break built over PITCH.approach.breakFt) on a pitch's
//             release, plate spot, induced break and speed, at y = 30 from the release ('form30') or on H3's definition, release +
//             p(30) - p(50) ('formH3'). The engine is read on 'formH3' and 'form30'; MLB on all four.
// - Pooled across hands with x mirrored for a left-hander (x' = x for a right-hander, -x for a left-hander: + is the glove side).
// - Components (the formula's terms, exact: ep = cr + cl + cb + cg): cr the release's share, cl the plate spot's, cb the induced
//   break's bend, cg gravity's bend (its speed part). A pair's gap is the second pitch's term less the first's, per term.
// - "Where the gap comes from": per ordered type pair, each term's mean and spread in the engine against MLB; one at a time, the
//   engine's term set to MLB's mean (offset) or scaled to MLB's spread around its own mean (spread); the matched share re-read.
//   Weighted to the engine's own pair mix, then to MLB's pair mix (the sequence's part).

const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const TI = Object.fromEntries(TY.map((t, i) => [t, i]));
const FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const CUT = [5.213, 8.747];
const MPH = 5280 / 3600;
const FLIGHT = { breakFt: 42, frontFt: 17 / 12, g: 32.174, avgSpeedShare: 0.92 }; // tune.js PITCH.approach and avgSpeedShare
const typeIndex = (s) => (TI[s] !== undefined ? TI[s] : FOLD[s] !== undefined ? TI[FOLD[s]] : -1);
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);

// The formula's terms for one pitch: { h3: [cr, cl, cb, cg] each [x, z], t30: ... }. rel (rx, rz) ft, ext ft, plate (x, z) ft,
// induced break hx, ivb in (catcher's view), speed mph.
function terms(F, speed, ext, rx, rz, x, z, hx, ivb) {
  const yr = 60.5 - ext, D = yr - F.frontFt, t = D / (speed * MPH * F.avgSpeedShare);
  const f = 1 / Math.pow(Math.min(1, (F.breakFt - F.frontFt) / D), 2);
  const bx = f * hx / 12, bz = f * ivb / 12, gz = -0.5 * F.g * t * t;
  const s30 = (yr - 30) / D, s50 = (yr - 50) / D;
  const one = (al, b) => [[(1 - al) * rx, (1 - al) * rz], [al * x, al * z], [-b * bx, -b * bz], [0, -b * gz]];
  return { h3: one(s30 - s50, s30 * (1 - s30) - s50 * (1 - s50)), t30: one(s30, s30 * (1 - s30)) };
}

// A columnar store of pitches. Columns: pit (pitcher key, int), pa (PA key, int), t, m (mirror 1 / -1), spd, ep{def}x/z, and the
// eight term columns for the formula on H3's definition (crx crz clx clz cbx cbz cgx cgz).
function store(cap, defs) {
  const S = { n: 0, cap, defs, pit: new Int32Array(cap), pa: new Int32Array(cap), num: new Int16Array(cap), t: new Int8Array(cap), m: new Int8Array(cap), spd: new Float32Array(cap),
    rx: new Float32Array(cap), rz: new Float32Array(cap), ext: new Float32Array(cap), px: new Float32Array(cap), pz: new Float32Array(cap), hx: new Float32Array(cap), ivb: new Float32Array(cap),
    tx: new Float32Array(cap).fill(NaN), tz: new Float32Array(cap).fill(NaN), cc: new Int8Array(cap), ep: {}, c: {} };
  for (const d of defs) S.ep[d] = [new Float32Array(cap).fill(NaN), new Float32Array(cap).fill(NaN)];
  for (const k of ['crx', 'crz', 'clx', 'clz', 'cbx', 'cbz', 'cgx', 'cgz']) S.c[k] = new Float32Array(cap);
  return S;
}

// Adds one pitch; o: { pit, pa, num, t, m, spd, ext, rx, rz, px, pz, hx, ivb, tx, tz, cc, ep: { def: [x, z] } } (catcher's view; the
// formula's eps are filled here, after mirroring).
function add(S, F, o) {
  if (S.n >= S.cap) return -1;
  const i = S.n++, m = o.m;
  S.pit[i] = o.pit; S.pa[i] = o.pa; S.num[i] = o.num; S.t[i] = o.t; S.m[i] = m; S.spd[i] = o.spd; S.ext[i] = o.ext; S.cc[i] = o.cc || 0;
  S.rx[i] = m * o.rx; S.rz[i] = o.rz; S.px[i] = m * o.px; S.pz[i] = o.pz; S.hx[i] = m * o.hx; S.ivb[i] = o.ivb;
  if (o.tx !== undefined) { S.tx[i] = m * o.tx; S.tz[i] = o.tz; }
  const T = terms(F, o.spd, o.ext, m * o.rx, o.rz, m * o.px, o.pz, m * o.hx, o.ivb);
  const sum = (q) => [q[0][0] + q[1][0] + q[2][0] + q[3][0], q[0][1] + q[1][1] + q[2][1] + q[3][1]];
  const h = T.h3; S.c.crx[i] = h[0][0]; S.c.crz[i] = h[0][1]; S.c.clx[i] = h[1][0]; S.c.clz[i] = h[1][1]; S.c.cbx[i] = h[2][0]; S.c.cbz[i] = h[2][1]; S.c.cgx[i] = h[3][0]; S.c.cgz[i] = h[3][1];
  const put = (d, p) => { if (S.ep[d] && p) { S.ep[d][0][i] = p[0]; S.ep[d][1][i] = p[1]; } };
  put('formH3', sum(T.h3)); put('form30', sum(T.t30));
  if (o.ep) for (const d of Object.keys(o.ep)) put(d, o.ep[d] && [m * o.ep[d][0], o.ep[d][1]]);
  return i;
}

// Pairs: index of the second pitch i with i - 1 the first (same PA, consecutive numbers, both typed).
function pairs(S) {
  const P = [];
  for (let i = 1; i < S.n; i++) if (S.pa[i] === S.pa[i - 1] && S.num[i] === S.num[i - 1] + 1 && S.t[i] >= 0 && S.t[i - 1] >= 0) P.push(i);
  return Int32Array.from(P);
}
const dist = (S, d, i, j) => 12 * Math.hypot(S.ep[d][0][i] - S.ep[d][0][j], S.ep[d][1][i] - S.ep[d][1][j]);

// The groups' shares for a definition: { same, matched, middle, unmatched } of all pairs, and matched of different-type pairs.
function groups(S, P, d) {
  const g = [0, 0, 0, 0]; let n = 0;
  for (const i of P) { const dd = dist(S, d, i, i - 1); if (!Number.isFinite(dd)) continue; n++; g[S.t[i] === S.t[i - 1] ? 0 : dd <= CUT[0] ? 1 : dd > CUT[1] ? 3 : 2]++; }
  return { n, same: sig(g[0] / n), matched: sig(g[1] / n), middle: sig(g[2] / n), unmatched: sig(g[3] / n), matched_of_diff: sig(g[1] / (n - g[0])) };
}

// Per ordered type pair (different types): the pair's share of different-type pairs, its matched share, the gap's mean and SD
// (x', z, inches) on formH3 and each term's mean and SD of its gap. Returns { key: {...} } with key 'FF>SL'.
const TERMS = ['r', 'l', 'b', 'g'];
function byPair(S, P, d) {
  const A = new Map(); let nd = 0;
  for (const i of P) {
    const a = S.t[i - 1], b = S.t[i]; if (a === b) continue;
    const dd = dist(S, d, i, i - 1); if (!Number.isFinite(dd)) continue; nd++;
    const k = TY[a] + '>' + TY[b]; let o = A.get(k); if (!o) { o = { n: 0, m: 0, s: new Float64Array(20), q: new Float64Array(20) }; A.set(k, o); }
    o.n++; if (dd <= CUT[0]) o.m++;
    const v = gapTerms(S, i);
    for (let j = 0; j < 10; j++) { o.s[j] += v[j]; o.q[j] += v[j] * v[j]; }
  }
  const out = {};
  for (const [k, o] of A) {
    const mean = (j) => o.s[j] / o.n, sd = (j) => Math.sqrt(Math.max(0, o.q[j] / o.n - mean(j) ** 2));
    const r = { n: o.n, share: sig(o.n / nd), matched: sig(o.m / o.n), gap: { x: [sig(mean(0)), sig(sd(0))], z: [sig(mean(1)), sig(sd(1))] }, terms: {} };
    TERMS.forEach((t, ti) => { r.terms[t] = { x: [sig(mean(2 + 2 * ti)), sig(sd(2 + 2 * ti))], z: [sig(mean(3 + 2 * ti)), sig(sd(3 + 2 * ti))] }; });
    out[k] = r;
  }
  return out;
}
// The gap (second - first) on formH3 and per term, inches: [gx, gz, rx, rz, lx, lz, bx, bz, gx, gz].
function gapTerms(S, i) {
  const j = i - 1, C = S.c, d = (k) => 12 * (C[k][i] - C[k][j]);
  const v = [d('crx'), d('crz'), d('clx'), d('clz'), d('cbx'), d('cbz'), d('cgx'), d('cgz')];
  return [v[0] + v[2] + v[4] + v[6], v[1] + v[3] + v[5] + v[7]].concat(v);
}

// One pair table for counterfactuals: per different-type pair, its key and the eight term gaps (inches).
function pairTable(S, P) {
  const keys = [], G = [];
  for (const i of P) { const a = S.t[i - 1], b = S.t[i]; if (a === b) continue; keys.push(TY[a] + '>' + TY[b]); G.push(gapTerms(S, i).slice(2)); }
  return { keys, G };
}

// Matched share of different-type pairs on formH3 after a change to the term gaps: f(key, g) -> g' (an 8-array), weighted by the
// given pair mix (w: key -> weight; null = the table's own).
function cfShare(tab, f, w) {
  const by = new Map();
  for (let k = 0; k < tab.keys.length; k++) {
    const key = tab.keys[k], g = f ? f(key, tab.G[k]) : tab.G[k];
    const x = g[0] + g[2] + g[4] + g[6], z = g[1] + g[3] + g[5] + g[7];
    let o = by.get(key); if (!o) { o = [0, 0]; by.set(key, o); } o[0]++; if (Math.hypot(x, z) <= CUT[0]) o[1]++;
  }
  let sw = 0, sm = 0;
  for (const [key, o] of by) { const wt = w ? (w[key] || 0) : o[0]; sw += wt; sm += wt * o[1] / o[0]; }
  return sm / sw;
}

module.exports = { TY, TI, FOLD, CUT, MPH, FLIGHT, TERMS, typeIndex, sig, terms, store, add, pairs, dist, groups, byPair, gapTerms, pairTable, cfShare };
