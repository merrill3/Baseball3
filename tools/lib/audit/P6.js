// Packet P6: velocity and speed separation (docs/overhaul/phase1-packets.md; plan 4.1, 4.3, 4.4).
// node tools/audit.js run P6 --cache=CACHE [--engine=ECACHE]   writes tools/lib/audit/out/P6.json and docs/overhaul/briefs/P6.md.
//  G-VELO: a mph of the primary fastball's speed against whiff, chase, K %, BB %, exit speed and run value: (a) the same pitcher season to
//          season (first differences), (b) the same pitcher game to game (within pitcher-season, weighted), (c) across pitchers; the engine's
//          slopes beside (its cache has speed, whiff, K, BB, chase and exit speed, no run value or break); the multivariate cross-section
//          (run value on speed + X2's movement term + X2's Location term); perceived speed per foot of extension.
//  G-SEP:  secondary pitches' whiff per swing (and run value) on their own physics and location plus that game's fastball speed (= minus the
//          speed gap, own speed held), within pitcher-season and type (the gate) and across pitchers (descriptive).
// The gate rules below were written, and committed, before any number of this packet was computed (Claude's defaults; see the brief).
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const cache = require('./cache');
const report = require('./report');
const X = require('./X2');

const SEED = 20261213, REPS = 1000, YRS = [2024, 2025, 2026], MIN_N = 150;
const GATES = {
  velo: 'G-VELO (measurement and sign): in 2025 the primary fastball\'s speed has a positive slope on whiff per swing whose 95% interval lies above 0 in all three views (the same pitcher 2024 -> 2025 by first differences, n pairs >= 150; the same pitcher game to game, n pitcher-seasons >= 150; across pitchers, n pitcher-seasons >= 150), and the same sign in 2026; pass = all of that; inconclusive = only an n floor fails; fail = an interval does not lie above 0. Slopes of the other outcomes are targets, not gated. The engine\'s slopes sit beside, described only',
  veloEngine: 'G-VELO-engine (is the engine\'s mph the size of MLB\'s?): the engine\'s across-pitcher whiff-per-swing slope per mph, in each of its seasons, lies inside MLB\'s 2025 across-pitcher 95% interval: pass if both seasons do, fail if either lies outside (too weak below, too strong above); inconclusive if MLB\'s n < 150 or no engine cache',
  sep: 'G-SEP (a real interaction, plan 4.4): secondary pitches (SL, ST, CU, CH, FS) swung at; whiff per swing on own speed, break (induced vertical, arm-side), spin, location (batter-relative x, height, squares, product), platoon, and that game\'s primary-fastball speed, separately by type, within each pitcher-season (fixed effect per pitcher-season and type, cells with 30+ swings); lift = 1 + beta x delta / mean whiff per swing, pooled over the types by swing share, delta = the SD of primary-fastball speed across 2025\'s qualifying pitcher-seasons. Pass: the 2025 lift\'s 95% interval (cluster bootstrap over pitcher-seasons) excludes 1, |lift - 1| >= 0.05, and the 2026 lift has the same sign; inconclusive if 2025\'s n pitcher-seasons < 150; fail otherwise. Across-pitcher and run-value versions are described, not gated'
};
const TYPES = X.TYPES, SEC = [3, 4, 5, 6, 7]; // SL ST CU CH FS
const FBT = ['FF', 'SI', 'FC'];
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'inning', 'pc', 'pitcher', 'pitch_type', 'release_speed', 'effective_speed', 'release_extension', 'zone', 'swing', 'whiff', 'events', 'launch_speed', 'inplay', 'delta_run_exp'];
const fin = Number.isFinite;
const r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null), r4 = (x) => (fin(x) ? Math.round(x * 1e4) / 1e4 : null);

// ---- one pass over a cache: season and game accumulators per pitcher-season ----
const acc = () => ({ n: 0, rvn: 0, rv: 0, sw: 0, wh: 0, ooz: 0, oozsw: 0, pa: 0, k: 0, bb: 0, bip: 0, ev: 0 });
function add(a, r) {
  a.n++; if (fin(r.delta_run_exp)) { a.rvn++; a.rv -= r.delta_run_exp; }
  if (r.swing === 1) { a.sw++; if (r.whiff === 1) a.wh++; }
    if (r.events && !NOT_PA.test(r.events)) { a.pa++; if (/^strikeout/.test(r.events)) a.k++; else if (r.events === 'walk' || r.events === 'intentional_walk') a.bb++; }
  if (r.inplay === 1 && fin(r.launch_speed)) { a.bip++; a.ev += r.launch_speed; }
}
// metric = [id, unit, numerator, denominator, scale]; value = scale x num / den (null when the denominator is 0)
const MET = [['whiff', '% of swings', (a) => a.wh, (a) => a.sw, 100], ['chase', '% of out-of-zone pitches swung at', (a) => a.oozsw, (a) => a.ooz, 100],
  ['k', '% of PA', (a) => a.k, (a) => a.pa, 100], ['bb', '% of PA', (a) => a.bb, (a) => a.pa, 100], ['ev', 'mph, balls in play', (a) => a.ev, (a) => a.bip, 1],
  ['rv', 'runs / 100 pitches, pitcher\'s view', (a) => a.rv, (a) => a.rvn, 100]];
const val = (m, a) => { const d = m[3](a); return d > 0 ? m[4] * m[2](a) / d : null; };

async function gather(dir, years, cap, say) {
  const ps = new Map(), P = [], R = { PS: new Int32Array(cap), GK: new Float64Array(cap), T: new Int8Array(cap), SPD: new Float32Array(cap), EFF: new Float32Array(cap), EXT: new Float32Array(cap), n: 0 };
  const rows = []; // compact row objects would be heavy; keep per-pitch fields in typed arrays and replay them
  const keep = { sw: new Int8Array(cap), wh: new Int8Array(cap), zone: new Int8Array(cap), pa: new Int8Array(cap), k: new Int8Array(cap), bb: new Int8Array(cap), ev: new Float32Array(cap).fill(NaN), rv: new Float32Array(cap).fill(NaN) };
  const games = new Map(); let n = 0;
  n = await cache.each(dir, (r, i) => {
    const y = +r.game_date.slice(0, 4), key = y + ':' + r.pitcher; let k = ps.get(key);
    if (k === undefined) { k = P.length; ps.set(key, k); P.push({ y, pid: r.pitcher, g: new Set(), gs: new Set() }); }
    const e = P[k]; e.g.add(r.game_pk); if (r.pc === 0 && r.inning === 1) e.gs.add(r.game_pk);
    R.PS[i] = k; R.GK[i] = r.game_pk; R.T[i] = FBT.indexOf(r.pitch_type) + 1; R.SPD[i] = r.release_speed === null ? NaN : r.release_speed;
    R.EFF[i] = r.effective_speed === null ? NaN : r.effective_speed; R.EXT[i] = r.release_extension === null ? NaN : r.release_extension;
    keep.sw[i] = r.swing === 1 ? 1 : 0; keep.wh[i] = r.whiff === 1 ? 1 : 0; keep.zone[i] = r.zone === null ? 0 : r.zone === 'heart' || r.zone === 'shadowIn' ? 1 : 2; // 2 = out of zone (P1: not heart or shadowIn)
    keep.pa[i] = r.events && !NOT_PA.test(r.events) ? 1 : 0; keep.k[i] = keep.pa[i] && /^strikeout/.test(r.events) ? 1 : 0; keep.bb[i] = keep.pa[i] && (r.events === 'walk' || r.events === 'intentional_walk') ? 1 : 0;
    if (r.inplay === 1 && fin(r.launch_speed)) keep.ev[i] = r.launch_speed;
    if (fin(r.delta_run_exp)) keep.rv[i] = -r.delta_run_exp;
  }, { years, cols: COLS });
  R.n = n; R.K = keep; R.P = P; say(`pass: ${n} pitches, ${P.length} pitcher-seasons`);
  return R;
}
// Season rows (250+ PA, 100+ pitches of the primary fastball: the more-thrown of FF and SI, else FC) and game rows (10+ pitches of it that day).
function aggregate(R) {
  const K = R.K, P = R.P, S_ = P.map(() => ({ a: acc(), t: [0, 1, 2, 3].map(() => ({ n: 0, spd: 0, eff: 0, ext: 0, ne: 0, sw: 0, wh: 0 })) }));
  for (let i = 0; i < R.n; i++) {
    const s = S_[R.PS[i]], a = s.a, t = s.t[R.T[i]];
    a.n++; if (K.rv[i] === K.rv[i]) { a.rvn++; a.rv += K.rv[i]; } if (K.sw[i]) { a.sw++; a.wh += K.wh[i]; }
    if (K.zone[i] === 2) { a.ooz++; a.oozsw += K.sw[i]; } if (K.pa[i]) { a.pa++; a.k += K.k[i]; a.bb += K.bb[i]; } if (K.ev[i] === K.ev[i]) { a.bip++; a.ev += K.ev[i]; }
    if (R.T[i] && R.SPD[i] === R.SPD[i]) { t.n++; t.spd += R.SPD[i]; t.sw += K.sw[i]; t.wh += K.wh[i]; if (R.EFF[i] === R.EFF[i] && R.EXT[i] === R.EXT[i]) { t.ne++; t.eff += R.EFF[i] - R.SPD[i]; t.ext += R.EXT[i]; } }
  }
  const season = S_.map((s, k) => {
    const c = s.t, ff = c[1].n + c[2].n > 0 ? (c[1].n >= c[2].n ? 1 : 2) : c[3].n > 0 ? 3 : 0, f = ff ? c[ff] : null;
    s.prim = ff; s.ok = !!f && f.n >= 100 && s.a.pa >= 250;
    s.vel = s.ok ? f.spd / f.n : NaN; s.sp = P[k].gs.size >= 0.5 * P[k].g.size; s.y = P[k].y; s.pid = P[k].pid; s.ng = P[k].g.size; s.fb = f;
    return s;
  });
  // game rows: per pitcher-season, per game, the pitch accumulator and the primary fastball's speed
  const G = new Map();
  for (let i = 0; i < R.n; i++) {
    const s = season[R.PS[i]]; if (!s.ok) continue;
    const gk = R.PS[i] + ':' + R.GK[i]; let g = G.get(gk); if (!g) { g = { ps: R.PS[i], a: acc(), fn: 0, fs: 0 }; G.set(gk, g); }
    const a = g.a; a.n++; if (K.rv[i] === K.rv[i]) { a.rvn++; a.rv += K.rv[i]; } if (K.sw[i]) { a.sw++; a.wh += K.wh[i]; }
    if (K.zone[i] === 2) { a.ooz++; a.oozsw += K.sw[i]; } if (K.pa[i]) { a.pa++; a.k += K.k[i]; a.bb += K.bb[i]; } if (K.ev[i] === K.ev[i]) { a.bip++; a.ev += K.ev[i]; }
    if (R.T[i] === s.prim && R.SPD[i] === R.SPD[i]) { g.fn++; g.fs += R.SPD[i]; }
  }
  const byPS = new Map();
  for (const g of G.values()) if (g.fn >= 10) { if (!byPS.has(g.ps)) byPS.set(g.ps, []); byPS.get(g.ps).push(g); }
  return { season, byPS };
}

// ---- slopes with cluster / pair bootstrap ----
const slope = (x, y) => { const mx = S.mean(x), my = S.mean(y); let sxy = 0, sxx = 0; for (let i = 0; i < x.length; i++) { sxy += (x[i] - mx) * (y[i] - my); sxx += (x[i] - mx) ** 2; } return sxy / sxx; };
function bootSlope(x, y, rng) {
  const bt = S.bootstrap(x.length, (ix) => slope(ix.map((i) => x[i]), ix.map((i) => y[i])), rng, { reps: REPS });
  return { b: r4(bt.est), n: x.length, ci: bt.ci.map(r4), r: r3(S.corr(x, y)) };
}
function views(A, years, rng, firstDiff) { // per metric: across-pitcher by year, season-to-season by pair, game-to-game by year
  const out = { across: {}, y2y: {}, game: {}, sd: {} };
  for (const y of years) {
    const rows = A.season.filter((s) => s.ok && s.y === y);
    out.sd[y] = { n: rows.length, sd: r3(S.sd(rows.map((s) => s.vel))), mean: r3(S.mean(rows.map((s) => s.vel))) };
    { const dv = []; for (const [k, gs] of A.byPS) { const s = A.season[k]; if (s.y === y) for (const g of gs) dv.push(g.fs / g.fn - s.vel); } out.sd[y].game_sd = r3(S.sd(dv)); out.sd[y].game_n = dv.length; }
    out.across[y] = {}; out.game[y] = {};
    for (const m of MET) {
      const ok = rows.filter((s) => val(m, s.a) !== null); if (ok.length < 20) continue;
      out.across[y][m[0]] = bootSlope(ok.map((s) => s.vel), ok.map((s) => val(m, s.a)), rng);
      if (ok.length >= 20 && m[0] === 'whiff') { // role split: starters and relievers on their own
        for (const [nm, f] of [['sp', (s) => s.sp], ['rp', (s) => !s.sp]]) { const z = ok.filter(f); if (z.length >= 30) out.across[y]['whiff_' + nm] = bootSlope(z.map((s) => s.vel), z.map((s) => val(m, s.a)), rng); }
      }
      // game to game: weighted within-pitcher-season slope of the game's value on the game's fastball speed deviation
      const cl = [];
      for (const [k, gs] of A.byPS) {
        const s = A.season[k]; if (s.y !== y) continue;
        let Sw = 0, Swx = 0, Swy = 0, Swxx = 0, Swxy = 0;
        for (const g of gs) { const w = m[3](g.a); if (!(w > 0)) continue; const x = g.fs / g.fn, v = m[2](g.a) / w; Sw += w; Swx += w * x; Swy += w * v; Swxx += w * x * x; Swxy += w * x * v; }
        if (Sw > 0) cl.push([Swxx - Swx * Swx / Sw, Swxy - Swx * Swy / Sw, gs.length]);
      }
      const sl = (ix) => { let a = 0, b = 0; for (const i of ix) { a += cl[i][0]; b += cl[i][1]; } return b / a; };
      const bt = S.bootstrap(cl.length, sl, rng, { reps: REPS }), ng = cl.reduce((t, c) => t + c[2], 0);
      out.game[y][m[0]] = { b: r4(m[4] * bt.est), n: cl.length, games: ng, ci: bt.ci.map((c) => r4(m[4] * c)) };
    }
  }
  if (firstDiff) for (const y of years.filter((q) => years.includes(q + 1))) {
    const nx = new Map(A.season.filter((s) => s.ok && s.y === y + 1).map((s) => [s.pid, s])), pr = A.season.filter((s) => s.ok && s.y === y && nx.has(s.pid)).map((s) => [s, nx.get(s.pid)]);
    out.y2y[y] = { n: pr.length, sd_dvel: r3(S.sd(pr.map(([a, b]) => b.vel - a.vel))) };
    for (const m of MET) {
      const ok = pr.filter(([a, b]) => val(m, a.a) !== null && val(m, b.a) !== null); if (ok.length < 20) continue;
      out.y2y[y][m[0]] = bootSlope(ok.map(([a, b]) => b.vel - a.vel), ok.map(([a, b]) => val(m, b.a) - val(m, a.a)), rng);
    }
  }
  return out;
}
// perceived speed: effective minus release speed against extension, per pitcher-season (primary fastball pitches)
function perceived(A, y, rng) {
  const rows = A.season.filter((s) => s.ok && s.y === y && s.fb.ne >= 100), x = rows.map((s) => s.fb.ext / s.fb.ne), z = rows.map((s) => s.fb.eff / s.fb.ne), v = rows.map((s) => s.vel);
  const o = bootSlope(x, z, rng), fit = S.ols(z, rows.map((s, i) => [x[i], v[i]]));
  return { per_ft: o, n: rows.length, mean_ext: r3(S.mean(x)), mean_gain: r3(S.mean(z)), controlling_speed: { b_ext: r4(fit[1]), b_speed: r4(fit[2]), n: rows.length }, theory: r3(S.mean(v) / (60.5 - S.mean(x))) };
}

// ---- G-SEP: secondary pitches on their own physics and the game's fastball speed (fixed effects, cluster bootstrap) ----
const NCOL = { fe: 11, cross: 14 }; // columns: speed, ivb, hb, spin, u, v, u2, v2, uv, platoon, [ext, rel_z, arm,] fastball speed (last)
function features(D, i, variant, x, sc) {
  const f = D.F, b = i * X.NB, u = Math.max(-2.5, Math.min(2.5, D.XR[i])), v = Math.max(-1.5, Math.min(1.5, D.ZN[i] - 0.5));
  const need = [f[b], f[b + 1], f[b + 2], f[b + 3], f[b + 4], f[b + 5], f[b + 6], f[b + 7]]; if (!need.every(fin)) return false;
  const base = [f[b], f[b + 1], f[b + 2], f[b + 6], u, v, u * u, v * v, u * v, D.G[i] & 1];
  if (variant === 'cross') base.push(f[b + 3], f[b + 4], f[b + 5]);
  base.push(f[b] - f[b + 7]);
  for (let j = 0; j < base.length; j++) x[j] = j === base.length - 1 ? base[j] : (base[j] - sc.m[j]) / sc.s[j];
  return true;
}
function solveNE(A, b, p) { // normal equations by Gauss-Jordan with a tiny ridge
  const M = Array.from({ length: p }, (_, i) => Array.from({ length: p }, (__, j) => A[i * p + j] + (i === j ? 1e-9 * (A[i * p + i] + 1) : 0)).concat([b[i]]));
  for (let c = 0; c < p; c++) {
    let m = c; for (let r = c + 1; r < p; r++) if (Math.abs(M[r][c]) > Math.abs(M[m][c])) m = r; [M[c], M[m]] = [M[m], M[c]];
    for (let r = 0; r < p; r++) { if (r === c) continue; const q = M[r][c] / M[c][c]; for (let k = c; k <= p; k++) M[r][k] -= q * M[c][k]; }
  }
  return M.map((r, i) => r[p] / r[i]);
}
function sepFit(D, Pq, years, rng, delta) {
  // scales per type, from every valid pitch of the qualifying pitcher-seasons (the speed term is left in mph)
  const sc = {}, x = new Float64Array(14), out = {};
  for (const variant of ['fe', 'cross']) {
    const p = NCOL[variant], mom = {};
    for (const t of SEC) { mom[t] = { n: 0, s: new Float64Array(p), q: new Float64Array(p) }; }
    for (let i = 0; i < D.n; i++) {
      const t = D.G[i] >> 1; if (t < 3 || !Pq.has(D.PS[i])) continue;
      const m0 = { m: new Array(p).fill(0), s: new Array(p).fill(1) }; if (!features(D, i, variant, x, m0)) continue;
      const M = mom[t]; M.n++; for (let j = 0; j < p; j++) { M.s[j] += x[j]; M.q[j] += x[j] * x[j]; }
    }
    for (const t of SEC) { const M = mom[t]; sc[t + variant] = { m: Array.from(M.s, (s, j) => (j === p - 1 ? 0 : s / M.n)), s: Array.from(M.q, (q, j) => (j === p - 1 ? 1 : Math.sqrt(q / M.n - (M.s[j] / M.n) ** 2) || 1)) }; }
  }
  for (const variant of ['fe', 'cross']) for (const outcome of ['whiff', 'rv']) for (const y of years) {
    const p = NCOL[variant], len = p * p + p + 1, key = variant + '.' + outcome + '.' + y, res = (out[key] = { types: {}, variant, outcome, y });
    const cells = new Map();
    for (let i = 0; i < D.n; i++) {
      const t = D.G[i] >> 1; if (t < 3 || YRS[D.YR[i]] !== y || !Pq.has(D.PS[i])) continue;
      const oc = D.OC[i]; if (outcome === 'whiff' && !(oc === 2 || oc === 3 || oc === 5)) continue;
      const ck = variant === 'fe' ? D.PS[i] * 8 + t : t; let c = cells.get(ck); if (!c) { c = []; cells.set(ck, c); } c.push(i);
    }
    const cl = new Map(), stats = {}; for (const t of SEC) stats[t] = new Map();
    const cn = {}, ybar = {}; for (const t of SEC) { cn[t] = 0; ybar[t] = 0; }
    for (const [ck, idx] of cells) {
      const t = D.G[idx[0]] >> 1; if (variant === 'fe' && idx.length < 30) continue;
      const rowsX = [], ys = [], pss = [];
      for (const i of idx) { const xx = new Float64Array(p); if (!features(D, i, variant, xx, sc[t + variant])) continue; rowsX.push(xx); ys.push(outcome === 'whiff' ? (D.OC[i] === 2 ? 1 : 0) : D.RV[i]); pss.push(D.PS[i]); }
      if (variant === 'fe' && rowsX.length < 30) continue;
      const mx = new Float64Array(p); let my = 0; for (let r = 0; r < rowsX.length; r++) { for (let j = 0; j < p; j++) mx[j] += rowsX[r][j]; my += ys[r]; }
      for (let j = 0; j < p; j++) mx[j] /= rowsX.length; my /= rowsX.length;
      for (let r = 0; r < rowsX.length; r++) {
        const k = pss[r]; let st = stats[t].get(k); if (!st) { st = new Float64Array(len); stats[t].set(k, st); }
        const d = new Float64Array(p); for (let j = 0; j < p; j++) d[j] = rowsX[r][j] - mx[j]; const dy = ys[r] - my;
        for (let a = 0; a < p; a++) { for (let b = a; b < p; b++) st[a * p + b] += d[a] * d[b]; st[p * p + a] += d[a] * dy; } st[p * p + p]++;
        cl.set(k, 1); cn[t]++; ybar[t] += ys[r];
      }
    }
    const cls = [...cl.keys()], ncl = cls.length;
    const sym = (st) => { for (let a = 0; a < p; a++) for (let b = 0; b < a; b++) st[a * p + b] = st[b * p + a]; return st; };
    const solve = (draw) => { // draw: array of cluster ids; returns per type beta on the fastball speed and the pooled lift
      const beta = {};
      for (const t of SEC) {
        const tot = new Float64Array(len); for (const k of draw) { const st = stats[t].get(k); if (st) for (let j = 0; j < len; j++) tot[j] += st[j]; }
        if (tot[p * p + p] < 100) { beta[t] = NaN; continue; }
        sym(tot); beta[t] = solveNE(tot.subarray(0, p * p), tot.subarray(p * p, p * p + p), p)[p - 1];
      }
      return beta;
    };
    const w = {}, tw = SEC.reduce((s, t) => s + cn[t], 0); for (const t of SEC) w[t] = cn[t] / tw;
    const pbar = {}; for (const t of SEC) pbar[t] = ybar[t] / Math.max(cn[t], 1);
    const pool = (beta) => { let l = 0, b = 0, ws = 0; for (const t of SEC) if (fin(beta[t])) { ws += w[t]; l += w[t] * (outcome === 'whiff' ? 1 + beta[t] * delta / pbar[t] : beta[t] * 100); b += w[t] * beta[t]; } return { lift: l / ws, b: b / ws }; };
    const est = solve(cls), pe = pool(est), reps = [], tr = {}; for (const t of SEC) tr[t] = [];
    for (let r = 0; r < REPS; r++) {
      const draw = Array.from({ length: ncl }, () => cls[rng.int(ncl)]), bt = solve(draw), pl = pool(bt);
      if (fin(pl.lift)) reps.push(pl); for (const t of SEC) if (fin(bt[t])) tr[t].push(bt[t]);
    }
    const q = (a, f) => { const z = a.map(f).sort((u, v) => u - v); return [z[Math.floor(0.025 * z.length)], z[Math.min(z.length - 1, Math.floor(0.975 * z.length))]]; };
    res.pooled = { lift: r4(pe.lift), ci: q(reps, (z) => z.lift).map(r4), b: r4(pe.b), b_ci: q(reps, (z) => z.b).map(r4), n: ncl, rows: tw };
    for (const t of SEC) if (fin(est[t])) { const z = tr[t].sort((u, v) => u - v); res.types[TYPES[t]] = { b: r4(est[t]), per: outcome === 'whiff' ? 'whiff per swing per mph' : 'runs per pitch per mph', ci: [z[Math.floor(0.025 * z.length)], z[Math.floor(0.975 * z.length)]].map(r4), n: stats[t].size, rows: cn[t], mean_y: r4(pbar[t]) }; }
  }
  return out;
}
const sepVerdict = (fe25, fe26, n25) => {
  const l = fe25.pooled, l2 = fe26 ? fe26.pooled : null, sign = (v) => Math.sign(v - 1);
  const excl = (l.ci[0] > 1 && l.ci[1] > 1) || (l.ci[0] < 1 && l.ci[1] < 1), big = Math.abs(l.lift - 1) >= 0.05, rep = !!l2 && sign(l2.lift) === sign(l.lift) && sign(l.lift) !== 0;
  const verdict = n25 < MIN_N ? 'inconclusive' : excl && big && rep ? 'pass' : 'fail';
  return { verdict, excl, big, rep };
};

module.exports = { GATES, MET, val, gather, aggregate, views, perceived, sepFit, sepVerdict, SEED, REPS, YRS, MIN_N, SEC, TYPES, r3, r4, run: (o) => require('./P6run').run(o) };
