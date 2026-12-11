// Packet H2: Condition and Form (docs/overhaul/phase1-packets.md; plan 4.1, 4.3, 4.4).
// node tools/audit.js run H2 --cache=CACHE --engine=ECACHE   writes tools/lib/audit/out/H2.json and docs/overhaul/briefs/H2.md (H2brief.js).
//  1 Game-level residuals. Pitchers' starts: primary-fastball speed, zone %, whiff per swing; hitters' games: bat speed, xwOBA, exit speed.
//    Each is taken against the player-season mean, rest days and (pitchers) the game's pitch count (pooled within-player OLS).
//  2 Autocorrelation of the residuals at lags 1-20 starts / 1-30 games, against a 200-shuffle null (games shuffled within the player-season);
//    the month's share of variance against the same null.
//  3 One exponential decay against two (chi-square on the excess ACF with bootstrap SEs, BIC); the AR(1)-plus-noise parameters.
//  4 The day's state predicts the day's results: the first 30 pitches' fastball-speed residual against the later pitches' results.
//  5 The adjacent-inning test: adjacent innings of one game against non-adjacent innings of the same game against different games.
// ---- PRE-REGISTRATION: the rules below were written and committed before any number of this packet was computed ----
'use strict';
const fs = require('fs');
const cache = require('./cache');
const report = require('./report');

const SEED = 20261215, SHUF = 200, BOOT = 400, YRS = [2025, 2026];
const PRE = {
  pit: { min_pitches: 45, min_starts: 15, min_fb: 15, min_swings: 10, lags: 20, min_early_fb: 10, early_pitches: 30, min_later_pitches: 20, min_later_swings: 8, rest_cap: 10 },
  hit: { min_games: 60, min_bat_swings: 5, min_pa: 3, min_bip: 3, lags: 30, rest_cap: 4 },
  inn: { min_games_per_inning: 3, min_pitches: 10, min_swings: 4, min_fb: 4, min_bip: 2, min_units: 100 },
  primary: { pit: 'fb_speed', hit: 'bat_speed', pit_set: ['fb_speed', 'zone', 'whiff'], hit_set: ['bat_speed', 'xwoba', 'ev'], inn_set: ['speed', 'zone', 'whiff', 'ev'] },
  cond: 'G-COND passes if (a) the lag-1 excess autocorrelation (observed minus the shuffle-null mean) of the starters\' primary-fastball speed residual is above 0 with a one-sided shuffle p < 0.01 (200 shuffles) in 2025 and in 2026, AND (b) the day\'s state predicts the day\'s results: the first-30-pitch fastball-speed residual (against the pitcher-season mean of the same window) has a positive slope on the later pitches\' run value (pitcher\'s view, weighted by later pitches) whose 95% cluster-bootstrap interval is above 0 in 2025 and the same sign in 2026; each season needs 150+ pitcher-seasons (else inconclusive). Hitters\' bat-speed lag 1 is reported beside, not gated.',
  form: 'G-FORM passes if, for one primary measure (starters\' fastball speed or hitters\' bat speed), in both 2025 and 2026 two exponentials beat one by BIC >= 10 (BIC = chi-square on the lag-1..L excess autocorrelation with bootstrap SEs + parameters x ln L) and the slow part\'s SD is at least 25% of the fast part\'s (sqrt(a_slow / a_fast) >= 0.25, slow = the larger decay factor, both amplitudes > 0); inconclusive if fewer than 150 units in a season.',
  hzn: 'G-HZN-adj (H2\'s piece of G-HZN) passes if, for one measure of the set (fastball speed, zone %, whiff per swing, exit speed), adjacent innings of a start correlate more than non-adjacent innings of the same start (rho_adj - rho_nonadj) with a one-sided inning-shuffle p < 0.01 in 2025 and in 2026, AND MLB\'s excess exceeds the engine\'s (mean of its two seasons) by >= 0.02 (absolute) in both MLB seasons; 100+ pitcher-seasons a season (else inconclusive).',
  notes: 'Residuals are against the player-season mean, so the shuffle null carries the demeaning bias; every excess is observed minus the null mean.',
};
const FBT = ['FF', 'SI', 'FC'];
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'inning', 'pc', 'pitcher', 'batter', 'pitch_type', 'release_speed', 'zone', 'swing', 'whiff', 'events', 'launch_speed', 'inplay', 'delta_run_exp',
  'bat_speed', 'estimated_woba_using_speedangle', 'woba_value', 'woba_denom', 'pitcher_days_since_prev_game', 'batter_days_since_prev_game'];
const fin = Number.isFinite;
const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
const quant = (a, q) => { const s = a.filter(fin).sort((x, y) => x - y); return s.length ? s[Math.min(s.length - 1, Math.max(0, Math.floor(q * s.length)))] : NaN; };
const ci95 = (a) => [quant(a, 0.025), quant(a, 0.975)];

// ---- one pass: pitcher-game and batter-game records ----
async function gather(dir, year) {
  const P = new Map(), Bt = new Map(); // P: game+pitcher -> record (starters only); Bt: game+batter -> record
  const newP = (r) => ({ pid: r.pitcher, date: r.game_date, gpk: r.game_pk, rest: r.pitcher_days_since_prev_game, pcmax: 0, ty: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], // per FF SI FC: n, speedSum, earlyN, earlySum
    n: 0, z: 0, sw: 0, wh: 0, L: { n: 0, rv: 0, rvn: 0, sw: 0, wh: 0, zn: 0, pa: 0, k: 0, bb: 0 }, inn: new Map() });
  await cache.each(dir, (r) => {
    const pk = r.game_pk * 1e7 + r.pitcher; let p = P.get(pk);
    if (p === undefined) { p = r.pc === 0 && r.inning === 1 ? newP(r) : null; P.set(pk, p); }
    if (p) {
      p.pcmax = r.pc + 1; p.n++; const zin = r.zone === 'heart' || r.zone === 'shadowIn' ? 1 : 0; p.z += zin;
      if (r.swing === 1) { p.sw++; if (r.whiff === 1) p.wh++; }
      const ti = FBT.indexOf(r.pitch_type), early = r.pc < PRE.pit.early_pitches;
      if (ti >= 0 && fin(r.release_speed)) { p.ty[ti * 4]++; p.ty[ti * 4 + 1] += r.release_speed; if (early) { p.ty[ti * 4 + 2]++; p.ty[ti * 4 + 3] += r.release_speed; } }
      if (!early) { const L = p.L; L.n++; L.zn += zin; if (fin(r.delta_run_exp)) { L.rvn++; L.rv -= r.delta_run_exp; } if (r.swing === 1) { L.sw++; if (r.whiff === 1) L.wh++; }
        if (r.events && !NOT_PA.test(r.events)) { L.pa++; if (/^strikeout/.test(r.events)) L.k++; else if (r.events === 'walk' || r.events === 'intentional_walk') L.bb++; } }
      if (r.inning <= 9) { let q = p.inn.get(r.inning); if (!q) { q = new Float64Array(14); p.inn.set(r.inning, q); }
        q[0]++; q[1] += zin; if (r.swing === 1) { q[2]++; if (r.whiff === 1) q[3]++; } if (r.inplay === 1 && fin(r.launch_speed)) { q[4]++; q[5] += r.launch_speed; }
        if (fin(r.delta_run_exp)) { q[6]++; q[7] -= r.delta_run_exp; } if (ti >= 0 && fin(r.release_speed)) { q[8 + ti * 2]++; q[9 + ti * 2] += r.release_speed; } }
    }
    const bk = r.game_pk * 1e7 + r.batter; let b = Bt.get(bk);
    if (b === undefined) { b = { bid: r.batter, date: r.game_date, gpk: r.game_pk, rest: r.batter_days_since_prev_game, bsn: 0, bss: 0, pa: 0, xw: 0, evn: 0, evs: 0 }; Bt.set(bk, b); }
    if (fin(r.bat_speed)) { b.bsn++; b.bss += r.bat_speed; }
    if (r.inplay === 1 && fin(r.launch_speed)) { b.evn++; b.evs += r.launch_speed; }
    if (r.events && !NOT_PA.test(r.events) && r.woba_denom === 1) { const v = r.inplay === 1 && fin(r.estimated_woba_using_speedangle) ? r.estimated_woba_using_speedangle : fin(r.woba_value) ? r.woba_value : null; if (v !== null) { b.pa++; b.xw += v; } }
  }, { years: [year], cols: COLS });
  const pit = new Map(), bat = new Map();
  for (const p of P.values()) if (p && p.pcmax >= PRE.pit.min_pitches) { const k = p.pid; let u = pit.get(k); if (!u) { u = []; pit.set(k, u); } u.push(p); }
  for (const b of Bt.values()) { let u = bat.get(b.bid); if (!u) { u = []; bat.set(b.bid, u); } u.push(b); }
  const ord = (a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : a.gpk - b.gpk);
  for (const u of pit.values()) u.sort(ord); for (const u of bat.values()) u.sort(ord);
  return { pit: [...pit.values()].filter((u) => u.length >= PRE.pit.min_starts), bat: [...bat.values()] };
}

// ---- series: each unit = { y, cov: [arrays], mon, e } ----
const primaryType = (u) => { let c = [0, 0, 0]; for (const g of u) for (let t = 0; t < 3; t++) c[t] += g.ty[t * 4]; const t = c[0] >= c[1] ? 0 : 1; return c[t] >= 50 || c[2] <= c[t] ? t : 2; };
const monOf = (d) => Number(d.slice(5, 7));
function seriesPit(pit, id) {
  const out = [];
  for (const u of pit) {
    const t = primaryType(u), Y = [], R = [], C = [], M = [];
    for (const g of u) {
      let v = null;
      if (id === 'fb_speed') v = g.ty[t * 4] >= PRE.pit.min_fb ? g.ty[t * 4 + 1] / g.ty[t * 4] : null;
      else if (id === 'zone') v = 100 * g.z / g.n; else if (id === 'whiff') v = g.sw >= PRE.pit.min_swings ? 100 * g.wh / g.sw : null;
      if (v === null || !fin(g.rest)) continue; Y.push(v); R.push(Math.min(g.rest, PRE.pit.rest_cap)); C.push(g.pcmax / 10); M.push(monOf(g.date));
    }
    if (Y.length >= PRE.pit.min_starts) out.push({ y: Float64Array.from(Y), cov: [Float64Array.from(R), Float64Array.from(C)], mon: M });
  }
  return out;
}
function seriesHit(bat, id) {
  const out = [];
  for (const u of bat) {
    const Y = [], R = [], M = [];
    for (const g of u) {
      let v = null;
      if (id === 'bat_speed') v = g.bsn >= PRE.hit.min_bat_swings ? g.bss / g.bsn : null;
      else if (id === 'xwoba') v = g.pa >= PRE.hit.min_pa ? g.xw / g.pa : null;
      else v = g.evn >= PRE.hit.min_bip ? g.evs / g.evn : null;
      if (v === null || !fin(g.rest)) continue; Y.push(v); R.push(Math.min(g.rest, PRE.hit.rest_cap)); M.push(monOf(g.date));
    }
    if (Y.length >= PRE.hit.min_games) out.push({ y: Float64Array.from(Y), cov: [Float64Array.from(R)], mon: M });
  }
  return out;
}

// pooled within-unit OLS of y on the covariates (centred within unit); sets u.e, the residual; returns coefficients with cluster-bootstrap intervals
function adjust(units, rng) {
  const K = units[0].cov.length, S = units.map((u) => {
    const n = u.y.length, my = mean(u.y), mc = u.cov.map(mean), A = new Float64Array(K * K + K + 1);
    for (let t = 0; t < n; t++) { const x = u.cov.map((c, j) => c[t] - mc[j]), y = u.y[t] - my; for (let i = 0; i < K; i++) { for (let j = 0; j < K; j++) A[i * K + j] += x[i] * x[j]; A[K * K + i] += x[i] * y; } A[K * K + K] += y * y; }
    return A;
  });
  const solve = (T) => { // K x K normal equations (K <= 2)
    if (K === 1) return [T[1] / T[0]];
    const det = T[0] * T[3] - T[1] * T[2]; return [(T[3] * T[4] - T[1] * T[5]) / det, (T[0] * T[5] - T[2] * T[4]) / det];
  };
  const sum = (idx) => { const T = new Float64Array(K * K + K + 1); for (const i of idx) for (let f = 0; f < T.length; f++) T[f] += S[i][f]; return T; };
  const all = units.map((_, i) => i), b = solve(sum(all)), draws = b.map(() => []);
  for (let r = 0; r < BOOT; r++) { const idx = []; for (let i = 0; i < units.length; i++) idx.push(rng.int(units.length)); const bb = solve(sum(idx)); bb.forEach((x, j) => draws[j].push(x)); }
  for (const u of units) { const n = u.y.length, my = mean(u.y), mc = u.cov.map(mean); u.e = new Float64Array(n); for (let t = 0; t < n; t++) { let e = u.y[t] - my; for (let j = 0; j < K; j++) e -= b[j] * (u.cov[j][t] - mc[j]); u.e[t] = e; } }
  return b.map((x, j) => ({ b: x, ci: ci95(draws[j]) }));
}

// ---- autocorrelation, shuffle null, month, decay fit ----
function lagSums(e, L, num) { const n = e.length; for (let k = 1; k <= L; k++) { let s = 0; for (let t = 0; t + k < n; t++) s += e[t] * e[t + k]; num[k] = s; } }
function monthStat(e, mon) { const s = new Float64Array(12), c = new Int16Array(12); for (let t = 0; t < e.length; t++) { s[mon[t]] += e[t]; c[mon[t]]++; } let q = 0; for (let m = 0; m < 12; m++) if (c[m] >= 5) q += s[m] * s[m] / c[m]; return q; }
function fitDecay(rho, se) { // rho[k-1], k = 1..L; returns one- and two-exponential weighted fits
  const L = rho.length, grid = []; for (let f = 0; f <= 0.98; f += 0.02) grid.push(f); grid.push(0.99, 0.995);
  const chi = (a, f) => { let c = 0; for (let k = 1; k <= L; k++) { let m = 0; for (let j = 0; j < a.length; j++) m += a[j] * Math.pow(f[j], k); c += ((rho[k - 1] - m) / se[k - 1]) ** 2; } return c; };
  let m1 = { chi2: Infinity };
  for (const f of grid) { let num = 0, den = 0; for (let k = 1; k <= L; k++) { const x = Math.pow(f, k) / se[k - 1] ** 2; num += x * rho[k - 1]; den += x * Math.pow(f, k); } const a = Math.max(0, num / den), c = chi([a], [f]); if (c < m1.chi2) m1 = { a, phi: f, chi2: c }; }
  let m2 = { chi2: Infinity };
  for (let i = 0; i < grid.length; i++) for (let j = i + 1; j < grid.length; j++) {
    const f1 = grid[i], f2 = grid[j]; let s11 = 0, s12 = 0, s22 = 0, t1 = 0, t2 = 0;
    for (let k = 1; k <= L; k++) { const w = 1 / se[k - 1] ** 2, x1 = Math.pow(f1, k), x2 = Math.pow(f2, k); s11 += w * x1 * x1; s12 += w * x1 * x2; s22 += w * x2 * x2; t1 += w * x1 * rho[k - 1]; t2 += w * x2 * rho[k - 1]; }
    const det = s11 * s22 - s12 * s12; if (Math.abs(det) < 1e-12) continue; const a1 = (t1 * s22 - t2 * s12) / det, a2 = (s11 * t2 - s12 * t1) / det;
    if (a1 <= 0 || a2 <= 0) continue; const c = chi([a1, a2], [f1, f2]); if (c < m2.chi2) m2 = { a_fast: a1, phi_fast: f1, a_slow: a2, phi_slow: f2, chi2: c };
  }
  const bic1 = m1.chi2 + 2 * Math.log(L), bic2 = m2.chi2 + 4 * Math.log(L);
  return { m1, m2, bic1, bic2, dbic: bic1 - bic2, sd_ratio: m2.a_slow !== undefined ? Math.sqrt(m2.a_slow / m2.a_fast) : 0 };
}
function acfAnalysis(units, L, rng) {
  const U = units.length, tot = { n: 0, ss: 0 }, num = new Float64Array(U * (L + 1)), cnt = new Float64Array(L + 1), ssU = new Float64Array(U), nU = new Float64Array(U);
  units.forEach((u, i) => { lagSums(u.e, L, num.subarray(i * (L + 1))); let s = 0; for (const x of u.e) s += x * x; ssU[i] = s; nU[i] = u.e.length; tot.n += u.e.length; tot.ss += s; for (let k = 1; k <= L; k++) cnt[k] += Math.max(0, u.e.length - k); });
  const rho = (idx) => { const r = new Float64Array(L + 1); let ss = 0, n = 0, c = new Float64Array(L + 1); for (const i of idx) { ss += ssU[i]; n += nU[i]; for (let k = 1; k <= L; k++) { r[k] += num[i * (L + 1) + k]; c[k] += Math.max(0, nU[i] - k); } } for (let k = 1; k <= L; k++) r[k] = (r[k] / c[k]) / (ss / n); return r; };
  const obs = rho(units.map((_, i) => i)), varTot = tot.ss / tot.n;
  // shuffle null: games shuffled within the player-season (the month statistic uses the same shuffles)
  const nullRho = [], nullNum = Array.from({ length: SHUF }, () => new Float64Array(L + 1)), nullMon = new Float64Array(SHUF), tmp = new Float64Array(L + 1);
  let obsMon = 0; for (const u of units) obsMon += monthStat(u.e, u.mon);
  for (const u of units) { const e = Float64Array.from(u.e); for (let r = 0; r < SHUF; r++) { for (let i = e.length - 1; i > 0; i--) { const j = rng.int(i + 1), t = e[i]; e[i] = e[j]; e[j] = t; } lagSums(e, L, tmp); for (let k = 1; k <= L; k++) nullNum[r][k] += tmp[k]; nullMon[r] += monthStat(e, u.mon); } }
  for (let r = 0; r < SHUF; r++) { const a = new Float64Array(L + 1); for (let k = 1; k <= L; k++) a[k] = (nullNum[r][k] / cnt[k]) / varTot; nullRho.push(a); }
  const nm = new Float64Array(L + 1), nsd = new Float64Array(L + 1), p = new Float64Array(L + 1);
  for (let k = 1; k <= L; k++) { const v = nullRho.map((a) => a[k]); nm[k] = mean(v); nsd[k] = Math.sqrt(mean(v.map((x) => (x - nm[k]) ** 2))); p[k] = (1 + v.filter((x) => x >= obs[k]).length) / (1 + SHUF); }
  // cluster bootstrap of the excess ACF
  const draws = []; for (let r = 0; r < BOOT; r++) { const idx = []; for (let i = 0; i < U; i++) idx.push(rng.int(U)); const q = rho(idx); draws.push(Array.from(q.subarray(1)).map((x, k) => x - nm[k + 1])); }
  const excess = Array.from(obs.subarray(1)).map((x, k) => x - nm[k + 1]), se = excess.map((_, k) => Math.max(1e-5, Math.sqrt(mean(draws.map((d) => (d[k] - mean(draws.map((e) => e[k]))) ** 2)))));
  const fit = fitDecay(excess, se), boot1 = draws.map((d) => fitDecay(d, se).m1);
  const mp = (1 + Array.from(nullMon).filter((x) => x >= obsMon).length) / (1 + SHUF), monExcess = (obsMon - mean(Array.from(nullMon))) / tot.ss;
  const sdTot = Math.sqrt(varTot), sdState = (m) => sdTot * Math.sqrt(m.a), inn = (m) => sdState(m) * Math.sqrt(1 - m.phi * m.phi);
  return { n_units: U, n_games: tot.n, sd_total: sdTot, lags: Array.from({ length: L }, (_, k) => ({ lag: k + 1, rho: obs[k + 1], null_mean: nm[k + 1], null_sd: nsd[k + 1], excess: excess[k], se: se[k], ci: ci95(draws.map((d) => d[k])), p: p[k + 1], pairs: cnt[k + 1] })),
    month: { excess_share: monExcess, p: mp }, fit,
    ar: { phi: fit.m1.phi, phi_ci: ci95(boot1.map((m) => m.phi)), state_share: fit.m1.a, state_share_ci: ci95(boot1.map((m) => m.a)), state_sd: sdState(fit.m1), state_sd_ci: ci95(boot1.map(sdState)), innovation_sd: inn(fit.m1), noise_sd: sdTot * Math.sqrt(Math.max(0, 1 - fit.m1.a)), half_life_games: fit.m1.phi > 0 && fit.m1.phi < 1 ? Math.log(0.5) / Math.log(fit.m1.phi) : 0 } };
}

// ---- the day's state predicts the day's results (pitchers) ----
function predictive(pit, rng) {
  const OUT = { rv: (g) => (g.L.rvn >= PRE.pit.min_later_pitches ? [100 * g.L.rv / g.L.rvn, g.L.rvn] : null), whiff: (g) => (g.L.sw >= PRE.pit.min_later_swings ? [100 * g.L.wh / g.L.sw, g.L.sw] : null),
    zone: (g) => (g.L.n >= PRE.pit.min_later_pitches ? [100 * g.L.zn / g.L.n, g.L.n] : null), k_minus_bb: (g) => (g.L.pa >= 8 ? [100 * (g.L.k - g.L.bb) / g.L.pa, g.L.pa] : null) };
  const res = {};
  for (const id of Object.keys(OUT)) {
    const S = []; // per unit: Sxy, Sxx, n games
    for (const u of pit) {
      const t = primaryType(u), G = []; for (const g of u) { const o = OUT[id](g); if (o && g.ty[t * 4 + 2] >= PRE.pit.min_early_fb) G.push({ x: g.ty[t * 4 + 3] / g.ty[t * 4 + 2], y: o[0], w: o[1] }); }
      if (G.length < PRE.pit.min_starts) continue; const sw = G.reduce((s, g) => s + g.w, 0), mx = G.reduce((s, g) => s + g.w * g.x, 0) / sw, my = G.reduce((s, g) => s + g.w * g.y, 0) / sw; let sxy = 0, sxx = 0;
      for (const g of G) { sxy += g.w * (g.x - mx) * (g.y - my); sxx += g.w * (g.x - mx) ** 2; } S.push([sxy, sxx, G.length]);
    }
    const slope = (idx) => { let a = 0, b = 0; for (const i of idx) { a += S[i][0]; b += S[i][1]; } return a / b; }, all = S.map((_, i) => i), d = [];
    for (let r = 0; r < BOOT; r++) { const idx = []; for (let i = 0; i < S.length; i++) idx.push(rng.int(S.length)); d.push(slope(idx)); }
    res[id] = { b: slope(all), ci: ci95(d), n: S.length, n_games: S.reduce((s, x) => s + x[2], 0) };
  }
  return res;
}

// ---- the adjacent-inning test (pitchers' starts) ----
function innVal(id, q, t) {
  if (id === 'speed') return q[8 + t * 2] >= PRE.inn.min_fb ? q[9 + t * 2] / q[8 + t * 2] : null; if (id === 'zone') return q[0] >= PRE.inn.min_pitches ? 100 * q[1] / q[0] : null;
  if (id === 'whiff') return q[2] >= PRE.inn.min_swings ? 100 * q[3] / q[2] : null; if (id === 'ev') return q[4] >= PRE.inn.min_bip ? q[5] / q[4] : null; return q[6] >= PRE.inn.min_pitches ? 100 * q[7] / q[6] : null; // rv
}
function adjacency(pit, id, rng) {
  const U = [];
  for (const u of pit) {
    const t = primaryType(u), tab = new Map(); // inning -> [sum, n]
    const G = u.map((g) => { const a = []; for (const [i, q] of g.inn) { const v = innVal(id, q, t); if (v !== null) { a.push([i, v]); const e = tab.get(i) || [0, 0]; e[0] += v; e[1]++; tab.set(i, e); } } return a; });
    const games = []; for (const a of G) { const ii = [], ee = []; for (const [i, v] of a) { const e = tab.get(i); if (e[1] >= PRE.inn.min_games_per_inning) { ii.push(i); ee.push(v - e[0] / e[1]); } } if (ii.length >= 1) games.push({ ii, ee }); }
    if (games.filter((g) => g.ii.length >= 2).length < PRE.pit.min_starts) continue;
    let ss = 0, n = 0, aN = 0, aC = 0, allN = 0, allC = 0, S1 = 0, S2 = 0, N1 = 0, N2 = 0;
    for (const g of games) { const m = g.ii.length; let s = 0, s2 = 0; for (let j = 0; j < m; j++) { s += g.ee[j]; s2 += g.ee[j] ** 2; for (let k = j + 1; k < m; k++) if (g.ii[k] - g.ii[j] === 1) { aN += g.ee[j] * g.ee[k]; aC++; } }
      ss += s2; n += m; allN += (s * s - s2) / 2; allC += m * (m - 1) / 2; S1 += s; S2 += s * s; N1 += m; N2 += m * m; }
    if (!allC) continue; U.push({ games, ss, n, aN, aC, allN, allC, cross: S1 * S1 - S2, crossC: N1 * N1 - N2 });
  }
  const pool = (idx, f) => { let ss = 0, n = 0, aN = 0, aC = 0, aL = 0, aLC = 0, cN = 0, cC = 0; for (const i of idx) { const u = U[i]; ss += u.ss; n += u.n; aN += f ? f[i] : u.aN; aC += u.aC; aL += u.allN; aLC += u.allC; cN += u.cross; cC += u.crossC; }
    const v = ss / n, adj = aN / aC / v, non = (aL - aN) / (aLC - aC) / v, cross = cN / cC / v; return { adj, non, cross, diff: adj - non, state: non - cross }; };
  const all = U.map((_, i) => i), obs = pool(all), d = { diff: [], state: [], adj: [] };
  for (let r = 0; r < BOOT; r++) { const idx = []; for (let i = 0; i < U.length; i++) idx.push(rng.int(U.length)); const q = pool(idx); d.diff.push(q.diff); d.state.push(q.state); d.adj.push(q.adj); }
  const nullD = []; // shuffle innings within each game
  for (let r = 0; r < SHUF; r++) { const f = U.map((u) => { let a = 0; for (const g of u.games) { const e = Float64Array.from(g.ee), m = e.length; for (let i = m - 1; i > 0; i--) { const j = rng.int(i + 1), t = e[i]; e[i] = e[j]; e[j] = t; } for (let j = 0; j < m; j++) for (let k = j + 1; k < m; k++) if (g.ii[k] - g.ii[j] === 1) a += e[j] * e[k]; } return a; }); nullD.push(pool(all, f).diff); }
  return { n_units: U.length, n_inn_games: U.reduce((s, u) => s + u.games.length, 0), n_pairs_adj: U.reduce((s, u) => s + u.aC, 0), rho_adj: obs.adj, rho_nonadj: obs.non, rho_cross: obs.cross, diff: obs.diff, diff_ci: ci95(d.diff), state: obs.state, state_ci: ci95(d.state),
    null_mean: mean(nullD), p: (1 + nullD.filter((x) => x >= obs.diff).length) / (1 + SHUF) };
}

async function season(dir, year, rng, say) {
  const D = await gather(dir, year), R = { pit_units: D.pit.length, pit_starts: D.pit.reduce((s, u) => s + u.length, 0), bat_units: D.bat.length, cov: {}, acf: {}, pred: null, adj: {} };
  for (const id of PRE.primary.pit_set) { const U = seriesPit(D.pit, id); if (U.length < 10) continue; const c = adjust(U, rng); R.cov['pit_' + id] = { rest_per_day: c[0], pc_per_10: c[1], n_units: U.length }; R.acf['pit_' + id] = acfAnalysis(U, PRE.pit.lags, rng); }
  const hasX = D.bat.some((u) => u.some((g) => g.pa > 0 && g.xw > 0));
  for (const id of PRE.primary.hit_set) { if (id === 'xwoba' && !hasX) continue; const U = seriesHit(D.bat, id); if (U.length < 10) continue; const c = adjust(U, rng); R.cov['hit_' + id] = { rest_per_day: c[0], n_units: U.length }; R.acf['hit_' + id] = acfAnalysis(U, PRE.hit.lags, rng); }
  R.pred = predictive(D.pit, rng);
  for (const id of PRE.primary.inn_set.concat(['rv'])) { const a = adjacency(D.pit, id, rng); if (a.n_units >= 10) R.adj[id] = a; }
  say(year + ': ' + R.pit_units + ' starter-seasons, ' + R.pit_starts + ' starts, ' + R.bat_units + ' batter-seasons');
  return R;
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), t0 = Date.now(), say = console.log, data = { PRE, mlb: {}, eng: {}, seed: SEED, shuf: SHUF, boot: BOOT };
  for (const y of YRS) data.mlb[y] = await season(o.cache, y, rng, say);
  if (o.engine) { const em = cache.manifest(o.engine), ys = [...new Set(Object.keys(em.months).map((m) => Number(m.slice(0, 4))))].sort(); data.engYears = ys; for (const y of ys) data.eng[y] = await season(o.engine, y, rng, say); }
  data.runtime = Math.round((Date.now() - t0) / 1000);
  if (o.cache) fs.writeFileSync(require('path').join(o.cache, 'H2-raw.json'), JSON.stringify(data));
  return require('./H2brief').build(o, data, report);
}
module.exports = { run, PRE, SEED, SHUF, BOOT, YRS, acfAnalysis, fitDecay };
