// Packet X2, part 2 (called by X2.js run): every pitch scored with the saved model; the out-of-sample fit on even dates; per pitcher
// Stuff, Location and Pitching (runs per 100 pitches, the pitcher's view): ladders, split-half, year to year, their correlations,
// how well each predicts the other half's and next season's run value; per pitch type Stuff; Stuff's per-unit slopes; G-STUFF.
// The gate rules below were written before any per-pitcher number was computed (Claude's defaults; see the brief).
'use strict';
const S = require('../stats');
const report = require('./report');
const X = require('./X2');

const SEED = 20261212, REPS = 1000, YRS = [2024, 2025, 2026], MS = ['stuff', 'loc', 'pit', 'act'];
const LABEL = { stuff: 'Stuff', loc: 'Location', pit: 'Pitching', act: 'Actual run value' };
const STEP = [0.5, 0.5, 0.5, 0.1, 0.1, 1, 25, 0.5, 0.5, 0.5]; // finite-difference steps for Stuff's slopes, in BASE's units
const PER = [1, 1, 1, 1, 1, 10, 100, 1, 1, 1];                 // slopes reported per this many units
const GATES = {
  stuff: 'records MLB\'s r(Stuff, Location) and each one\'s split-half and year-to-year r as Phase 2 targets; pass = every one measured on n >= 150 pitcher-seasons (pairs for year to year) with its 95% interval; inconclusive if any n < 150',
  ortho: 'Part 3\'s "nearly orthogonal" (r about 0.12-0.14): pass if the 2025 95% interval of r(Stuff, Location) lies inside [-0.30, 0.30]; fail if it lies wholly outside; inconclusive otherwise; replicated = the same verdict in 2026',
  rep: 'Part 3\'s "Stuff repeats much more strongly than Location": y2y r(Stuff) - y2y r(Location) on the same pitchers, 2024 -> 2025, paired bootstrap: pass if the difference >= 0.10 and its interval\'s lower end > 0; fail if its upper end < 0.10; inconclusive otherwise; replicated = the same verdict for 2025 -> 2026',
  sane: 'stop rule: each model\'s out-of-sample R2 on 2025\'s even dates > 0 (its own target)'
};
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null), r4 = (x) => (Number.isFinite(x) ? Math.round(x * 1e4) / 1e4 : null);
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r3(v)]));

function analyse(o, D, M, Fm, man) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = (s) => console.log('  ' + s);
  // ---- score every pitch ----
  const fitS = {}, slope = {}, P = D.P.map(() => ({ all: {}, h: [{}, {}], t: {} })), f = new Float64Array(X.NB);
  const add = (a, k, v) => { a[k] = (a[k] || 0) + v; };
  const fs = (key, m, y, yhat) => { const a = (fitS[key] = fitS[key] || {}); const b = (a[m] = a[m] || { n: 0, s: 0, q: 0, e: 0 }); b.n++; b.s += y; b.q += y * y; b.e += (y - yhat) ** 2; };
  for (let i = 0; i < D.n; i++) {
    const g = D.G[i], t = X.TYPES[g >> 1]; for (let j = 0; j < X.NB; j++) f[j] = D.F[i * X.NB + j];
    const sc = X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]), yr = YRS[D.YR[i]], ys = D.YS[i] - M.stuff_target_mean;
    const keys = [D.OD[i] ? 'fit (odd dates, 2024-26)' : yr + ' even dates'].concat(!D.OD[i] && yr === 2025 ? ['2025 even ' + t] : []);
    for (const key of keys) {
      fs(key, 'stuff', ys, sc.stuff); fs(key, 'loc', D.Y[i], sc.location); fs(key, 'pit', D.Y[i], sc.pitching); fs(key, 'count', D.Y[i], M.count_mean[D.Q[i]]);
      fs(key, 'loc_raw', D.RV[i], sc.location); fs(key, 'pit_raw', D.RV[i], sc.pitching);
    }
    if (!D.OD[i] && yr === 2025 && i % 2 === 0) { // Stuff's slopes: central differences, every other even-date pitch of 2025
      const sl = (slope[t] = slope[t] || { n: 0, d: new Float64Array(X.NB) }); sl.n++;
      for (let j = 0; j < X.NB; j++) {
        if (!Number.isFinite(f[j])) continue; const v = f[j];
        f[j] = v + STEP[j]; const up = X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]).stuff; f[j] = v - STEP[j];
        sl.d[j] += (up - X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]).stuff) / (2 * STEP[j]); f[j] = v;
      }
    }
    const e = P[D.PS[i]], v = { n: 1, stuff: sc.stuff, loc: sc.location, pit: sc.pitching, act: D.RV[i] };
    for (const a of [e.all, e.h[D.H[i]]]) for (const k in v) add(a, k, v[k]);
    const q = (e.t[t] = e.t[t] || { n: 0, s: 0, h: [[0, 0], [0, 0]] }); q.n++; q.s += sc.stuff; q.h[D.H[i]][0]++; q.h[D.H[i]][1] += sc.stuff;
  }
  const r2 = (b) => r4(1 - b.e / (b.q - b.s * b.s / b.n));
  const fit = Object.fromEntries(Object.entries(fitS).map(([k, a]) => [k, Object.fromEntries(Object.entries(a).map(([m, b]) => [m, { r2: r2(b), n: b.n }]))]));
  say('scored ' + D.n + ' pitches; 2025 even dates R2: stuff ' + fit['2025 even dates'].stuff.r2 + ', location ' + fit['2025 even dates'].loc.r2 + ', pitching ' + fit['2025 even dates'].pit.r2);

  // ---- pitcher-seasons: 250+ batters faced; starters by P1's split ----
  const per = (a) => (a.n ? Object.fromEntries(MS.map((m) => [m, 100 * a[m] / a.n])) : null);
  const V = {}; YRS.forEach((y) => { V[y] = {}; });
  D.P.forEach((e, k) => { if (e.pa >= 250 && P[k].all.n) V[e.y][k] = { id: k, all: per(P[k].all), h: P[k].h.map(per), sp: e.gs >= 0.5 * e.g, t: P[k].t }; });
  const pid = new Map(); for (const [key, k] of D.psKeys) pid.set(k, +key.split(':')[1]);
  const list = (y, sel) => Object.values(V[y]).filter(sel || (() => true));
  const boot = (a, b, sb) => { const bt = S.bootstrap(a.length, (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; }, rng, { reps: REPS }); return { r: r3(bt.est), n: a.length, ci: bt.ci.map(r3) }; };
  const half = (y, m) => { const z = list(y, (e) => e.h[0] && e.h[1]); return boot(z.map((e) => e.h[0][m]), z.map((e) => e.h[1][m]), true); };
  const pairs = (y) => { const nx = new Map(list(y + 1).map((e) => [pid.get(e.id), e])); return list(y).filter((e) => nx.has(pid.get(e.id))).map((e) => [e, nx.get(pid.get(e.id))]); };
  const y2y = (y, ma, mb) => { const z = pairs(y); return boot(z.map(([a]) => a.all[ma]), z.map(([, b]) => b.all[mb || ma])); };
  const dist = (z, m) => { const a = z.map((e) => e.all[m]); return { n: a.length, mean: r3(S.mean(a)), sd: r3(S.sd(a)), p: mapP(S.quantiles(a, [5, 25, 50, 75, 95])) }; };
  const cor = (z, a, b) => boot(z.map((e) => e.all[a]), z.map((e) => e.all[b]));
  const metrics = {};
  for (const m of MS) {
    metrics[m] = { def: LABEL[m] + ' per 100 pitches, runs, pitcher\'s view' + (m === 'act' ? ' (-delta_run_exp, raw)' : ' (model, all scorable pitches)'), unit: 'runs / 100 pitches', pop: 'pit25',
      dist: dist(list(2025), m), sp: dist(list(2025, (e) => e.sp), m), rp: dist(list(2025, (e) => !e.sp), m),
      rel: { half: Object.fromEntries(YRS.map((y) => [y, half(y, m)])), y2y: [2024, 2025].map((y) => Object.assign({ from: y, to: y + 1 }, y2y(y, m))) },
      predicts: m === 'act' ? null : { half: halfPred(m), next: [2024, 2025].map((y) => Object.assign({ from: y, to: y + 1 }, y2y(y, m, 'act'))) }, engine: null };
  }
  function halfPred(m) { // the metric in one half of a pitcher's games against the actual run value in the other half, both ways (pooled pairs)
    const z = list(2025, (e) => e.h[0] && e.h[1]); return boot(z.map((e) => e.h[0][m]).concat(z.map((e) => e.h[1][m])), z.map((e) => e.h[1].act).concat(z.map((e) => e.h[0].act)));
  }
  const actHalf = (() => { const z = list(2025, (e) => e.h[0] && e.h[1]); return boot(z.map((e) => e.h[0].act).concat(z.map((e) => e.h[1].act)), z.map((e) => e.h[1].act).concat(z.map((e) => e.h[0].act))); })();
  const C = {};
  for (const y of YRS) C[y] = { stuff_loc: cor(list(y), 'stuff', 'loc'), stuff_pit: cor(list(y), 'stuff', 'pit'), loc_pit: cor(list(y), 'loc', 'pit'), stuff_act: cor(list(y), 'stuff', 'act'), loc_act: cor(list(y), 'loc', 'act'), pit_act: cor(list(y), 'pit', 'act') };
  const roleC = { sp: cor(list(2025, (e) => e.sp), 'stuff', 'loc'), rp: cor(list(2025, (e) => !e.sp), 'stuff', 'loc') };
  const dis = r3(C[2025].stuff_loc.r / Math.sqrt(metrics.stuff.rel.half[2025].r * metrics.loc.rel.half[2025].r));
  const diff = (y) => { const z = pairs(y), a = z.map(([p]) => p.all), b = z.map(([, q]) => q.all);
    const fn = (ix) => S.corr(ix.map((i) => a[i].stuff), ix.map((i) => b[i].stuff)) - S.corr(ix.map((i) => a[i].loc), ix.map((i) => b[i].loc));
    const bt = S.bootstrap(z.length, fn, rng, { reps: REPS }); return { value: r3(bt.est), ci: bt.ci.map(r3), n: z.length }; };
  const D1 = diff(2024), D2 = diff(2025);

  // ---- per pitch type: Stuff of that type (100+ pitches in the season; 30+ in each half for split-half) ----
  const types = {};
  for (const t of X.TYPES) {
    const of = (y) => list(y).filter((e) => e.t[t] && e.t[t].n >= 100), v = (e) => 100 * e.t[t].s / e.t[t].n;
    const z = of(2025), h = z.filter((e) => e.t[t].h.every((x) => x[0] >= 30));
    const pr = (y) => { const nx = new Map(of(y + 1).map((e) => [pid.get(e.id), e])); const w = of(y).filter((e) => nx.has(pid.get(e.id))); return boot(w.map(v), w.map((e) => v(nx.get(pid.get(e.id))))); };
    const sl = slope[t];
    types[t] = { n: z.length, mean: r3(S.mean(z.map(v))), sd: r3(S.sd(z.map(v))), p: mapP(S.quantiles(z.map(v), [5, 50, 95])),
      half: h.length >= 30 ? boot(h.map((e) => 100 * e.t[t].h[0][1] / e.t[t].h[0][0]), h.map((e) => 100 * e.t[t].h[1][1] / e.t[t].h[1][0]), true) : null,
      y2y: [2024, 2025].map((y) => Object.assign({ from: y, to: y + 1 }, pr(y))),
      slopes: Object.fromEntries(X.BASE.map((b, j) => [b, { per: PER[j] + ' ' + M.base_units[j], runs100: r4(100 * PER[j] * sl.d[j] / sl.n) }])), slope_pitches: sl.n };
  }
  return require('./X2brief').write({ o, M, Fm, man, fit, metrics, C, roleC, dis, D1, D2, actHalf, types, GATES, n: Object.fromEntries(YRS.map((y) => [y, list(y).length])), rows: D.rows, scorable: D.n, skip: D.skip });
}

module.exports = { analyse, GATES };
