// Packet P5: contact suppression and `shape` (docs/overhaul/phase1-packets.md; plan 4.1, 4.3, 4.4).
// node tools/audit.js run P5 --cache=CACHE [--engine=ECACHE]   writes tools/lib/audit/out/P5.json and docs/overhaul/briefs/P5.md.
// Per pitcher-season: exit speed against (EV), xwOBA on contact (XW) and ground-ball share (GB) on balls in play, each minus an expectation from
// ridge models fitted on the odd dates (day of the month) of 2024-26, per pitch type x platoon group, on X2's physics features (X2.expS: speed, ivb,
// hb, extension, release height, arm angle, spin, the gaps from the pitcher's fastball that game; squares and products) and location terms.
// The ladder of expectations: raw (none) / A (the batter's own level and the count) / B (+ physics) / C (+ location) / D (+ approach angles vaa, haa;
// the full model: the gating residual) / R (reduced: speed, location, count, batter: the only one the engine's cache can feed). Gate rules are below,
// fixed before any per-pitcher number was computed (Claude's defaults). X2's model file scores the same pitches (independence check).
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const cache = require('./cache');
const report = require('./report');
const X = require('./X2');

const SEED = 20261213, REPS = 1000, YRS = [2024, 2025, 2026], NB = X.NB, NBX = NB + 2, TYPES = X.TYPES;
const TG = ['ev', 'xw', 'gb'], SP = ['raw', 'A', 'B', 'C', 'D', 'R'];
const NF = 114, PH0 = 15, LO0 = 80, AP0 = 109, LAMS = [1, 10, 100, 1e3, 1e4, 1e5, 1e6], CLAMP = 5, SHR = 20;
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const OUTS = { strikeout: 1, field_out: 1, force_out: 1, sac_fly: 1, sac_bunt: 1, fielders_choice_out: 1, grounded_into_double_play: 2, double_play: 2, strikeout_double_play: 2, sac_fly_double_play: 2, sac_bunt_double_play: 2, triple_play: 3 };
const COLS = ['game_pk', 'game_date', 'inning', 'pc', 'pitcher', 'batter', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'ivb', 'hb', 'release_extension',
  'release_pos_z', 'arm_angle', 'release_spin_rate', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'delta_run_exp', 'events', 'inplay', 'bunt', 'launch_speed', 'bb_type',
  'estimated_woba_using_speedangle', 'vaa', 'haa'];
// The gate rule (plan 4.4, "a residual that needs its own hook"), pitchers: split-half SB >= 0.25 with the interval's lower end > 0.10, and material:
// the value of +1 SD of the TRUE residual (noise removed: cov(half A, other half's runs allowed on balls in play per batter faced) / sqrt(cov(half A, half B)), both ways, times batters faced per 9 innings) is >= 0.10 runs per 9 innings
// in size with its interval excluding 0. Verdict three-state as P1: pass, fail, inconclusive when only the n >= 150 floor fails; replicated = 2026 the same.
// pass = a residual remains and needs its own hook; fail = it emerges from the rest. G-SOFT: the EV residual (the hook pit.soft scales exit speed);
// G-SOFT-xw: the same on xwOBA on contact (secondary, listed beside it); G-SHAPE: the GB % residual in the full model D (break and approach angle
// held): pass = `shape` stays (a ground-ball tilt beyond break and approach angle remains), fail = `shape` retires.
const RULE = 'the full model\'s (D) residual per pitcher-season (250+ batters faced, 30+ balls in play in each half): split-half SB >= 0.25 and its interval\'s lower end > 0.10, and the value of +1 SD of the true residual (noise removed) >= 0.10 runs per 9 innings in size with its interval excluding 0, in 2025, n >= 150 (inconclusive when only n is under 150); replicated = the same verdict in 2026';
const fin = Number.isFinite, r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null), r4 = (x) => (fin(x) ? Math.round(x * 1e4) / 1e4 : null);
const typeOf = (t) => (X.CLASS[t] !== undefined ? t : { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' }[t] || null);
const ix = (a, b) => Array.from({ length: b - a }, (_, i) => a + i);

// ---- one pass: every ball in play (not a bunt) with its features, targets and pitcher-season ----
// each (R2.3b, optional): a row source in place of the cache, each(onRow) resolving with the row count (pitchladder.js's G-SOFT row).
async function gather(dir, eng, say, each) {
  const cap = 700000, D = { n: 0, F: new Float32Array(cap * NBX), XR: new Float32Array(cap), ZN: new Float32Array(cap), EV: new Float32Array(cap), XW: new Float32Array(cap), GB: new Float32Array(cap),
    RV: new Float32Array(cap), Q: new Int8Array(cap), G: new Int8Array(cap), OD: new Int8Array(cap), FD: new Int8Array(cap), YR: new Int8Array(cap), PS: new Int32Array(cap), BK: new Int32Array(cap),
    GM: new Int32Array(cap), H: new Int8Array(cap), skip: 0, drop: 0, outs: 0, pa: 0, samples: [] };
  const ps = new Map(), bks = new Map(), P = []; let buf = [], pk = null;
  const flush = () => {
    const prim = {};
    for (const r of buf) { const c = (prim[r.pitcher] = prim[r.pitcher] || { FF: 0, SI: 0, FC: 0 }); if (c[r.pitch_type] !== undefined) c[r.pitch_type]++; }
    for (const id in prim) {
      const c = prim[id], t = c.FF + c.SI > 0 ? (c.FF >= c.SI ? 'FF' : 'SI') : c.FC > 0 ? 'FC' : null, m = { s: [0, 0, 0], n: [0, 0, 0] };
      if (t) for (const r of buf) if (r.pitcher === +id && r.pitch_type === t) [r.release_speed, r.ivb, r.hb].forEach((v, j) => { if (fin(v)) { m.s[j] += v; m.n[j]++; } });
      prim[id] = m.n.map((n, j) => (n ? m.s[j] / n : NaN));
    }
    for (const r of buf) {
      const y = +r.game_date.slice(0, 4), key = y + ':' + r.pitcher;
      let k = ps.get(key); if (k === undefined) { k = P.length; ps.set(key, k); P.push({ y, id: r.pitcher, pa: 0, gs: 0, games: new Map() }); }
      const e = P[k], gm = e.games.get(r.game_pk) || { d: r.game_date, pa: 0 }; e.games.set(r.game_pk, gm);
      if (r.events && !NOT_PA.test(r.events)) { e.pa++; gm.pa++; D.pa++; D.outs += OUTS[r.events] || 0; }
      if (r.pc === 0 && r.inning === 1) e.gs++;
      const t = typeOf(r.pitch_type);
      if (r.inplay !== 1 || r.bunt === 1 || !t || !fin(r.release_speed) || !fin(r.plate_x) || !fin(r.plate_z) || !(r.sz_top > r.sz_bot) || !(r.balls >= 0 && r.balls <= 3 && r.strikes >= 0 && r.strikes <= 2) ||
        (r.stand !== 'L' && r.stand !== 'R') || (!eng && !(fin(r.ivb) && fin(r.hb)))) { continue; }
      if (!fin(r.launch_speed) || !r.bb_type || (!eng && !fin(r.estimated_woba_using_speedangle)) || (!eng && !fin(r.delta_run_exp))) { D.drop++; continue; }
      const f = prim[r.pitcher], i = D.n, hf = r.p_throws === 'R' ? 1 : -1;
      [r.release_speed, r.ivb, r.hb, r.release_extension, r.release_pos_z, r.arm_angle, r.release_spin_rate, r.release_speed - f[0], r.ivb - f[1], r.hb - f[2], r.vaa, r.haa === null ? null : hf * r.haa]
        .forEach((v, j) => { D.F[i * NBX + j] = v === null || v === undefined ? NaN : v; });
      D.XR[i] = r.stand === 'R' ? -r.plate_x : r.plate_x; D.ZN[i] = (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot);
      D.EV[i] = r.launch_speed; D.XW[i] = eng ? NaN : r.estimated_woba_using_speedangle; D.GB[i] = r.bb_type === 'ground_ball' ? 1 : 0; D.RV[i] = eng ? 0 : r.delta_run_exp; // runs allowed (+ = bad for the pitcher)
      D.Q[i] = r.balls * 3 + r.strikes; D.G[i] = TYPES.indexOf(t) * 2 + (r.stand === r.p_throws ? 0 : 1); D.OD[i] = +r.game_date.slice(8, 10) % 2; D.FD[i] = r.game_pk % 2; D.YR[i] = y;
      const bkey = y + ':' + r.batter; let b = bks.get(bkey); if (b === undefined) { b = bks.size; bks.set(bkey, b); }
      D.PS[i] = k; D.BK[i] = b; D.GM[i] = r.game_pk; if (!eng && i % 2500 === 0) D.samples.push(Object.assign({}, r, { fb: { speed: f[0], ivb: f[1], hb: f[2] } }));
      D.n++;
    }
    buf = [];
  };
  const onRow = (r) => { if (r.game_pk !== pk) { flush(); pk = r.game_pk; } buf.push(r); };
  const n = await (each ? each(onRow) : cache.each(dir, onRow, { cols: COLS }));
  flush();
  for (const e of P) { // halves: each pitcher-season's games alternated by date (P1's split)
    const g = [...e.games].sort((a, b) => (a[1].d < b[1].d ? -1 : a[1].d > b[1].d ? 1 : a[0] - b[0])); e.half = new Map(g.map(([q], j) => [q, j % 2])); e.paH = [0, 0];
    g.forEach(([q, gm], j) => { e.paH[j % 2] += gm.pa; });
  }
  for (let i = 0; i < D.n; i++) D.H[i] = P[D.PS[i]].half.get(D.GM[i]);
  D.P = P; D.nb = bks.size; D.bf9 = 27 * D.pa / D.outs;
  say(`pass: ${n} pitches, ${D.n} balls in play kept (${D.drop} more dropped: exit speed, batted-ball type or xwOBA missing), ${P.length} pitcher-seasons, ${D.bf9.toFixed(2)} batters faced per 9 innings`);
  return D;
}

// ---- the batter's own level (excluding this pitcher's balls in play, shrunk SHR toward the league's), z-scored: control columns 1-3 ----
function controls(D, tg) {
  const C = TG.map(() => new Float32Array(D.n));
  TG.forEach((t, c) => {
    if (!tg.includes(t)) return; const Y = D[t.toUpperCase()], bs = new Float64Array(D.nb), bn = new Float64Array(D.nb), pS = new Map(), pN = new Map(); let m = 0;
    for (let i = 0; i < D.n; i++) { const b = D.BK[i], k = b * 8192 + D.PS[i]; bs[b] += Y[i]; bn[b]++; pS.set(k, (pS.get(k) || 0) + Y[i]); pN.set(k, (pN.get(k) || 0) + 1); m += Y[i]; }
    m /= D.n; let q = 0;
    for (let i = 0; i < D.n; i++) { const k = D.BK[i] * 8192 + D.PS[i]; C[c][i] = (bs[D.BK[i]] - pS.get(k) + SHR * m) / (bn[D.BK[i]] - pN.get(k) + SHR) - m; q += C[c][i] ** 2; }
    const sd = Math.sqrt(q / D.n) || 1; for (let i = 0; i < D.n; i++) C[c][i] /= sd;
  });
  return C;
}

// ---- features: the design vector (NF columns) of ball in play i ----
function design(D, C, mom, i, x, z) {
  const g = D.G[i], m = mom[g]; x.fill(0); x[0] = 1;
  for (let j = 0; j < NBX; j++) { const v = D.F[i * NBX + j]; z[j] = fin(v) ? Math.max(-CLAMP, Math.min(CLAMP, (v - m.c[j]) / m.s[j])) : 0; }
  for (let c = 0; c < 3; c++) x[1 + c] = C[c][i]; if (D.Q[i] > 0) x[3 + D.Q[i]] = 1;
  const tmp = X.expS(z, new Float64Array(X.DS)); for (let k = 1; k < X.DS; k++) x[PH0 + k - 1] = tmp[k];
  const u = Math.max(-2.5, Math.min(2.5, D.XR[i])), v = Math.max(-1.5, Math.min(1.5, D.ZN[i] - 0.5)), w = [u, v, u * u, v * v]; x[LO0] = u; x[LO0 + 1] = v; x[LO0 + 2] = u * u; x[LO0 + 3] = v * v; x[LO0 + 4] = u * v;
  for (let a = 0; a < 4; a++) for (let j = 0; j < 6; j++) x[LO0 + 5 + a * 6 + j] = w[a] * z[j];
  x[AP0] = z[10]; x[AP0 + 1] = z[11]; x[AP0 + 2] = z[10] * z[10]; x[AP0 + 3] = z[10] * v; x[AP0 + 4] = z[11] * u;
  return x;
}
const specOf = (t) => { // column subsets (ascending) of each expectation; t = the target's own control column
  const A = [0, 1 + t].concat(ix(4, 15)), B = A.concat(ix(PH0, LO0)), Cc = B.concat(ix(LO0, AP0)), R = A.concat([PH0, PH0 + 10], ix(LO0, LO0 + 5), [LO0 + 5, LO0 + 11]);
  return { A, B, C: Cc, D: Cc.concat(ix(AP0, NF)), R };
};
const LIN = new Set(ix(PH0, PH0 + 10).concat([LO0, LO0 + 1, AP0, AP0 + 1]));

// ---- ridge from sufficient statistics (as X2: Cholesky on X'X + lam; two-fold CV by game_pk parity picks two penalties) ----
function sub(A, idx, t) {
  const d = idx.length, o = { D: d, xx: new Float64Array(d * d), xy: new Float64Array(d), yy: A.yy[t], n: A.n };
  for (let a = 0; a < d; a++) { o.xy[a] = A.xy[t][idx[a]]; for (let b = a; b < d; b++) o.xx[a * d + b] = A.xx[idx[a] * NF + idx[b]]; }
  return o;
}
function solve(A, lam) {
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
function sse(A, b) { const D = A.D; let q = 0, l = 0; for (let a = 0; a < D; a++) { l += b[a] * A.xy[a]; for (let c = a; c < D; c++) q += (a === c ? 1 : 2) * b[a] * b[c] * A.xx[a * D + c]; } return A.yy - 2 * l + q; }
function ridge(F0, F1, idx, t) {
  const A0 = sub(F0, idx, t), A1 = sub(F1, idx, t), tot = { D: A0.D, xx: A0.xx.map((v, j) => v + A1.xx[j]), xy: A0.xy.map((v, j) => v + A1.xy[j]), yy: A0.yy + A1.yy, n: A0.n + A1.n };
  const vec = (l1, l2) => idx.map((c) => (c === 0 ? 0 : c < 15 ? 1 : LIN.has(c) ? l1 : l2)); let best = null;
  for (const l1 of LAMS) for (const l2 of LAMS) { const v = vec(l1, l2), e = sse(A1, solve(A0, v)) + sse(A0, solve(A1, v)); if (!best || e < best.e) best = { e, l1, l2 }; }
  return { idx, coef: solve(tot, vec(best.l1, best.l2)), lam: [best.l1, best.l2] };
}

function fit(D, C, mom, tg, say) {
  const NG = TYPES.length * 2, x = new Float64Array(NF), z = new Float64Array(NBX);
  const AC = Array.from({ length: NG }, () => [0, 1].map(() => ({ xx: new Float64Array(NF * NF), xy: TG.map(() => new Float64Array(NF)), yy: TG.map(() => 0), n: 0 })));
  for (let i = 0; i < D.n; i++) {
    if (!D.OD[i]) continue; const A = AC[D.G[i]][D.FD[i]]; design(D, C, mom, i, x, z);
    for (let a = 0; a < NF; a++) { const xa = x[a]; if (xa === 0) continue; for (let b = a; b < NF; b++) A.xx[a * NF + b] += xa * x[b]; TG.forEach((t, c) => { A.xy[c][a] += xa * D[t.toUpperCase()][i]; }); }
    TG.forEach((t, c) => { A.yy[c] += D[t.toUpperCase()][i] ** 2; }); A.n++;
  }
  const M = AC.map((f, g) => { const o = {}; TG.forEach((t, c) => { if (!tg.includes(t)) return; const sp = specOf(c); o[t] = {}; for (const s of Object.keys(sp)) o[t][s] = ridge(f[0], f[1], sp[s], c); }); return o; });
  say(`fit: ${AC.reduce((s, f) => s + f[0].n + f[1].n, 0)} balls in play on odd dates, ${NG} groups, ${tg.length} targets x ${Object.keys(specOf(0)).length} expectations (ridge penalties by two-fold CV)`);
  return M;
}

// ---- residuals of every ball in play, then per pitcher-season sums by half (rows kept by `keep`) ----
function resid(D, C, mom, M, tg, specs) {
  const x = new Float64Array(NF), z = new Float64Array(NBX), R = {};
  for (const t of tg) for (const s of specs) R[t + '_' + s] = new Float32Array(D.n);
  for (let i = 0; i < D.n; i++) {
    const g = D.G[i]; design(D, C, mom, i, x, z);
    for (const t of tg) for (const s of specs) { const y = D[t.toUpperCase()][i]; let p = 0; if (s !== 'raw') { const m = M[g][t][s]; for (let a = 0; a < m.idx.length; a++) p += m.coef[a] * x[m.idx[a]]; } R[t + '_' + s][i] = y - p; }
  }
  return R;
}
function aggregate(D, R, keep, X2s) {
  const V = {}; for (const y of D.years) V[y] = {}; const keys = Object.keys(R), nPS = D.P.length;
  const sum = {}; keys.forEach((k) => { sum[k] = new Float64Array(nPS * 2); }); const cnt = new Float64Array(nPS * 2), rv = new Float64Array(nPS * 2), x2 = [0, 1, 2].map(() => new Float64Array(nPS));
  for (let i = 0; i < D.n; i++) {
    if (!keep(i)) continue; const j = D.PS[i] * 2 + D.H[i]; cnt[j]++; rv[j] += D.RV[i]; keys.forEach((k) => { sum[k][j] += R[k][i]; });
    if (X2s) for (let q = 0; q < 3; q++) x2[q][D.PS[i]] += X2s[q][i];
  }
  D.P.forEach((e, k) => {
    if (e.pa < 250) return; const n = [cnt[2 * k], cnt[2 * k + 1]], N = n[0] + n[1]; if (!N) return;
    const m = {}; keys.forEach((q) => { m[q] = [(sum[q][2 * k] + sum[q][2 * k + 1]) / N, n[0] ? sum[q][2 * k] / n[0] : NaN, n[1] ? sum[q][2 * k + 1] / n[1] : NaN]; });
    V[e.y][k] = { id: e.id, n, N, pa: e.pa, paH: e.paH, sp: e.gs >= 0.5 * e.games.size, m, v: [rv[2 * k] / Math.max(1, e.paH[0]), rv[2 * k + 1] / Math.max(1, e.paH[1])], x2: X2s ? x2.map((a) => a[k] / N) : null };
  });
  return V;
}

// ---- statistics ----
const cov = (a, b) => { const ma = S.mean(a), mb = S.mean(b); let s = 0; for (let i = 0; i < a.length; i++) s += (a[i] - ma) * (b[i] - mb); return s / (a.length - 1); };
function stats(V, D, rng, key, o) { // one residual's numbers: ladder, split-half by season, year to year, value (in the pitcher's favor, + = runs saved), roles
  const mh = o.minH || 30, out = { half: {}, y2y: [], val: {}, dist: {} }, half = (y, sel) => Object.values(V[y]).filter((e) => (sel ? sel(e) : true) && e.n[0] >= mh && e.n[1] >= mh);
  const boot = (a, b, sb) => { const bt = S.bootstrap(a.length, (q) => { const r = S.corr(q.map((i) => a[i]), q.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; }, rng, { reps: REPS }); return { r: r3(bt.est), sb: sb ? r3(bt.est) : undefined, n: a.length, ci: bt.ci.map(r3) }; };
  for (const y of D.years) {
    const z = half(y); if (z.length < 30) continue;
    const a = Object.values(V[y]).map((e) => e.m[key][0]); out.dist[y] = { n: a.length, mean: r3(S.mean(a)), sd: r3(S.sd(a)), p: { 5: r3(S.quantiles(a, [5])[5]), 25: r3(S.quantiles(a, [25])[25]), 50: r3(S.quantiles(a, [50])[50]), 75: r3(S.quantiles(a, [75])[75]), 95: r3(S.quantiles(a, [95])[95]) } };
    out.half[y] = boot(z.map((e) => e.m[key][1]), z.map((e) => e.m[key][2]), true);
    const ra = z.map((e) => e.m[key][1]), rb = z.map((e) => e.m[key][2]), va = z.map((e) => e.v[0]), vb = z.map((e) => e.v[1]), b9 = D.bf9;
    const f = (q) => { const A = q.map((i) => ra[i]), B = q.map((i) => rb[i]), c = cov(A, B); return c > 1e-12 ? (((cov(A, q.map((i) => vb[i])) + cov(B, q.map((i) => va[i]))) / 2) / Math.sqrt(c)) * b9 : 0; };
    const bt = S.bootstrap(z.length, f, rng, { reps: REPS }); out.val[y] = { value: r4(bt.est), n: z.length, ci: bt.ci.map(r4), sd_true: r4(Math.sqrt(Math.max(0, cov(ra, rb)))) };
    if (o.slope !== undefined) { // descriptive: the league's runs-per-unit slope of the target (all balls in play) x the true SD x balls in play per 9 innings
      const g = (q) => Math.sqrt(Math.max(0, cov(q.map((i) => ra[i]), q.map((i) => rb[i])))) * o.slope * o.bip9, bm = S.bootstrap(z.length, g, rng, { reps: REPS }); out.valm = out.valm || {};
      out.valm[y] = { value: r4(bm.est), n: z.length, ci: bm.ci.map(r4), slope: r4(o.slope) };
    }
  }
  if (!o.noY2y) for (const y of D.years.slice(0, -1)) {
    const nx = new Map(Object.values(V[y + 1]).map((e) => [e.id, e])), w = Object.values(V[y]).filter((e) => nx.has(e.id)); if (w.length < 30) continue;
    out.y2y.push(Object.assign({ from: y, to: y + 1 }, boot(w.map((e) => e.m[key][0]), w.map((e) => nx.get(e.id).m[key][0]))));
  }
  const y0 = D.years[1]; if (V[y0]) for (const [nm, sel] of [['sp', (e) => e.sp], ['rp', (e) => !e.sp]]) { const z = half(y0, sel); if (z.length >= 30) out[nm] = boot(z.map((e) => e.m[key][1]), z.map((e) => e.m[key][2]), true); }
  return out;
}
// the gate: the full model's residual, 2025 then 2026
function verdict(st, y) {
  const h = st.half[y], v = st.val[y]; if (!h || !v) return { verdict: 'fail', n: 0 };
  const rel = h.r >= 0.25 && h.ci[0] > 0.10, mat = Math.abs(v.value) >= 0.10 && (v.ci[0] > 0 || v.ci[1] < 0), ok = rel && mat;
  return { verdict: ok ? (h.n >= 150 ? 'pass' : 'inconclusive') : 'fail', rel, mat, sb: h.r, sbCi: h.ci, val: v.value, valCi: v.ci, n: h.n };
}

async function load(dir, eng, say, rng, tg, specs, X2M) {
  return prep(await gather(dir, eng, say), say, tg, specs, X2M);
}
// After the pass: the controls, each group's feature moments, the fits and the residuals (R2.3b: split out of load, so a gathered D from
// another source runs the same steps).
function prep(D, say, tg, specs, X2M) {
  D.years = [...new Set(D.P.map((e) => e.y))].sort();
  const C = controls(D, tg), mom = Array.from({ length: TYPES.length * 2 }, () => ({ c: new Float64Array(NBX), s: new Float64Array(NBX), n: new Float64Array(NBX), q: new Float64Array(NBX) }));
  for (let i = 0; i < D.n; i++) if (D.OD[i]) for (let j = 0; j < NBX; j++) { const v = D.F[i * NBX + j], m = mom[D.G[i]]; if (fin(v)) { m.n[j]++; m.c[j] += v; m.q[j] += v * v; } }
  for (const m of mom) for (let j = 0; j < NBX; j++) { const c = m.c[j] / (m.n[j] || 1); m.s[j] = Math.sqrt(Math.max(0, m.q[j] / (m.n[j] || 1) - c * c)) || 1; m.c[j] = c; }
  const M = fit(D, C, mom, tg, say), R = resid(D, C, mom, M, tg, specs);
  let X2s = null;
  if (X2M) { // X2's own scores (run value per pitch, pitcher's view) of the same balls in play: the independence check
    X2s = [0, 1, 2].map(() => new Float32Array(D.n)); const f = new Float64Array(NB);
    for (let i = 0; i < D.n; i++) { for (let j = 0; j < NB; j++) f[j] = D.F[i * NBX + j]; const s = X.scoreRaw(X2M, D.G[i], f, D.XR[i], D.ZN[i], D.Q[i]); X2s[0][i] = 100 * s.stuff; X2s[1][i] = 100 * s.location; X2s[2][i] = 100 * s.pitching; }
  }
  return { D, C, M, R, X2s, mom };
}

async function run(o) {
  const say = (s) => console.log('  ' + s), B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), man = cache.manifestHash(o.cache);
  const X2M = JSON.parse(fs.readFileSync(path.join(report.OUT, 'X2-model.json'), 'utf8')).model;
  const L = await load(o.cache, false, say, rng, TG, SP, X2M), { D } = L; D.nOdd = 0; for (let i = 0; i < D.n; i++) D.nOdd += D.OD[i];
  // parity: X2.score(model, pitch) on the cache's own rows equals the batch scorer used above
  let worst = 0; D.samples.forEach((p, k) => { const s = X.score(X2M, p), i = k * 2500, f = new Float64Array(NB); for (let j = 0; j < NB; j++) f[j] = D.F[i * NBX + j]; const t = X.scoreRaw(X2M, D.G[i], f, D.XR[i], D.ZN[i], D.Q[i]); worst = Math.max(worst, Math.abs(s.stuff - t.stuff), Math.abs(s.pitching - t.pitching)); });
  say(`X2.score parity on ${D.samples.length} rows: largest difference ${worst.toExponential(2)}`);
  if (worst > 1e-4) throw new Error('X2.score disagrees with the batch scorer (' + worst + '): stop rule');
  const all = aggregate(D, L.R, () => true, L.X2s), oos = aggregate(D, L.R, (i) => !D.OD[i], null);
  const slope = {}; for (const t of TG) { const Y = D[t.toUpperCase()]; let my = 0, mr = 0; for (let i = 0; i < D.n; i++) { my += Y[i]; mr += D.RV[i]; } my /= D.n; mr /= D.n; let c = 0, v = 0; for (let i = 0; i < D.n; i++) { c += (Y[i] - my) * (D.RV[i] - mr); v += (Y[i] - my) ** 2; } slope[t] = c / v; }
  const bip9 = D.bf9 * D.n / D.pa, ST = {}; for (const k of Object.keys(L.R)) ST[k] = stats(all, D, rng, k, { slope: slope[k.split('_')[0]], bip9 });
  const IND = {}; for (const k of ['ev_D', 'xw_D', 'gb_D', 'ev_C']) { // independence: the residual against X2's Stuff, Location and Pitching (per 100 pitches, over the pitcher's balls in play), 2025
    const z = Object.values(all[2025]); IND[k] = ['stuff', 'loc', 'pit'].map((nm, q) => { const a = z.map((e) => e.m[k][0]), b = z.map((e) => e.x2[q]); const bt = S.bootstrap(z.length, (ix) => S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])), rng, { reps: REPS }); return { x: nm, r: r3(bt.est), n: z.length, ci: bt.ci.map(r3) }; }); }
  const OOS = {}; for (const t of TG) OOS[t] = stats(oos, D, rng, t + '_D', { minH: 15 });
  let E = null;
  if (o.engine) {
    const e = await load(o.engine, true, say, rng, ['ev', 'gb'], ['raw', 'A', 'R'], null), ea = aggregate(e.D, e.R, () => true, null);
    E = { D: e.D, ST: {}, V: ea }; for (const k of Object.keys(e.R)) E.ST[k] = stats(ea, e.D, rng, k, { noY2y: true });
    E.players = {}; for (const y of e.D.years) { try { E.players[y] = JSON.parse(fs.readFileSync(path.join(o.engine, 'players-' + y + '.json'), 'utf8')).players; } catch (err) { /* none */ } }
  }
  if (E) { // the engine's residuals against its own hooks: Deception (pit.soft), Velocity, the arsenal's mean shape
    E.hooks = {}; const ys = E.D.years, rows = [];
    for (const y of ys) for (const e of Object.values(E.V[y])) { const p = (E.players[y] || {})['p' + e.id]; if (!p || !p.ratings) continue; const sh = Object.values(p.arsenal || {}).map((a) => a.shape); rows.push({ ev: e.m.ev_R[0], gb: e.m.gb_R[0], dec: p.ratings.deception, vel: p.ratings.velocity, cmd: p.ratings.command, shape: sh.length ? S.mean(sh) : 0 }); }
    const rr = (a, b) => { const bt = S.bootstrap(rows.length, (ix) => S.corr(ix.map((i) => rows[i][a]), ix.map((i) => rows[i][b])), rng, { reps: REPS }); return { r: r3(bt.est), n: rows.length, ci: bt.ci.map(r3) }; };
    E.hooks = { ev_deception: rr('ev', 'dec'), ev_velocity: rr('ev', 'vel'), ev_command: rr('ev', 'cmd'), gb_shape: rr('gb', 'shape'), gb_velocity: rr('gb', 'vel'), gb_deception: rr('gb', 'dec') };
  }
  return require('./P5brief').write({ o, man, D, V: all, ST, OOS, IND, E, slope, bip9, RULE, verdict, SEED });
}

module.exports = { run, gather, prep, design, fit, resid, aggregate, stats, verdict, RULE, TG, SP, COLS };
