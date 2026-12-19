'use strict';
// R2.3k4o (state.md 358; phase2-r23.md 6.3 item 1u and "k4o's fixes from the second reader" (1)-(8)): the shared reader, used on MLB (mlb.js,
// cache v2 2024-26) and on the engine (engine.js) the same way. Measuring only: nothing here goes into js/ or tune.js.
//
// ---- PRE-REGISTRATION (Claude's defaults; written and committed before any number of this packet was read) ----
// Bands (fix 2): Savant's attack zones from zones.js attackU: u = the larger of |x| / hw and |z - mid| / hh over the rule-book zone padded by the
//   ball's radius (hw = 17/24 + R; zt = top + R, zb = bot - R; R = 1.45/12 ft); heart to 0.67, shadowIn to 1, shadowOut to 1.33, chase to 2,
//   waste beyond. MLB: each pitch's own sz_top / sz_bot. Engine: its fixed box (B3.data.ZONE: top 3.5, bottom 1.6, k4d's convention). MLB zone %
//   = heart + shadowIn; the engine's = the same bins (its B3.data.inZone share is printed beside it). Out of the zone = u > 1.
// Distance off the edge (fix 2): feet, per side only: d = max(|x| - hw, z - zt, zb - z) for an out-of-zone pitch (the one side it is farthest
//   past, never a corner's hypotenuse); median and quartiles from a 0.02 ft histogram (to 5 ft). The side: toward the batter (inside),
//   away, high, low (the batter's side: MLB 'stand', the engine's bats; away = +x for a right-handed batter, as manager.js).
// Count groups (fix 7): '0-0', 'even' (balls = strikes, not 0-0), 'ahead' (strikes > balls), 'behind' (balls > strikes), in THIS order, and
//   cells 0-0 ... 3-2 each with its n; the two-strike cells (0-2 1-2 2-2 3-2) are read apart. Behind with two strikes is only 3-2.
//   NOTE (a finding, not a fix): r23k4m/measure.js names k4b's cgOf indexes ['0-0','even','ahead','behind'] but cgOf returns 1 = ahead and
//   2 = even, so k4m's tables (and k4f's count factors made from them) have 'even' and 'ahead' swapped. This packet's own cgOf is checked
//   against the cell label in tables.js.
// Pairs (c, fix 5): consecutive pitches of one PA, both typed; the early-path distance on 'formH3' on both sides (k1b's formula on the pitch's
//   release, plate spot, break and speed; MLB's real h3 beside it); same-type pairs; matched <= 5.213 in; unmatched > 8.747 in (k1b's cuts,
//   "over 8.75"); the mismatched share = unmatched / ALL pairs (k2b's reading: 37 % of the engine's second pitches against MLB's 21.4 %),
//   unmatched / different-type pairs beside it. Split by the second pitch's band, by the first pitch's, by both (coarse Z = heart + shadowIn,
//   S = shadowOut, C = chase, W = waste), by count group of the second pitch, and by type pair.
const Z = require('../zones');
const C = require('../r23k1b/common');
const R = 1.45 / 12, HW = 17 / 24 + R;
const BANDS = ['heart', 'shadowIn', 'shadowOut', 'chase', 'waste'], G = ['0-0', 'even', 'ahead', 'behind'], GA = G.concat(['all']);
const CELL = ['0-0', '0-1', '0-2', '1-0', '1-1', '1-2', '2-0', '2-1', '2-2', '3-0', '3-1', '3-2']; // cc = balls * 3 + strikes
const cgOf = (cc) => { const b = Math.floor(cc / 3), s = cc % 3; return b === 0 && s === 0 ? 0 : b === s ? 1 : s > b ? 2 : 3; };
const NB = 250, BW = 0.02; // histogram bins: 0.02 ft to 5 ft
const COARSE = ['Z', 'Z', 'S', 'C', 'W'], CO = { Z: 0, S: 1, C: 2, W: 3 };
// counters per group k (0..3 the groups, 4 = all): n, five bands, nOut, then the pair counters
const NAMES = ['n', 'heart', 'shadowIn', 'shadowOut', 'chase', 'waste', 'out', 'pn', 'psame', 'pmatched', 'pmiddle', 'punm', 'cwn', 'cwunm', 'cwsame', 'cwmatched', 'sw', 'swout'];
const NC = NAMES.length, NI = Object.fromEntries(NAMES.map((n, i) => [n, i]));

// the box: zt, zb are the padded edges (MLB: sz_top + R, sz_bot - R; the engine: 3.5, 1.6). away: +1 (+x is away from the batter) or -1.
function loc(x, z, zt, zb, away) {
  const hh = (zt - zb) / 2, mid = (zt + zb) / 2, u = Math.max(Math.abs(x) / HW, Math.abs(z - mid) / hh);
  const band = u <= 0.67 ? 0 : u <= 1 ? 1 : u <= 1.33 ? 2 : u <= 2 ? 3 : 4;
  const dx = Math.abs(x) - HW, dh = z - zt, dl = zb - z, d = Math.max(dx, dh, dl);
  const side = d <= 0 ? -1 : d === dx ? (x * away < 0 ? 0 : 1) : d === dh ? 2 : 3; // 0 inside (toward the batter), 1 away, 2 high, 3 low
  return { band, d, side };
}
// extra per-pitch columns beside a k1b store
function makeX(cap) { return { band: new Int8Array(cap).fill(-1), d: new Float32Array(cap), side: new Int8Array(cap).fill(-1), sw: new Int8Array(cap).fill(-1), br: new Int8Array(cap).fill(-1), td: new Float32Array(cap), tband: new Int8Array(cap).fill(-1) }; }
function place(X, i, o) { const l = loc(o.x, o.z, o.zt, o.zb, o.away); X.band[i] = l.band; X.d[i] = l.d; X.side[i] = l.side; X.sw[i] = o.sw === undefined ? -1 : o.sw; }

// per pitcher counters and histograms (for the pitcher bootstrap and the plain tables alike)
function accumulate(S, X, P, nPit) {
  const cnt = new Float64Array(nPit * 5 * NC), hist = new Float32Array(nPit * 5 * NB);
  const at = (p, k) => (p * 5 + k) * NC;
  const addPitch = (i) => {
    const p = S.pit[i], g = cgOf(S.cc[i]), b = X.band[i]; if (b < 0) return;
    for (const k of [g, 4]) {
      const o = at(p, k); cnt[o]++; cnt[o + 1 + b]++;
      if (X.d[i] > 0) { cnt[o + NI.out]++; hist[(p * 5 + k) * NB + Math.min(NB - 1, Math.floor(X.d[i] / BW))]++; }
      if (X.sw[i] >= 0) { cnt[o + NI.sw] += X.sw[i]; if (X.d[i] > 0) cnt[o + NI.swout] += X.sw[i]; }
    }
  };
  for (let i = 0; i < S.n; i++) addPitch(i);
  for (const i of P) {
    const b = X.band[i]; if (b < 0) continue;
    const d = C.dist(S, 'formH3', i, i - 1); if (!Number.isFinite(d)) continue;
    const cl = S.t[i] === S.t[i - 1] ? 'psame' : d <= C.CUT[0] ? 'pmatched' : d > C.CUT[1] ? 'punm' : 'pmiddle', cw = b >= 3;
    for (const k of [cgOf(S.cc[i]), 4]) {
      const o = at(S.pit[i], k); cnt[o + NI.pn]++; cnt[o + NI[cl]]++;
      if (cw) { cnt[o + NI.cwn]++; if (cl === 'punm') cnt[o + NI.cwunm]++; else if (cl === 'psame') cnt[o + NI.cwsame]++; else if (cl === 'pmatched') cnt[o + NI.cwmatched]++; }
    }
  }
  return { cnt, hist, nPit };
}
// the statistics from summed counters (c: NC numbers) and a histogram (h: NB)
function quant(h, q) {
  let n = 0; for (let b = 0; b < NB; b++) n += h[b]; if (!n) return NaN;
  let a = 0; const t = q * n;
  for (let b = 0; b < NB; b++) { if (a + h[b] >= t) return (b + (h[b] ? (t - a) / h[b] : 0)) * BW; a += h[b]; }
  return NB * BW;
}
function stat(c, h) {
  const n = c[0], o = {};
  o.n = n; BANDS.forEach((b, j) => { o[b] = 100 * c[1 + j] / n; });
  o.zone = o.heart + o.shadowIn; o.chasewaste = o.chase + o.waste; o.split = 100 * c[NI.waste] / (c[NI.chase] + c[NI.waste]);
  o.med = quant(h, 0.5); o.q1 = quant(h, 0.25); o.q3 = quant(h, 0.75); o.nout = c[NI.out];
  o.swing = 100 * c[NI.sw] / n; o.chasePct = 100 * c[NI.swout] / c[NI.out];
  o.pairs = c[NI.pn]; o.unm = 100 * c[NI.punm] / c[NI.pn]; o.unmDiff = 100 * c[NI.punm] / (c[NI.pn] - c[NI.psame]); o.matchedDiff = 100 * c[NI.pmatched] / (c[NI.pn] - c[NI.psame]); o.matched = 100 * c[NI.pmatched] / c[NI.pn];
  o.cwPairs = c[NI.cwn]; o.cwUnm = 100 * c[NI.cwunm] / c[NI.cwn]; o.cwUnmDiff = 100 * c[NI.cwunm] / (c[NI.cwn] - c[NI.cwsame]);
  return o;
}
// pooled over pitchers (idx: optional list with repeats, for a bootstrap draw): { group: stat }
function pooled(A, idx) {
  const out = {}, L = idx || Array.from({ length: A.nPit }, (_, i) => i);
  for (let k = 0; k < 5; k++) {
    const c = new Float64Array(NC), h = new Float64Array(NB);
    for (const p of L) { const o = (p * 5 + k) * NC; for (let j = 0; j < NC; j++) c[j] += A.cnt[o + j]; const q = (p * 5 + k) * NB; for (let j = 0; j < NB; j++) h[j] += A.hist[q + j]; }
    out[GA[k]] = stat(c, h);
  }
  return out;
}
// a pitcher bootstrap (BOOT draws, a fixed LCG): the 2.5 / 97.5 percentiles of each statistic in KEYS for each group in GROUPS
function bootstrap(A, keys, groups, BOOT) {
  let s = 20261219; const rnd = (n) => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return Math.floor((s / 4294967296) * n); };
  const used = []; for (let p = 0; p < A.nPit; p++) if (A.cnt[(p * 5 + 4) * NC] > 0) used.push(p);
  const draws = {}; for (const g of groups) for (const k of keys) draws[g + '|' + k] = [];
  for (let b = 0; b < BOOT; b++) {
    const idx = new Array(used.length); for (let j = 0; j < used.length; j++) idx[j] = used[rnd(used.length)];
    const P = pooled(A, idx); for (const g of groups) for (const k of keys) draws[g + '|' + k].push(P[g][k]);
  }
  const out = {};
  for (const key of Object.keys(draws)) { const v = draws[key].filter(Number.isFinite).sort((a, b) => a - b); out[key] = v.length ? [v[Math.floor(0.025 * (v.length - 1))], v[Math.ceil(0.975 * (v.length - 1))]] : [NaN, NaN]; }
  return out;
}
// the plain tables that are not bootstrapped: cells, types, sides, pair splits. All counts and shares from the store.
function detail(S, X, P) {
  const D = { cells: {}, byType: {}, sides: {}, pairs: {} }, TYN = C.TY;
  const cellH = Array.from({ length: 12 }, () => ({ n: 0, band: [0, 0, 0, 0, 0], out: 0, hist: new Float64Array(NB) }));
  const typeH = {}; const sideH = {};
  for (let i = 0; i < S.n; i++) {
    const b = X.band[i]; if (b < 0) continue; const cc = S.cc[i], g = cgOf(cc), t = S.t[i];
    const c = cellH[cc]; c.n++; c.band[b]++; if (X.d[i] > 0) { c.out++; c.hist[Math.min(NB - 1, Math.floor(X.d[i] / BW))]++; }
    for (const k of [g, 4]) { const key = TYN[t] + '|' + GA[k]; let o = typeH[key]; if (!o) o = typeH[key] = { n: 0, band: [0, 0, 0, 0, 0], out: 0, hist: new Float64Array(NB) }; o.n++; o.band[b]++; if (X.d[i] > 0) { o.out++; o.hist[Math.min(NB - 1, Math.floor(X.d[i] / BW))]++; } }
    if (X.d[i] > 0) for (const k of [g, 4]) { const key = GA[k] + '|' + X.side[i]; let o = sideH[key]; if (!o) o = sideH[key] = { n: 0, hist: new Float64Array(NB) }; o.n++; o.hist[Math.min(NB - 1, Math.floor(X.d[i] / BW))]++; }
  }
  const sh = (o) => ({ n: o.n, heart: 100 * o.band[0] / o.n, shadowIn: 100 * o.band[1] / o.n, shadowOut: 100 * o.band[2] / o.n, chase: 100 * o.band[3] / o.n, waste: 100 * o.band[4] / o.n, zone: 100 * (o.band[0] + o.band[1]) / o.n, nout: o.out, med: quant(o.hist, 0.5), q1: quant(o.hist, 0.25), q3: quant(o.hist, 0.75) });
  cellH.forEach((c, k) => { D.cells[CELL[k]] = c.n ? sh(c) : { n: 0 }; });
  for (const key of Object.keys(typeH)) D.byType[key] = sh(typeH[key]);
  const nOutG = {}; for (const key of Object.keys(sideH)) { const g = key.split('|')[0]; nOutG[g] = (nOutG[g] || 0) + sideH[key].n; }
  for (const key of Object.keys(sideH)) { const [g, sd] = key.split('|'); D.sides[g + '|' + ['inside', 'away', 'high', 'low'][sd]] = { n: sideH[key].n, share: 100 * sideH[key].n / nOutG[g], med: quant(sideH[key].hist, 0.5) }; }
  // pairs
  const add = (key, cl, dd, diff) => { let o = D.pairs[key]; if (!o) o = D.pairs[key] = { n: 0, same: 0, matched: 0, middle: 0, unm: 0, dsum: 0, dn: 0 }; o.n++; o[cl]++; if (diff && Number.isFinite(dd)) { o.dsum += dd; o.dn++; } };
  for (const i of P) {
    const b2 = X.band[i], b1 = X.band[i - 1]; if (b2 < 0 || b1 < 0) continue;
    const dd = C.dist(S, 'formH3', i, i - 1); if (!Number.isFinite(dd)) continue;
    const same = S.t[i] === S.t[i - 1], cl = same ? 'same' : dd <= C.CUT[0] ? 'matched' : dd > C.CUT[1] ? 'unm' : 'middle', g = cgOf(S.cc[i]);
    add('all', cl, dd, !same); add('2nd ' + BANDS[b2], cl, dd, !same); add('1st ' + BANDS[b1], cl, dd, !same);
    add('2nd ' + (b2 >= 3 ? 'CW' : b2 === 2 ? 'S' : 'Z'), cl, dd, !same); add('1st ' + (b1 >= 3 ? 'CW' : b1 === 2 ? 'S' : 'Z'), cl, dd, !same);
    add('pair ' + COARSE[b1] + '>' + COARSE[b2], cl, dd, !same);
    add('grp ' + G[g] + ' 2nd ' + (b2 >= 3 ? 'CW' : 'notCW'), cl, dd, !same); add('grp ' + G[g], cl, dd, !same);
    add('cell ' + CELL[S.cc[i]] + ' 2nd ' + (b2 >= 3 ? 'CW' : 'notCW'), cl, dd, !same);
    if (!same) { add('types ' + C.TY[S.t[i - 1]] + '>' + C.TY[S.t[i]], cl, dd, true); if (b2 >= 3) add('typesCW ' + C.TY[S.t[i - 1]] + '>' + C.TY[S.t[i]], cl, dd, true); }
  }
  for (const k of Object.keys(D.pairs)) { const o = D.pairs[k]; D.pairs[k] = { n: o.n, same: 100 * o.same / o.n, matched: 100 * o.matched / o.n, middle: 100 * o.middle / o.n, unm: 100 * o.unm / o.n, unmDiff: o.n > o.same ? 100 * o.unm / (o.n - o.same) : NaN, meanDist: o.dn ? o.dsum / o.dn : NaN }; }
  return D;
}
module.exports = { R, HW, BANDS, G, GA, CELL, cgOf, loc, makeX, place, accumulate, stat, pooled, bootstrap, detail, quant, NC, NI, NB, BW, CO };
