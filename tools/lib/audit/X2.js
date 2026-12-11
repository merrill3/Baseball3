// Packet X2: the offline pitch model, Stuff, Location and Pitching (docs/overhaul/phase1-packets.md; plan 4.1, 4.3, 4.4).
// node tools/audit.js run X2 --cache=CACHE   writes tools/lib/audit/out/X2-model.json (the fitted model, nameless, small),
// tools/lib/audit/out/X2.json and docs/overhaul/briefs/X2.md. Target: rv = -delta_run_exp (runs per pitch, the pitcher's view).
//  Stuff:     ridge per pitch type x platoon (same / opposite hand) on physics only: speed, induced vertical and arm-side break,
//             extension, release height, arm angle, spin, and the speed and break gaps from the pitcher's primary fastball that
//             game; linear, squares and pairwise products; target count-neutral (each pitch at its outcome class's league value).
//  Location:  a shrunk binned table: location cell (batter-relative x by zone-relative height) x count x pitch class x platoon.
//  Pitching:  ridge per type x platoon on Stuff's terms plus location terms, Location's value, and their products.
// Fitted on the odd dates (day of the month) of 2024-26 pooled, checked on the even dates of each season. Penalties (ridge lambdas,
// table shrinkage) chosen by two-fold cross-validation inside the fit set (folds by game_pk parity). Every choice is in the brief.
// score(model, pitch) scores any pitch (the engine's included, once it has these columns); P5, P6 and Phase 2 reuse it.
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const cache = require('./cache');
const report = require('./report');

const SEED = 20261212, REPS = 1000;
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], FOLD_IN = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const CLASS = { FF: 0, SI: 0, FC: 0, SL: 1, ST: 1, CU: 1, CH: 2, FS: 2 }; // location's pitch classes: fastball, breaking, off-speed
const BASE = ['speed', 'ivb', 'hb', 'ext', 'rel_z', 'arm', 'spin', 'd_speed', 'd_ivb', 'd_hb'], NB = BASE.length;
const UNITS = ['mph', 'in', 'in (arm side +)', 'ft', 'ft', 'deg', 'rpm', 'mph', 'in', 'in'];
const DS = 1 + 2 * NB + NB * (NB - 1) / 2, NXP = 33, DP = DS + NXP; // 66 and 99 coefficients (with the intercept)
const NX = 14, NZ = 14, NC = NX * NZ, NQ = 12, NK = 3, NP = 2, NT = NK * NP * NQ * NC;
const X0 = -1.5, XW = 0.25, Z0 = -0.5, ZW = 1 / 6; // 12 inner bins each and one open bin at each end
const KS = [10, 30, 100, 300, 1000], LAMS = [10, 100, 1e3, 1e4, 1e5, 1e6], CLAMP = 5, KB = 20; // KB: the batted-ball cells' shrinkage
const EV0 = 40, EVW = 3, NEV = 28, LA0 = -60, LAW = 3, NLA = 44; // batted-ball cells: exit speed by launch angle (one open bin each end)
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'inning', 'pc', 'pitcher', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'ivb', 'hb',
  'release_extension', 'release_pos_z', 'arm_angle', 'release_spin_rate', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'delta_run_exp', 'events', 'inplay', 'launch_speed', 'launch_angle', 'description', 'whiff', 'foul'];
const fin = Number.isFinite;
const typeOf = (t) => (CLASS[t] !== undefined ? t : FOLD_IN[t] || null);
const bin = (v, lo, w, n) => (v < lo ? 0 : v >= lo + (n || 12) * w ? (n || 12) + 1 : 1 + Math.floor((v - lo) / w));
const sig = (x) => Number(x.toPrecision(6));
const OUTCOMES = ['ball', 'called strike', 'whiff', 'foul', 'hit by pitch', 'in play'];
const outcome = (r) => (r.inplay === 1 ? 5 : r.whiff === 1 || /missed_bunt/.test(r.description || '') ? 2 : r.foul === 1 ? 3 : r.description === 'called_strike' ? 1 : r.description === 'hit_by_pitch' ? 4 : 0);

// ---- one pass: every scorable pitch into typed arrays ----
async function gather(dir, say) {
  const cap = 2400000, D = { n: 0, F: new Float32Array(cap * NB), XR: new Float32Array(cap), ZN: new Float32Array(cap), RV: new Float32Array(cap), Y: new Float32Array(cap), YS: new Float32Array(cap), BB: new Int16Array(cap), OC: new Int8Array(cap),
    G: new Int8Array(cap), Q: new Int8Array(cap), YR: new Int8Array(cap), OD: new Int8Array(cap), FD: new Int8Array(cap), PS: new Int32Array(cap),
    GM: new Int32Array(cap), H: new Int8Array(cap), skip: 0, odd: 0 };
  const ps = new Map(), P = []; let buf = [], pk = null;
  const flush = () => {
    const prim = {};
    for (const r of buf) { const c = (prim[r.pitcher] = prim[r.pitcher] || { FF: 0, SI: 0, FC: 0 }); if (c[r.pitch_type] !== undefined) c[r.pitch_type]++; }
    for (const id in prim) {
      const c = prim[id], t = c.FF + c.SI > 0 ? (c.FF >= c.SI ? 'FF' : 'SI') : c.FC > 0 ? 'FC' : null; const m = { t, s: [0, 0, 0], n: [0, 0, 0] };
      if (t) for (const r of buf) if (r.pitcher === +id && r.pitch_type === t) [r.release_speed, r.ivb, r.hb].forEach((v, j) => { if (fin(v)) { m.s[j] += v; m.n[j]++; } });
      prim[id] = m.n.map((n, j) => (n ? m.s[j] / n : NaN));
    }
    for (const r of buf) {
      const y = +r.game_date.slice(0, 4), key = y + ':' + r.pitcher;
      let k = ps.get(key); if (k === undefined) { k = P.length; ps.set(key, k); P.push({ y, pa: 0, gs: 0, games: new Map() }); }
      const e = P[k]; e.games.set(r.game_pk, r.game_date);
      if (r.events && !NOT_PA.test(r.events)) e.pa++;
      if (r.pc === 0 && r.inning === 1) e.gs++;
      const t = typeOf(r.pitch_type), i = D.n;
      if (!t || !fin(r.delta_run_exp) || !fin(r.release_speed) || !fin(r.ivb) || !fin(r.hb) || !fin(r.plate_x) || !fin(r.plate_z) || !(r.sz_top > r.sz_bot) ||
        !(r.balls >= 0 && r.balls <= 3 && r.strikes >= 0 && r.strikes <= 2) || (r.stand !== 'L' && r.stand !== 'R')) { D.skip++; continue; }
      const f = prim[r.pitcher];
      [r.release_speed, r.ivb, r.hb, r.release_extension, r.release_pos_z, r.arm_angle, r.release_spin_rate, r.release_speed - f[0], r.ivb - f[1], r.hb - f[2]]
        .forEach((v, j) => { D.F[i * NB + j] = v === null ? NaN : v; });
      D.XR[i] = r.stand === 'R' ? -r.plate_x : r.plate_x; // + = inside to the batter
      D.ZN[i] = (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot);
      D.RV[i] = -r.delta_run_exp; D.BB[i] = r.inplay === 1 && fin(r.launch_speed) && fin(r.launch_angle) ? bin(r.launch_speed, EV0, EVW, NEV) * (NLA + 2) + bin(r.launch_angle, LA0, LAW, NLA) : -1; D.OC[i] = outcome(r); D.G[i] = TYPES.indexOf(t) * 2 + (r.stand === r.p_throws ? 0 : 1); D.Q[i] = r.balls * 3 + r.strikes;
      D.YR[i] = y - 2024; D.OD[i] = +r.game_date.slice(8, 10) % 2; D.FD[i] = r.game_pk % 2; D.PS[i] = k; D.GM[i] = r.game_pk; D.n++;
    }
    buf = [];
  };
  const n = await cache.each(dir, (r) => { if (r.game_pk !== pk) { flush(); pk = r.game_pk; } buf.push(r); }, { cols: COLS });
  flush();
  for (const e of P) { // halves: each pitcher-season's games alternated by date (P1's split)
    const g = [...e.games].sort((a, b) => (a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : a[0] - b[0])); e.half = new Map(g.map(([q], j) => [q, j % 2])); e.g = g.length;
  }
  for (let i = 0; i < D.n; i++) D.H[i] = P[D.PS[i]].half.get(D.GM[i]);
  say(`pass: ${n} pitches, ${D.n} scorable, ${D.skip} not (type, run value, speed, break, location or count missing), ${P.length} pitcher-seasons`);
  D.rows = n; D.P = P; D.psKeys = ps;
  return D;
}

// ---- features ----
function zOf(f, m, s, z) { for (let j = 0; j < NB; j++) { const v = f[j]; z[j] = fin(v) ? Math.max(-CLAMP, Math.min(CLAMP, (v - m[j]) / s[j])) : 0; } return z; }
function expS(z, x) {
  x[0] = 1; let k = 1;
  for (let j = 0; j < NB; j++) x[k++] = z[j];
  for (let j = 0; j < NB; j++) x[k++] = z[j] * z[j];
  for (let a = 0; a < NB; a++) for (let b = a + 1; b < NB; b++) x[k++] = z[a] * z[b];
  return x;
}
function expP(z, xr, zn, ls, x) {
  expS(z, x); let k = DS; const u = Math.max(-2.5, Math.min(2.5, xr)), v = Math.max(-1.5, Math.min(1.5, zn - 0.5)), loc = [u, v, u * u, v * v];
  x[k++] = u; x[k++] = v; x[k++] = u * u; x[k++] = v * v; x[k++] = u * v; x[k++] = ls;
  for (const w of loc) for (let j = 0; j < 6; j++) x[k++] = w * z[j];
  for (let j = 0; j < 3; j++) x[k++] = ls * z[j];
  return x;
}
const cellOf = (g, q, xr, zn) => ((CLASS[TYPES[g >> 1]] * NP + (g & 1)) * NQ + q) * NC + bin(xr, X0, XW) * NZ + bin(zn, Z0, ZW);
const dot = (b, x, D) => { let t = 0; for (let j = 0; j < D; j++) t += b[j] * x[j]; return t; };

// ---- ridge from sufficient statistics ----
const accNew = (D) => ({ D, xx: new Float64Array(D * D), xy: new Float64Array(D), yy: 0, n: 0 });
function acc(A, x, y) { const D = A.D; for (let a = 0; a < D; a++) { const xa = x[a]; if (xa === 0) continue; const r = a * D; for (let b = a; b < D; b++) A.xx[r + b] += xa * x[b]; A.xy[a] += xa * y; } A.yy += y * y; A.n++; }
function accSum(A, B) { const C = accNew(A.D); for (let i = 0; i < C.xx.length; i++) C.xx[i] = A.xx[i] + B.xx[i]; for (let i = 0; i < C.D; i++) C.xy[i] = A.xy[i] + B.xy[i]; C.yy = A.yy + B.yy; C.n = A.n + B.n; return C; }
function solve(A, lam) { // Cholesky on X'X + lam[j] on each diagonal (lam[0] = 0: the intercept is free)
  const D = A.D, L = Array.from({ length: D }, (_, a) => Float64Array.from({ length: D }, (__, b) => A.xx[Math.min(a, b) * D + Math.max(a, b)] + (a === b ? lam[a] : 0)));
  for (let j = 0; j < D; j++) {
    let s = L[j][j]; for (let k = 0; k < j; k++) s -= L[j][k] * L[j][k]; L[j][j] = Math.sqrt(Math.max(s, 1e-9));
    for (let i = j + 1; i < D; i++) { let t = L[i][j]; for (let k = 0; k < j; k++) t -= L[i][k] * L[j][k]; L[i][j] = t / L[j][j]; }
  }
  const w = new Float64Array(D), b = new Float64Array(D);
  for (let i = 0; i < D; i++) { let t = A.xy[i]; for (let k = 0; k < i; k++) t -= L[i][k] * w[k]; w[i] = t / L[i][i]; }
  for (let i = D - 1; i >= 0; i--) { let t = w[i]; for (let k = i + 1; k < D; k++) t -= L[k][i] * b[k]; b[i] = t / L[i][i]; }
  return b;
}
function sse(A, b) { const D = A.D; let q = 0, l = 0; for (let a = 0; a < D; a++) { l += b[a] * A.xy[a]; const r = a * D; for (let c = a; c < D; c++) q += (a === c ? 1 : 2) * b[a] * b[c] * A.xx[r + c]; } return A.yy - 2 * l + q; }
// Two penalties, one on the linear terms (lin: their indices) and one on the rest; the pair with the lowest two-fold out-of-fold error.
function cvRidge(F0, F1, lin) {
  const vec = (l1, l2) => Array.from({ length: F0.D }, (_, j) => (j === 0 ? 0 : lin.includes(j) ? l1 : l2));
  let best = null;
  for (const l1 of LAMS) for (const l2 of LAMS) { const v = vec(l1, l2), e = sse(F1, solve(F0, v)) + sse(F0, solve(F1, v)); if (!best || e < best.e) best = { e, l1, l2 }; }
  return { lam: { linear: best.l1, other: best.l2 }, coef: solve(accSum(F0, F1), vec(best.l1, best.l2)) };
}
const LIN_S = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], LIN_P = LIN_S.concat([DS, DS + 1, DS + 5]);

// ---- the location table: four levels, each shrunk toward the one above (K pitches of prior weight) ----
const sumsNew = () => ({ n: new Float64Array(NT), s: new Float64Array(NT), q: new Float64Array(NT) });
function table(sm, K) {
  const c0 = { n: new Float64Array(NC), s: new Float64Array(NC) }, c1 = { n: new Float64Array(NQ * NC), s: new Float64Array(NQ * NC) },
    c2 = { n: new Float64Array(NK * NQ * NC), s: new Float64Array(NK * NQ * NC) }, cq = { n: new Float64Array(NQ), s: new Float64Array(NQ) };
  let gn = 0, gs = 0;
  for (let i = 0; i < NT; i++) {
    const c = i % NC, q = Math.floor(i / NC) % NQ, k = Math.floor(i / (NC * NQ * NP)), n = sm.n[i], s = sm.s[i];
    c0.n[c] += n; c0.s[c] += s; c1.n[q * NC + c] += n; c1.s[q * NC + c] += s; c2.n[(k * NQ + q) * NC + c] += n; c2.s[(k * NQ + q) * NC + c] += s; cq.n[q] += n; cq.s[q] += s; gn += n; gs += s;
  }
  const g = gs / gn, sh = (n, s, parent) => (s + K * parent) / (n + K), out = new Float64Array(NT);
  for (let i = 0; i < NT; i++) {
    const c = i % NC, q = Math.floor(i / NC) % NQ, k = Math.floor(i / (NC * NQ * NP)), j1 = q * NC + c, j2 = (k * NQ + q) * NC + c;
    const e0 = sh(c0.n[c], c0.s[c], g), e1 = sh(c1.n[j1], c1.s[j1], e0 + cq.s[q] / cq.n[q] - g), e2 = sh(c2.n[j2], c2.s[j2], e1);
    out[i] = sh(sm.n[i], sm.s[i], e2);
  }
  return out;
}
const tsse = (t, sm) => { let e = 0; for (let i = 0; i < NT; i++) e += sm.q[i] - 2 * t[i] * sm.s[i] + sm.n[i] * t[i] * t[i]; return e; };

// The target, denoised (Claude's default): a ball in play's run value becomes the fit set's mean for its exit speed x launch angle cell
// (shrunk KB pitches toward the launch-angle bin's mean) plus its count's in-play offset; every other pitch keeps its own. D.Y holds it.
function denoise(D) {
  const isFit = (i) => D.OD[i] === 1, NCB = (NEV + 2) * (NLA + 2), cn = new Float64Array(NCB), cs = new Float64Array(NCB);
  const ln = new Float64Array(NLA + 2), ls = new Float64Array(NLA + 2), qn = new Float64Array(NQ), qs = new Float64Array(NQ); let n = 0, s = 0;
  for (let i = 0; i < D.n; i++) {
    const c = D.BB[i]; if (c < 0 || !isFit(i)) continue; const y = D.RV[i];
    cn[c]++; cs[c] += y; ln[c % (NLA + 2)]++; ls[c % (NLA + 2)] += y; qn[D.Q[i]]++; qs[D.Q[i]] += y; n++; s += y;
  }
  const la = Array.from(ls, (v, j) => (v + KB * s / n) / (ln[j] + KB)), cell = Array.from(cs, (v, c) => (v + KB * la[c % (NLA + 2)]) / (cn[c] + KB));
  for (let i = 0; i < D.n; i++) D.Y[i] = D.BB[i] < 0 ? D.RV[i] : cell[D.BB[i]] + qs[D.Q[i]] / qn[D.Q[i]] - s / n;
  // Stuff's count-neutral target: each pitch at its outcome class's fit-set mean of Y, a ball in play with a cell at the cell's value.
  const on = new Float64Array(6), os = new Float64Array(6); for (let i = 0; i < D.n; i++) if (isFit(i)) { on[D.OC[i]]++; os[D.OC[i]] += D.Y[i]; }
  const ov = Array.from(os, (v, j) => v / on[j]);
  for (let i = 0; i < D.n; i++) D.YS[i] = D.BB[i] >= 0 ? cell[D.BB[i]] : ov[D.OC[i]];
  return { inplay: n, outcome: OUTCOMES.map((o, j) => ({ outcome: o, pitches: on[j], runs: sig(ov[j]) })) };
}

// ---- the fit ----
function fit(D, say) {
  const dn = denoise(D);
  const isFit = (i) => D.OD[i] === 1, NG = TYPES.length * NP;
  const cqN = new Float64Array(NQ), cqS = new Float64Array(NQ), mom = Array.from({ length: NG }, () => ({ n: new Float64Array(NB), s: new Float64Array(NB), q: new Float64Array(NB) }));
  const sm = [sumsNew(), sumsNew()];
  let nFit = 0;
  for (let i = 0; i < D.n; i++) {
    if (!isFit(i)) continue; nFit++;
    const y = D.Y[i], c = cellOf(D.G[i], D.Q[i], D.XR[i], D.ZN[i]), f = sm[D.FD[i]], M = mom[D.G[i]];
    cqN[D.Q[i]]++; cqS[D.Q[i]] += y; f.n[c]++; f.s[c] += y; f.q[c] += y * y;
    for (let j = 0; j < NB; j++) { const v = D.F[i * NB + j]; if (fin(v)) { M.n[j]++; M.s[j] += v; M.q[j] += v * v; } }
  }
  const cm = Array.from(cqS, (s, q) => s / cqN[q]); let ysm = 0; for (let i = 0; i < D.n; i++) if (isFit(i)) ysm += D.YS[i]; ysm /= nFit;
  const center = mom.map((M) => Array.from(M.s, (s, j) => s / M.n[j])), scale = mom.map((M, g) => Array.from(M.q, (q, j) => Math.sqrt(q / M.n[j] - center[g][j] ** 2) || 1));
  const kErr = KS.map((K) => tsse(table(sm[0], K), sm[1]) + tsse(table(sm[1], K), sm[0])), K = KS[kErr.indexOf(Math.min(...kErr))];
  const tf = [table(sm[1], K), table(sm[0], K)]; // out-of-fold tables for the fit set's Location feature
  const both = sumsNew(); for (let i = 0; i < NT; i++) { both.n[i] = sm[0].n[i] + sm[1].n[i]; both.s[i] = sm[0].s[i] + sm[1].s[i]; }
  const tab = table(both, K);
  let lq = 0; for (let i = 0; i < D.n; i++) if (isFit(i)) lq += tf[D.FD[i]][cellOf(D.G[i], D.Q[i], D.XR[i], D.ZN[i])] ** 2;
  const lsd = Math.sqrt(lq / nFit);
  say(`fit set: ${nFit} pitches (2024-26, odd dates); location shrinkage K ${K} (two-fold CV over ${KS.join(', ')})`);
  const AS = Array.from({ length: NG }, () => [accNew(DS), accNew(DS)]), AP = Array.from({ length: NG }, () => [accNew(DP), accNew(DP)]);
  const z = new Float64Array(NB), xs = new Float64Array(DS), xp = new Float64Array(DP), f = new Float64Array(NB);
  for (let i = 0; i < D.n; i++) {
    if (!isFit(i)) continue; const g = D.G[i];
    for (let j = 0; j < NB; j++) f[j] = D.F[i * NB + j];
    zOf(f, center[g], scale[g], z);
    acc(AS[g][D.FD[i]], expS(z, xs), D.YS[i] - ysm);
    acc(AP[g][D.FD[i]], expP(z, D.XR[i], D.ZN[i], tf[D.FD[i]][cellOf(g, D.Q[i], D.XR[i], D.ZN[i])] / lsd, xp), D.Y[i]);
  }
  const groups = [];
  for (let g = 0; g < NG; g++) {
    const st = cvRidge(AS[g][0], AS[g][1], LIN_S), pt = cvRidge(AP[g][0], AP[g][1], LIN_P);
    groups.push({ type: TYPES[g >> 1], platoon: g & 1 ? 'opposite' : 'same', pitches: AS[g][0].n + AS[g][1].n, center: center[g].map(sig), scale: scale[g].map(sig),
      stuff: { lambda: st.lam, coef: Array.from(st.coef, sig) }, pitching: { lambda: pt.lam, coef: Array.from(pt.coef, sig) } });
  }
  const cells = Array.from({ length: NK }, (_, k) => Array.from({ length: NP }, (__, p) => Array.from({ length: NQ }, (___, q) => Array.from({ length: NX }, (____, x) =>
    Array.from({ length: NZ }, (_____, zz) => Math.round(1e5 * tab[((k * NP + p) * NQ + q) * NC + x * NZ + zz]) / 1e5)))));
  return { nFit, inplay: dn.inplay, outcome: dn.outcome, ysm: sig(ysm), K, kErr: kErr.map(sig), lsd: sig(lsd), cm: cm.map(sig), groups, cells };
}

// ---- scoring (any pitch): runs per pitch, the pitcher's view ----
function scoreRaw(M, g, f, xr, zn, q) {
  const G = M.groups[g], z = zOf(f, G.center, G.scale, new Float64Array(NB)), k = CLASS[TYPES[g >> 1]];
  const L = M.loc.cells[k][g & 1][q][bin(xr, X0, XW)][bin(zn, Z0, ZW)];
  return { stuff: dot(G.stuff.coef, expS(z, new Float64Array(DS)), DS), location: L, pitching: dot(G.pitching.coef, expP(z, xr, zn, L / M.l_scale, new Float64Array(DP)), DP) };
}
// p: a pitch with the cache's columns (pitch_type, stand, p_throws, balls, strikes, release_speed, ivb, hb, release_extension, release_pos_z,
// arm_angle, release_spin_rate, plate_x, plate_z, sz_top, sz_bot) and fb = { speed, ivb, hb }: the pitcher's primary fastball's means that game
// (the most-thrown of FF and SI, else FC). null when the type or a required value is missing; other missing values score at their group's mean.
function score(M, p) {
  const t = typeOf(p.pitch_type), fb = p.fb || {};
  if (!t || ![p.release_speed, p.ivb, p.hb, p.plate_x, p.plate_z, p.balls, p.strikes].every(fin) || !(p.sz_top > p.sz_bot)) return null;
  const n = (v) => (fin(v) ? v : NaN);
  const f = [p.release_speed, p.ivb, p.hb, n(p.release_extension), n(p.release_pos_z), n(p.arm_angle), n(p.release_spin_rate), p.release_speed - n(fb.speed), p.ivb - n(fb.ivb), p.hb - n(fb.hb)];
  const g = TYPES.indexOf(t) * 2 + (p.stand === p.p_throws ? 0 : 1);
  return scoreRaw(M, g, f, p.stand === 'R' ? -p.plate_x : p.plate_x, (p.plate_z - p.sz_bot) / (p.sz_top - p.sz_bot), p.balls * 3 + p.strikes);
}

function modelJson(o, Fm, D, man) {
  return { schema: 'b3-audit/1', packet: 'X2-model', title: 'The offline pitch model (Stuff, Location, Pitching): fitted coefficients and table', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run X2 --cache=CACHE' }, inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: man, seed: SEED },
    populations: [{ id: 'fit', unit: 'pitches', filter: '2024-26 regular seasons, odd dates (day of the month), scorable pitches', n: Fm.nFit }],
    metrics: {}, relations: [], tables: [], targets: [], gates: [],
    notes: ['Score with require("tools/lib/audit/X2").score(model.model, pitch); see the header comments of tools/lib/audit/X2.js for the pitch fields.',
      'Units: runs per pitch from the pitcher\'s side (xrv: rv = -delta_run_exp with balls in play denoised by exit speed x launch angle); x100 for runs per 100 pitches. Stuff is count-neutral (its target values each pitch at its outcome class\'s league mean, a ball in play at its exit speed x launch angle cell, minus the fit set\'s mean); Location and Pitching are count-aware and fitted on xrv.'],
    model: { target: 'xrv: rv = -delta_run_exp (runs per pitch, pitcher\'s view), with a ball in play\'s rv replaced by the fit set\'s mean for its exit speed x launch angle cell plus its count\'s in-play offset', types: TYPES, fold_in: FOLD_IN, loc_class: CLASS, base: BASE, base_units: UNITS, clamp_sd: CLAMP,
      stuff_terms: 'intercept, z(base) x10, z^2 x10, z_a*z_b (a<b, in base order) x45; z = (value - center) / scale clamped to +-5, missing = 0',
      pitching_terms: 'Stuff\'s 66, then u, v, u^2, v^2, u*v, Ls, [u, v, u^2, v^2] x z(speed, ivb, hb, ext, rel_z, arm), Ls x z(speed, ivb, hb); u = batter-relative x (ft, + inside, clamped +-2.5), v = zone height - 0.5 (clamped +-1.5), Ls = Location / l_scale',
      count_index: 'balls x 3 + strikes', count_mean: Fm.cm, stuff_target_mean: Fm.ysm, outcome_values: Fm.outcome, l_scale: Fm.lsd, groups: Fm.groups,
      loc: { shrink_k: Fm.K, x: 'batter-relative plate_x, ft (+ inside): 12 bins of 0.25 from -1.5 to 1.5 plus one open bin each end', z: '(plate_z - sz_bot) / (sz_top - sz_bot): 12 bins of 1/6 from -0.5 to 1.5 plus one open bin each end',
        dims: 'cells[class][platoon 0 same 1 opposite][count][x][z]', cells: Fm.cells } } };
}

async function run(o) {
  const say = (s) => console.log('  ' + s), D = await gather(o.cache, say), Fm = fit(D, say), man = cache.manifestHash(o.cache);
  const MJ = modelJson(o, Fm, D, man), bad = report.check(MJ);
  if (bad.length) throw new Error('X2-model fails the check:\n  ' + bad.join('\n  '));
  fs.writeFileSync(path.join(report.OUT, 'X2-model.json'), JSON.stringify(MJ) + '\n');
  say('model -> tools/lib/audit/out/X2-model.json (' + Math.round(fs.statSync(path.join(report.OUT, 'X2-model.json')).size / 1024) + ' KB)');
  if (process.env.X2_MODEL_ONLY) return;
  return require('./X2analyse').analyse(o, D, MJ.model, Fm, man);
}

module.exports = { run, score, scoreRaw, gather, fit, TYPES, CLASS, BASE, NB, DS, DP, expS, expP, zOf, cellOf, bin };
