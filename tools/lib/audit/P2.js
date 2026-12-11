// Packet P2: movement structure, Ride / Break / Gyro (docs/overhaul/phase1-packets.md; plan sections 2 item 3, 4.3, 4.4).
// node tools/audit.js run P2 --cache=CACHE   (CACHE also holds the lb files activespin_YYYY.csv)
// Per pitch type and season: a league model of induced vertical break, arm-side break and spin from the type's velocity,
// arm angle (and its square) and extension; each pitcher's residual per type (100+ pitches of the type); the cross-type
// correlation matrices of residuals and of spin, with eigenvalues; G-MOV (structure A or B); each residual's reliability
// (Mastery's); active spin by type. Writes tools/lib/audit/out/P2.json and docs/overhaul/briefs/P2.md. Nameless: only
// distributions, correlations, coefficients and counts. Claude's defaults are listed in the brief.
'use strict';
const path = require('path');
const fs = require('fs');
const S = require('../stats');
const csv = require('../csv');
const cache = require('./cache');

const SEED = 20261212, REPS = 1000, MIN = 100, nan = NaN, YS = ['2024', '2025', '2026'];
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], ALIAS = { KC: 'CU' }; // knuckle curves count as curves
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'pitcher', 'pitch_type', 'events', 'release_speed', 'release_extension', 'arm_angle', 'release_spin_rate', 'ivb', 'hb'];
const FLD = ['spd', 'ext', 'arm', 'spin', 'ivb', 'hb'], COMP = { v: 'ivb', h: 'hb', s: 'spin' };

// ---- G-MOV, fixed before any number below was computed (Claude's defaults where the packet leaves room) ----
// Variables: [type, component, sign]; v = induced vertical break residual (+ = more rise), h = arm-side break residual
// (+ = more arm-side run); the sign orients each so + = more of the group's movement (|r| does not depend on it).
const GROUPS = {
  Ride: [['FF', 'v', 1]],
  Break: [['SL', 'h', -1], ['CU', 'h', -1], ['FC', 'h', -1], ['CU', 'v', -1]],
  Gyro: [['SI', 'v', -1], ['SI', 'h', 1], ['CH', 'v', -1], ['CH', 'h', 1], ['FS', 'v', -1], ['FS', 'h', 1]],
};
const GATE = {
  rule: 'structure A if, in 2025 (pitcher-seasons with 100+ pitches of each type), BOTH (1) the median |r| over every cross-type pair of variables inside a group ' +
    '(Break: SL, CU, FC glove-side and CU drop; Gyro: SI, CH, FS drop and run; Ride, FF only, has no cross-type pair), pooled over the groups, pairs with n >= 30, is >= 0.30, ' +
    'and (2) a one-factor model per group, fitted to the group\'s cross-type correlations only, explains >= 30 % of the variance of the group\'s per-pitch residuals ' +
    '(mean squared loading over the Break and Gyro variables pooled); otherwise structure B',
  min_pair_n: 30, med: 0.30, share: 0.30,
};
// Sensitivity variants, also fixed in advance: the verdict is called robust if every variant gives the same structure.
const VARIANTS = [
  ['same_component', 'only same-kind pairs (glove-side with glove-side; drop with drop; run with run)'],
  ['with_ST', 'sweepers (ST) added to Break as a fifth glove-side variable'],
  ['p1_pop', 'P1\'s population: pitchers with 250+ batters faced'],
  ['y2024', 'the 2024 season'], ['y2026', 'the 2026 season'],
  ['raw', 'raw type means instead of residuals (no league model: what the model removes)'],
];

// ---- data ----
async function gather(dir) {
  const P = {};
  const n = await cache.each(dir, (r) => {
    const k = r.game_date.slice(0, 4) + ':' + r.pitcher, p = (P[k] = P[k] || { pa: 0, g: {} });
    if (r.events && !NOT_PA.test(r.events)) p.pa++;
    const t = ALIAS[r.pitch_type] || r.pitch_type; if (!TYPES.includes(t)) return;
    const g = (p.g[r.game_pk] = p.g[r.game_pk] || { d: r.game_date, t: {} }), s = (g.t[t] = g.t[t] || new Float64Array(13));
    s[0]++; const v = [r.release_speed, r.release_extension, r.arm_angle, r.release_spin_rate, r.ivb, r.hb];
    for (let i = 0; i < 6; i++) if (Number.isFinite(v[i])) { s[1 + 2 * i] += v[i]; s[2 + 2 * i]++; }
  }, { cols: COLS });
  const U = {}; // season -> pitcher key -> { pa, all: {type: means}, h: [{...}, {...}] }
  for (const k in P) {
    const [y] = k.split(':'), p = P[k], gs = Object.keys(p.g).sort((a, b) => (p.g[a].d < p.g[b].d ? -1 : p.g[a].d > p.g[b].d ? 1 : a - b));
    const acc = [{}, {}, {}];
    gs.forEach((pk, i) => { for (const t in p.g[pk].t) for (const a of [acc[0], acc[1 + (i % 2)]]) { const s = (a[t] = a[t] || new Float64Array(13)); p.g[pk].t[t].forEach((x, j) => { s[j] += x; }); } });
    const means = (a, min) => { const o = {}; for (const t in a) { const s = a[t]; if (s[0] < min) continue; o[t] = { n: s[0] }; FLD.forEach((f, i) => { o[t][f] = s[2 + 2 * i] >= min / 2 ? s[1 + 2 * i] / s[2 + 2 * i] : nan; }); } return o; };
    (U[y] = U[y] || {})[k.split(':')[1]] = { pa: p.pa, all: means(acc[0], MIN), h: [means(acc[1], MIN / 2), means(acc[2], MIN / 2)] }; // in memory only
  }
  return { U, n };
}

// ---- the league model: per type and season, y ~ 1 + speed + arm + (arm - 35)^2 + extension, over pitcher-seasons ----
const xOf = (q) => [q.spd, q.arm, (q.arm - 35) ** 2, q.ext];
const okX = (q) => q && xOf(q).every(Number.isFinite);
function models(U) {
  const out = {};
  for (const y in U) {
    out[y] = {};
    for (const t of TYPES) {
      out[y][t] = {};
      for (const c in COMP) {
        const f = COMP[c], rows = Object.values(U[y]).map((e) => e.all[t]).filter((q) => okX(q) && Number.isFinite(q[f]));
        if (rows.length < 30) { out[y][t][c] = null; continue; }
        const fit = S.olsFit(rows.map((q) => q[f]), rows.map(xOf));
        out[y][t][c] = { b: fit.b, se: fit.se, r2: fit.r2, n: fit.n, sd_y: S.sd(rows.map((q) => q[f])), sd_res: S.sd(fit.resid) };
      }
    }
  }
  return out;
}
const dot = (b, x) => x.reduce((s, v, i) => s + b[i + 1] * v, b[0]);
// Residuals: R[y][id] = { all: {type: {v, h, s}}, h: [..], raw: {type: {v, h, s}}, pa }.
function residuals(U, Mo) {
  const R = {};
  for (const y in U) {
    R[y] = {};
    for (const id in U[y]) {
      const e = U[y][id], res = (q, t) => { if (!okX(q)) return null; const o = {}; for (const c in COMP) { const m = Mo[y][t][c]; o[c] = m && Number.isFinite(q[COMP[c]]) ? q[COMP[c]] - dot(m.b, xOf(q)) : nan; } return o; };
      const one = (a) => Object.fromEntries(TYPES.filter((t) => a[t]).map((t) => [t, res(a[t], t)]).filter((x) => x[1]));
      R[y][id] = { pa: e.pa, all: one(e.all), h: e.h.map(one), raw: Object.fromEntries(TYPES.filter((t) => e.all[t]).map((t) => [t, { v: e.all[t].ivb, h: e.all[t].hb, s: e.all[t].spin }])) };
    }
  }
  return R;
}

// ---- correlations on columns (NaN = missing) ----
function corrIx(a, b, ix) {
  let n = 0, sa = 0, sb = 0, saa = 0, sbb = 0, sab = 0;
  for (const i of ix) { const x = a[i], y = b[i]; if (x !== x || y !== y) continue; n++; sa += x; sb += y; saa += x * x; sbb += y * y; sab += x * y; }
  if (n < 3) return { r: nan, n };
  const cv = sab - sa * sb / n, va = saa - sa * sa / n, vb = sbb - sb * sb / n;
  return { r: cv / Math.sqrt(va * vb), n };
}
const median = (a) => { const s = a.slice().sort((x, y) => x - y), m = s.length >> 1; return s.length ? (s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2) : nan; };
// One factor fitted to the off-diagonal cells in R that are not null (least squares, Gauss-Seidel); loadings, clamped to [-1, 1].
function oneFactor(R) {
  const p = R.length, L = new Array(p).fill(0.5);
  for (let it = 0; it < 300; it++) for (let i = 0; i < p; i++) { let a = 0, b = 0; for (let j = 0; j < p; j++) if (j !== i && R[i][j] !== null) { a += R[i][j] * L[j]; b += L[j] * L[j]; } L[i] = b > 0 ? Math.max(-1, Math.min(1, a / b)) : 0; }
  return L;
}
// The gate's statistic on one set of rows (columns per variable over the same pitchers) and index set.
function gmov(cols, groups, ix, sameOnly) {
  const pairs = [], gs = {};
  let share = [];
  for (const g of ['Break', 'Gyro']) {
    const V = groups[g], R = V.map(() => V.map(() => null)), mine = [];
    for (let i = 0; i < V.length; i++) for (let j = i + 1; j < V.length; j++) {
      if (V[i][0] === V[j][0] || (sameOnly && V[i][1] !== V[j][1])) continue;
      const c = corrIx(cols[V[i][0] + '.' + V[i][1]], cols[V[j][0] + '.' + V[j][1]], ix); if (c.n < GATE.min_pair_n) continue;
      const r = c.r * V[i][2] * V[j][2]; R[i][j] = R[j][i] = r; mine.push({ a: V[i][0] + '.' + V[i][1], b: V[j][0] + '.' + V[j][1], r, n: c.n });
    }
    const L = oneFactor(R), used = L.map((x, i) => R[i].some((v) => v !== null)), l2 = L.filter((x, i) => used[i]).map((x) => x * x);
    gs[g] = { pairs: mine, med: median(mine.map((p) => Math.abs(p.r))), share: S.mean(l2), loadings: V.map((v, i) => ({ v: v[0] + '.' + v[1], l: used[i] ? L[i] : null })) };
    pairs.push(...mine); share = share.concat(l2);
  }
  return { med: median(pairs.map((p) => Math.abs(p.r))), share: S.mean(share), npairs: pairs.length, groups: gs };
}
function columns(rows, src, vars) { return Object.fromEntries(vars.map((k) => { const [t, c, sg] = k.split('.'); return [k, rows.map((e) => { const q = e[src][t]; return q && Number.isFinite(q[c]) ? q[c] : nan; })]; })); }
const varsOf = (groups) => Object.values(groups).flat().map((v) => v[0] + '.' + v[1]);
function gateRun(rows, src, groups, sameOnly, rng) {
  const cols = columns(rows, src, varsOf(groups)), all = rows.map((x, i) => i), est = gmov(cols, groups, all, sameOnly);
  const bm = [], bs = [];
  for (let k = 0; k < REPS; k++) { const ix = all.map(() => rng.int(all.length)); const g = gmov(cols, groups, ix, sameOnly); bm.push(g.med); bs.push(g.share); }
  const ci = (a) => [S.quantile(a.filter(Number.isFinite), 0.025), S.quantile(a.filter(Number.isFinite), 0.975)];
  return Object.assign(est, { n: rows.length, med_ci: ci(bm), share_ci: ci(bs), structure: est.med >= GATE.med && est.share >= GATE.share ? 'A' : 'B' });
}

// ---- full matrices and eigenvalues (Jacobi) ----
function eig(A) {
  const n = A.length, a = A.map((r) => r.slice());
  for (let sweep = 0; sweep < 100; sweep++) {
    let off = 0; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) off += a[i][j] * a[i][j];
    if (off < 1e-14) break;
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) {
      if (Math.abs(a[p][q]) < 1e-15) continue;
      const th = (a[q][q] - a[p][p]) / (2 * a[p][q]), t = Math.sign(th || 1) / (Math.abs(th) + Math.sqrt(th * th + 1)), c = 1 / Math.sqrt(t * t + 1), s = t * c;
      for (let k = 0; k < n; k++) { const kp = a[k][p], kq = a[k][q]; a[k][p] = c * kp - s * kq; a[k][q] = s * kp + c * kq; }
      for (let k = 0; k < n; k++) { const pk = a[p][k], qk = a[q][k]; a[p][k] = c * pk - s * qk; a[q][k] = s * pk + c * qk; }
    }
  }
  return a.map((r, i) => r[i]).sort((x, y) => y - x);
}
function matrix(rows, src, vars) {
  const cols = columns(rows, src, vars), ix = rows.map((x, i) => i), r = [], n = [];
  for (const a of vars) { const rr = [], nn = []; for (const b of vars) { const c = a === b ? { r: 1, n: cols[a].filter((x) => x === x).length } : corrIx(cols[a], cols[b], ix); rr.push(c.n >= GATE.min_pair_n ? c.r : null); nn.push(c.n); } r.push(rr); n.push(nn); }
  const ok = vars.map((v, i) => r[i].every((x) => x !== null)), keep = vars.filter((v, i) => ok[i]);
  const sub = r.filter((x, i) => ok[i]).map((row) => row.filter((x, j) => ok[j]));
  const cross = []; vars.forEach((a, i) => vars.forEach((b, j) => { if (j > i && a.split('.')[0] !== b.split('.')[0] && r[i][j] !== null) cross.push(Math.abs(r[i][j])); }));
  return { vars, r, n, eig_vars: keep, eigen: eig(sub), cross_med_abs: median(cross), cross_pairs: cross.length };
}

// ---- reliability of each residual (Mastery's): split-half 2025 and year to year, P1's three-state skill rule ----
function boot(a, b, rng, sb) {
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: bt.est, n: a.length, ci: bt.ci };
}
function skill(hf, y2) {
  const ok = hf && y2.length === 2 && hf.r >= 0.4 && hf.ci[0] > 0.15 && y2.every((x) => x.r >= 0.3 && x.ci[0] > 0.15);
  const big = hf && hf.n >= 150 && y2.length === 2 && y2.every((x) => x.n >= 150);
  return ok ? (big ? 'pass' : 'inconclusive') : 'fail';
}
function reliability(R, rng, keep) {
  const out = {};
  for (const t of TYPES) for (const c of ['v', 'h', 's']) {
    const k = t + '.' + c, ids25 = Object.keys(R['2025']).filter((id) => keep(R['2025'][id]));
    const h = ids25.map((id) => R['2025'][id].h).filter((h) => h[0][t] && h[1][t] && Number.isFinite(h[0][t][c]) && Number.isFinite(h[1][t][c]));
    const half = h.length >= 30 ? boot(h.map((x) => x[0][t][c]), h.map((x) => x[1][t][c]), rng, true) : null, y2y = [];
    for (let i = 0; i + 1 < YS.length; i++) {
      const A = R[YS[i]], B = R[YS[i + 1]], ids = Object.keys(A).filter((id) => B[id] && keep(A[id]) && keep(B[id]) && A[id].all[t] && B[id].all[t] && Number.isFinite(A[id].all[t][c]) && Number.isFinite(B[id].all[t][c]));
      if (ids.length >= 30) y2y.push(Object.assign({ from: +YS[i], to: +YS[i + 1] }, boot(ids.map((id) => A[id].all[t][c]), ids.map((id) => B[id].all[t][c]), rng)));
    }
    out[k] = { half, y2y, verdict: skill(half, y2y) };
  }
  return out;
}

// ---- the owner's question: does one pitch's residual load on more than one factor? ----
// For each type's v and h residual (2025): r with the pitcher's Ride (FF ride residual), Break and Gyro scores (the mean of the
// group's z-scored, oriented variables on OTHER types; sweepers added to Break here) and spin capacity (the mean z-scored spin
// residual of the pitcher's other types).
function loadings(rows) {
  const G = { Ride: GROUPS.Ride, Break: GROUPS.Break.concat([['ST', 'h', -1]]), Gyro: GROUPS.Gyro };
  const vars = TYPES.flatMap((t) => ['v', 'h', 's'].map((c) => t + '.' + c)), cols = columns(rows, 'all', vars), z = {};
  for (const k of vars) { const ok = cols[k].filter((x) => x === x), m = S.mean(ok), s = S.sd(ok); z[k] = cols[k].map((x) => (x - m) / s); }
  const score = (spec, t, i) => { const v = spec.filter((s) => s[0] !== t).map((s) => z[s[0] + '.' + s[1]][i] * s[2]).filter((x) => x === x); return v.length ? S.mean(v) : nan; };
  const spinS = (t, i) => { const v = TYPES.filter((u) => u !== t).map((u) => z[u + '.s'][i]).filter((x) => x === x); return v.length ? S.mean(v) : nan; };
  const out = [], ix = rows.map((x, i) => i);
  for (const t of TYPES) for (const c of ['v', 'h']) {
    const y = cols[t + '.' + c], row = { v: t + '.' + c };
    for (const g of ['Ride', 'Break', 'Gyro']) { const c2 = corrIx(y, ix.map((i) => score(G[g], t, i)), ix); row[g] = c2.n >= GATE.min_pair_n ? { r: c2.r, n: c2.n } : null; }
    const cs = corrIx(y, ix.map((i) => spinS(t, i)), ix); row.Spin = cs.n >= GATE.min_pair_n ? { r: cs.r, n: cs.n } : null;
    out.push(row);
  }
  return out;
}

// ---- active spin by type (Savant's leaderboard) ----
const AS = { fourseam: 'FF', sinker: 'SI', cutter: 'FC', changeup: 'CH', splitter: 'FS', curve: 'CU', slider: 'SL', sweeper: 'ST' };
function activeSpin(dir, rng) {
  const L = {};
  for (const y of YS) { const f = path.join(dir, 'activespin_' + y + '.csv'); if (fs.existsSync(f)) L[y] = Object.fromEntries(csv.rows(f).map((r) => [r.entity_id, r])); }
  const out = {};
  for (const col in AS) {
    const t = AS[col], k = 'active_spin_' + col, o = (out[t] = { dist: {}, y2y: [] });
    for (const y in L) { const v = Object.values(L[y]).map((r) => r[k]).filter((x) => x !== '' && x !== undefined).map(Number).filter(Number.isFinite); if (v.length >= 30) o.dist[y] = { n: v.length, mean: S.mean(v), sd: S.sd(v), p: S.quantiles(v, [5, 25, 50, 75, 95]) }; }
    for (let i = 0; i + 1 < YS.length; i++) {
      const A = L[YS[i]], B = L[YS[i + 1]]; if (!A || !B) continue;
      const ids = Object.keys(A).filter((id) => B[id] && A[id][k] !== '' && B[id][k] !== '' && A[id][k] !== undefined && B[id][k] !== undefined);
      if (ids.length >= 30) o.y2y.push(Object.assign({ from: +YS[i], to: +YS[i + 1] }, boot(ids.map((id) => +A[id][k]), ids.map((id) => +B[id][k]), rng)));
    }
  }
  return out;
}

// ---- run ----
async function run(o) {
  const t0 = Date.now(), B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = console.log;
  const { U, n } = await gather(o.cache); say('read ' + n + ' pitches');
  const Mo = models(U), R = residuals(U, Mo), p1 = (e) => e.pa >= 250, any = () => true;
  const rowsOf = (y, keep) => Object.values(R[y]).filter(keep || any);
  const gate = { primary: gateRun(rowsOf('2025'), 'all', GROUPS, false, rng), variants: {} };
  const Gst = Object.assign({}, GROUPS, { Break: GROUPS.Break.concat([['ST', 'h', -1]]) });
  gate.variants.same_component = gateRun(rowsOf('2025'), 'all', GROUPS, true, rng);
  gate.variants.with_ST = gateRun(rowsOf('2025'), 'all', Gst, false, rng);
  gate.variants.p1_pop = gateRun(rowsOf('2025', p1), 'all', GROUPS, false, rng);
  gate.variants.y2024 = gateRun(rowsOf('2024'), 'all', GROUPS, false, rng);
  gate.variants.y2026 = gateRun(rowsOf('2026'), 'all', GROUPS, false, rng);
  gate.variants.raw = gateRun(rowsOf('2025'), 'raw', GROUPS, false, rng);
  say('gate: med ' + gate.primary.med.toFixed(3) + ' share ' + gate.primary.share.toFixed(3) + ' -> ' + gate.primary.structure);
  const mv = TYPES.flatMap((t) => [t + '.v', t + '.h']), sv = TYPES.map((t) => t + '.s');
  const mats = { resid_move: matrix(rowsOf('2025'), 'all', mv), resid_spin: matrix(rowsOf('2025'), 'all', sv), raw_spin: matrix(rowsOf('2025'), 'raw', sv), raw_move: matrix(rowsOf('2025'), 'raw', mv) };
  const sf = {}; for (const k of ['resid_spin', 'raw_spin']) { const vs = mats[k].vars, rr = mats[k].r.map((row) => row.map((x, j) => x)); const L = oneFactor(rr.map((row, i) => row.map((x, j) => (i === j ? null : x)))); sf[k] = { share: S.mean(L.map((x) => x * x)), loadings: vs.map((v, i) => ({ v, l: L[i] })) }; }
  const rel = { all: reliability(R, rng, any), p1: reliability(R, rng, p1) };
  const LD = loadings(rowsOf('2025')), ASP = activeSpin(o.cache, rng);
  const counts = Object.fromEntries(YS.map((y) => [y, Object.fromEntries(TYPES.map((t) => [t, { all: rowsOf(y).filter((e) => e.all[t]).length, p1: rowsOf(y, p1).filter((e) => e.all[t]).length }]))]));
  const res = { U, Mo, R, gate, mats, sf, rel, LD, ASP, counts, ms: Date.now() - t0, n };
  return require('./P2brief').write(o, res);
}

module.exports = { run, GROUPS, GATE, VARIANTS, TYPES };
