'use strict';
// R2.3k4b (state.md 287): the scatter measure, read the same way on MLB (mlb.js) and the engine (engine.js). Measuring only.
//
// ---- PRE-REGISTRATION (Claude's defaults, written before any number of this packet was computed) ----
// - A unit is a pitcher-season x type (MLB: pitcher x game_year; the engine: one pitcher in one seeded season), with at least
//   MIN (30) pitches. x is mirrored for a left-hander (+ = the pitcher's glove side), z up; inches throughout.
// - Variables: the plate spot (px, pz), the release (rx, rz), the induced break (hx, ivb) and the early-path position on H3's
//   definition through the engine's formula (ex, ez = formH3; MLB also on Statcast's own path, 'h3').
// - Four spreads per variable and type:
//     within   the pooled SD around the unit's mean (all counts): what a hitter sees from one pitcher's type over a season;
//     count    the pooled SD around the unit x count group's mean, groups 0-0 / ahead (strikes > balls) / even (not 0-0) /
//              behind (balls > strikes): the spread with the count's aim taken out; also by group;
//     p2p      pitch to pitch: the SD of the change between two consecutive pitches of the same type in one PA, over the square
//              root of 2: the throw's own scatter, with the game's and the season's drift taken out;
//     between  the SD across units of the unit's mean less the same pitcher-season's FF mean (types with an FF unit): how
//              much pitchers differ in where (and from where, and with what break) they throw each type against their fastball;
//              'true' with the unit means' own sampling noise taken out (added before the first between number was read).
// - The pair spread (the matched share's input): different-type consecutive pairs (k1b's pairs), the formH3 gap (second - first)
//   x and z, pooled SD around each ordered type pair's mean (weighted by the pair's count), and the same for each formula term
//   (r release, l plate spot, b break, g gravity). Split into within-pitcher (around the pitcher x pair mean, pitcher x pairs with
//   10+ pairs) and between-pitcher (the SD of those means around the pair's mean).
// - The comparison target ("the spread at MLB's"): the pooled pair gap SD, x and z, within 3 % of MLB 2024's (k1b's year).
const C = require('../r23k1b/common');

const MIN = 30;
const CG = ['0-0', 'ahead', 'even', 'behind'];
const cgOf = (cc) => { const b = Math.floor(cc / 3), s = cc % 3; return b === 0 && s === 0 ? 0 : s > b ? 1 : b === s ? 2 : 3; };
const sig = C.sig;

// Variable getters (inches).
function vars(S) {
  const V = { px: (i) => 12 * S.px[i], pz: (i) => 12 * S.pz[i], rx: (i) => 12 * S.rx[i], rz: (i) => 12 * S.rz[i], hx: (i) => S.hx[i], ivb: (i) => S.ivb[i],
    ex: (i) => 12 * S.ep.formH3[0][i], ez: (i) => 12 * S.ep.formH3[1][i] };
  if (S.ep.h3) { V.h3x = (i) => 12 * S.ep.h3[0][i]; V.h3z = (i) => 12 * S.ep.h3[1][i]; }
  return V;
}

// Pooled SD of v around the mean of each key (keys with >= min members); returns { sd, n } with sd = sqrt(SS / (N - groups)).
function pooled(idx, key, v, min) {
  const g = new Map();
  for (const i of idx) { const k = key(i), x = v(i); if (!Number.isFinite(x)) continue; let o = g.get(k); if (!o) { o = [0, 0, 0]; g.set(k, o); } o[0]++; o[1] += x; o[2] += x * x; }
  let ss = 0, n = 0, m = 0;
  for (const o of g.values()) { if (o[0] < min) continue; ss += o[2] - o[1] * o[1] / o[0]; n += o[0]; m++; }
  return { sd: n > m ? Math.sqrt(ss / (n - m)) : NaN, n, groups: m };
}

function measure(S, P) {
  const V = vars(S), names = Object.keys(V), out = { pitches: S.n, types: {}, counts: {}, pairs: null };
  // Unit sizes (pitcher x type).
  const size = new Map(); for (let i = 0; i < S.n; i++) { const k = S.pit[i] * 8 + S.t[i]; size.set(k, (size.get(k) || 0) + 1); }
  const byType = Array.from({ length: 8 }, () => []);
  for (let i = 0; i < S.n; i++) if (S.t[i] >= 0 && size.get(S.pit[i] * 8 + S.t[i]) >= MIN) byType[S.t[i]].push(i);
  // p2p: consecutive same-type pitches of one PA.
  const cons = Array.from({ length: 8 }, () => []);
  for (let i = 1; i < S.n; i++) if (S.pa[i] === S.pa[i - 1] && S.num[i] === S.num[i - 1] + 1 && S.t[i] === S.t[i - 1] && S.t[i] >= 0) cons[S.t[i]].push(i);
  for (let t = 0; t < 8; t++) {
    const idx = byType[t]; if (idx.length < 1000) continue;
    const r = { pitches: idx.length, within: {}, count: {}, p2p: {}, between: {}, byCount: {} };
    for (const nm of names) {
      const v = V[nm];
      r.within[nm] = sig(pooled(idx, (i) => S.pit[i], v, 2).sd);
      r.count[nm] = sig(pooled(idx, (i) => S.pit[i] * 4 + cgOf(S.cc[i]), v, 2).sd);
      let q = 0, n = 0; for (const i of cons[t]) { const d = v(i) - v(i - 1); if (Number.isFinite(d)) { q += d * d; n++; } }
      r.p2p[nm] = sig(Math.sqrt(q / n / 2));
    }
    r.p2p_n = cons[t].length;
    for (let c = 0; c < 4; c++) {
      const sub = idx.filter((i) => cgOf(S.cc[i]) === c); const o = { pitches: sub.length };
      for (const nm of ['px', 'pz', 'ex', 'ez']) o[nm] = sig(pooled(sub, (i) => S.pit[i], V[nm], 10).sd);
      r.byCount[CG[c]] = o;
    }
    // between: unit mean less the same pitcher's FF unit mean (t > 0). 'sd' is as observed; 'true' takes out the unit means' own
    // sampling noise (the mean over units of the two means' squared standard errors, each the unit's within variance / n).
    if (t > 0) {
      const acc = new Map();
      for (const tt of [0, t]) for (const i of byType[tt]) {
        const k = S.pit[i]; let o = acc.get(k); if (!o) { o = [null, null]; acc.set(k, o); }
        const slot = tt === 0 ? 0 : 1; if (!o[slot]) o[slot] = { n: 0, s: {}, q: {} };
        const u = o[slot]; u.n++;
        for (const nm of names) { const x = V[nm](i); if (Number.isFinite(x)) { u.s[nm] = (u.s[nm] || 0) + x; u.q[nm] = (u.q[nm] || 0) + x * x; } }
      }
      const d = Object.fromEntries(names.map((nm) => [nm, []])), se = Object.fromEntries(names.map((nm) => [nm, 0]));
      for (const o of acc.values()) {
        if (!o[0] || !o[1]) continue;
        for (const nm of names) {
          const a = o[1], b = o[0], ma = (a.s[nm] || 0) / a.n, mb = (b.s[nm] || 0) / b.n;
          d[nm].push(ma - mb);
          se[nm] += Math.max(0, (a.q[nm] || 0) / a.n - ma * ma) / a.n + Math.max(0, (b.q[nm] || 0) / b.n - mb * mb) / b.n;
        }
      }
      for (const nm of names) {
        const a = d[nm]; if (a.length < 5) continue;
        const m = a.reduce((x, y) => x + y, 0) / a.length, v = a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1);
        r.between[nm] = { mean: sig(m), sd: sig(Math.sqrt(v)), true: sig(Math.sqrt(Math.max(0, v - se[nm] / a.length))), units: a.length };
      }
    }
    out.types[C.TY[t]] = r;
  }
  out.pairs = pairSpread(S, P);
  return out;
}

// The pair spread: pooled SD of the formH3 gap and each term's gap around the ordered pair's mean, and the split into within and
// between pitchers (pitcher x pair cells with >= 10 pairs).
function pairSpread(S, P) {
  const rows = [];
  for (const i of P) { const a = S.t[i - 1], b = S.t[i]; if (a === b) continue; rows.push([i, a * 8 + b, C.gapTerms(S, i)]); }
  const cols = ['gx', 'gz', 'rx', 'rz', 'lx', 'lz', 'bx', 'bz', 'Gx', 'Gz'];
  const out = { pairs: rows.length, pooled: {}, within: {}, between: {} };
  const ix = rows.map((_, k) => k);
  cols.forEach((c, j) => {
    const v = (k) => rows[k][2][j];
    out.pooled[c] = sig(pooled(ix, (k) => rows[k][1], v, 2).sd);
    // within / between on cells with >= 10 pairs
    const cell = (k) => S.pit[rows[k][0]] * 64 + rows[k][1], g = new Map();
    for (const k of ix) { const key = cell(k); let o = g.get(key); if (!o) { o = []; g.set(key, o); } o.push(k); }
    const keep = []; for (const o of g.values()) if (o.length >= 10) keep.push(...o);
    out.within[c] = sig(pooled(keep, cell, v, 2).sd);
    // between: cell means around the pair key's mean (weighted by the cell's pairs)
    const pm = new Map(); for (const k of keep) { const key = rows[k][1]; let o = pm.get(key); if (!o) { o = [0, 0]; pm.set(key, o); } o[0]++; o[1] += v(k); }
    let ss = 0, n = 0; for (const o of g.values()) { if (o.length < 10) continue; const key = rows[o[0]][1], m = pm.get(key)[1] / pm.get(key)[0]; const cm = o.reduce((s, k) => s + v(k), 0) / o.length; ss += o.length * (cm - m) ** 2; n += o.length; }
    out.between[c] = sig(Math.sqrt(ss / n)); out.between_pairs = n;
  });
  // The terms' correlations in the pooled gap (added after the first pair numbers were read, to find why the terms each near MLB's
  // still add to a narrower gap): r with l, r with b, l with b, on each axis, around the ordered pair's mean.
  const dev = cols.map((c, j) => { const m = new Map(); for (const k of ix) { const key = rows[k][1]; let o = m.get(key); if (!o) { o = [0, 0]; m.set(key, o); } o[0]++; o[1] += rows[k][2][j]; } return ix.map((k) => rows[k][2][j] - m.get(rows[k][1])[1] / m.get(rows[k][1])[0]); });
  const cor = (a, b) => { const A = dev[cols.indexOf(a)], B = dev[cols.indexOf(b)]; let sab = 0, saa = 0, sbb = 0; for (let k = 0; k < A.length; k++) { sab += A[k] * B[k]; saa += A[k] * A[k]; sbb += B[k] * B[k]; } return sig(sab / Math.sqrt(saa * sbb)); };
  out.corr = {}; for (const ax of ['x', 'z']) for (const [a, b] of [['r', 'l'], ['r', 'b'], ['l', 'b']]) out.corr[a + b + ax] = cor(a + ax, b + ax);
  return out;
}

module.exports = { measure, pairSpread, pooled, cgOf, CG, MIN };
