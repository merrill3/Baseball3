// Packet B2: the squared-up decomposition, LOUD FLAG #1 (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4).
// node tools/audit.js run B2 --cache=CACHE [--engine=ECACHE]   (run tables first, on both caches)
// Reads CACHE/tables/players.json.gz (tables.js) for the block measures and streams the cache once a season for squared-up
// as Savant counts it and for the swing-level grid. Writes tools/lib/audit/out/B2.json and docs/overhaul/briefs/B2.md.
// Nameless: distributions, coefficients, correlations and binned tables only.
'use strict';
const path = require('path');
const fs = require('fs');
const S = require('../stats');
const csv = require('../csv');
const T = require('./tables');
const cache = require('./cache');
const B1 = require('./B1');

const SEED = 20261212, REPS = 1000, MIN = 30, PLATE_MLB = 0.915; // MLB's mean plate/release speed ratio (2025), for rows without a trajectory
const BLOCKS = [['bat speed', ['bat_speed']], ['spatial', ['zone_contact', 'miss_dist', 'vwe_sd']], ['temporal', ['timing_sd', 'depth_mean']], ['plane', ['aa_sd', 'ideal_aa']]];
const XS = BLOCKS.flatMap((b) => b[1]);
const D_EDGES = [0, 2, 4, 6, 9, 13, 99], A_EDGES = [0, 5, 10, 15, 25, 40, 180]; // |depth residual| in, |LA - AA| deg
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const z = (a) => { const m = S.mean(a), s = S.sd(a); return a.map((x) => (x - m) / s); };

// Pitch speed at the front of the plate (y = 17/12 ft) from Statcast's 9-parameter trajectory, mph.
function plateSpeed(r, share) {
  const { vx0, vy0, vz0, ax, ay, az } = r;
  if (![vx0, vy0, vz0, ax, ay, az].every(Number.isFinite)) return r.release_speed * share;
  const t = (-vy0 - Math.sqrt(vy0 * vy0 - 2 * ay * (50 - 17 / 12))) / ay;
  return Math.hypot(vx0 + ax * t, vy0 + ay * t, vz0 + az * t) * 0.681818;
}
// The league timing model per season (B1's: contact depth on side, height, speed, breaking, other off-speed).
function timingModel(side) {
  const K = T.K, A = Array.from({ length: K }, () => new Array(K).fill(0)), v = new Array(K).fill(0);
  for (const id in side) { const a = side[id].all; if (!a.xtx) continue; for (let i = 0; i < K; i++) { v[i] += a.xty[i]; for (let j = 0; j < K; j++) A[i][j] += a.xtx[i * K + j]; } }
  return A[0][0] ? S.inverse(A).map((r) => r.reduce((t, x, j) => t + x * v[j], 0)) : null;
}
const depthX = (r) => [1, r.stand === 'L' ? r.plate_x : -r.plate_x, r.plate_z - (r.sz_top + r.sz_bot) / 2, r.release_speed, T.BRK.has(r.pitch_type) ? 1 : 0, T.OFF.has(r.pitch_type) && !T.BRK.has(r.pitch_type) ? 1 : 0];

// One season's stream: per batter (season and halves as tables.js alternates games) the counts of competitive swings, contacts
// and squared-up under four definitions; for MLB, each competitive ball in play's two errors for the grid.
async function season(dir, y, b, share) {
  const games = {}, sw = [], bsH = {};
  await cache.each(dir, (r) => {
    (games[r.batter] = games[r.batter] || {})[r.game_pk] = r.game_date;
    if (r.swing === 1 && !r.bunt && Number.isFinite(r.bat_speed)) { sw.push(r); const h = (bsH[r.batter] = bsH[r.batter] || {}), k = Math.round(r.bat_speed / 0.5); h[k] = (h[k] || 0) + 1; }
  }, { years: [y], cols: ['game_pk', 'game_date', 'batter', 'stand', 'pitch_type', 'release_speed', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az',
    'launch_speed', 'launch_angle', 'bat_speed', 'attack_angle', 'swing', 'whiff', 'inplay', 'bunt', 'intercept_ball_minus_batter_pos_y_inches'] });
  const half = {}, p10 = {};
  for (const id in games) { const g = games[id]; Object.keys(g).sort((p, q) => (g[p] < g[q] ? -1 : g[p] > g[q] ? 1 : p - q)).forEach((pk, i) => { (half[id] = half[id] || {})[pk] = i % 2; }); }
  for (const id in bsH) p10[id] = T.quantHist(bsH[id], 0.5, 0.10);
  const acc = {}, bip = [], mres = {};
  const add = (id, h, k) => { const e = (acc[id] = acc[id] || { all: {}, h: [{}, {}] }); for (const a of [e.all, e.h[h]]) a[k] = (a[k] || 0) + 1; };
  for (const r of sw) {
    const bs = r.bat_speed, ev = r.launch_speed, h = half[r.batter][r.game_pk], iy = r.intercept_ball_minus_batter_pos_y_inches;
    let e = NaN;
    if (b && !r.whiff && Number.isFinite(iy) && [r.plate_x, r.plate_z, r.release_speed, r.sz_top].every(Number.isFinite)) {
      e = iy - depthX(r).reduce((t, x, i) => t + x * b[i], 0); const m = (mres[r.batter] = mres[r.batter] || [0, 0]); m[0] += e; m[1]++;
    }
    if (!(bs >= p10[r.batter] || (ev >= 90 && bs >= 60))) continue; // Savant's competitive swings (B1's rule)
    add(r.batter, h, 'cSw'); if (r.whiff) continue;
    add(r.batter, h, 'con'); if (!Number.isFinite(ev) || !Number.isFinite(r.release_speed)) continue;
    add(r.batter, h, 'conEv'); const ps = plateSpeed(r, share);
    const rel = ev >= 0.8 * (1.23 * bs + 0.23 * r.release_speed), pl = ev >= 0.8 * (1.23 * bs + 0.23 * ps);
    if (rel) add(r.batter, h, 'sqRelAll'); if (pl) add(r.batter, h, 'sqPlAll');
    if (!r.inplay) continue;
    if (rel) add(r.batter, h, 'sqRelIp'); if (pl) add(r.batter, h, 'sq');
    if (Number.isFinite(e) && Number.isFinite(r.launch_angle) && Number.isFinite(r.attack_angle)) bip.push([r.batter, e, Math.abs(r.launch_angle - r.attack_angle), pl ? 1 : 0]);
  }
  for (const x of bip) { const m = mres[x[0]]; x[1] = Math.abs(x[1] - m[0] / m[1]); } // the error around the batter's own mean depth
  return { acc, bip };
}
// Squared-up per contact as Savant counts it: squared-up balls in play / every competitive contact (fouls in the denominator).
const SQ = (a) => ((a.con || 0) >= MIN ? 100 * (a.sq || 0) / a.con : NaN);
const DEFS = { savant: ['plate speed, balls in play / all contacts', (a) => a.sq / a.con], b1: ['release speed, tracked contacts / tracked contacts (B1)', (a) => a.sqRelAll / a.conEv],
  rel_ip: ['release speed, balls in play / all contacts', (a) => a.sqRelIp / a.con], plate_all: ['plate speed, tracked contacts / all contacts', (a) => a.sqPlAll / a.con] };

// Batter-season rows: the block measures from the tables (B1's definitions), squared-up from the stream, run value per PA.
function rows(tab, seasons) {
  const out = {}, Mf = Object.fromEntries(B1.M.map((m) => [m[0], m[4]]));
  for (const y in seasons) {
    const side = tab.seasons[y].batter, b = timingModel(side), o = (out[y] = {});
    for (const id in side) {
      const e = side[id], s = seasons[y].acc[id]; if (!s || !((e.all.pa || 0) >= 250 || (e.all.cSw || 0) >= 300)) continue;
      const f = (a, q, half) => Object.assign(Object.fromEntries(XS.map((k) => [k, Mf[k](a, { b, half })])), { sq: SQ(q) });
      o[id] = { all: Object.assign(f(e.all, s.all, false), { rv: e.all.pa >= 200 ? e.all.rvS / e.all.pa : NaN, pa: e.all.pa }), h: [f(e.h[0], s.h[0], true), f(e.h[1], s.h[1], true)] };
    }
  }
  return out;
}
const fin = (o, ks) => ks.every((k) => Number.isFinite(o[k]));
const boot = (n, fn, rng) => { const bt = S.bootstrap(n, fn, rng, { reps: REPS }); return { est: r3(bt.est), ci: bt.ci.map(r3), n }; };
const r2of = (y, X) => (X[0].length ? S.olsFit(y, X).r2 : 0);

// The nested models on one season: R² per step, each block's increment and unique partial R² (in the full model), intervals.
function nested(R, rng) {
  const ids = Object.keys(R).filter((id) => fin(R[id].all, ['sq', ...XS])), y = ids.map((id) => R[id].all.sq), n = ids.length;
  const col = (k) => z(ids.map((id) => R[id].all[k])), C = Object.fromEntries(XS.map((k) => [k, col(k)]));
  const X = (ks, ix) => ix.map((i) => ks.map((k) => C[k][i])), all = ids.map((_, i) => i);
  const steps = BLOCKS.map((_, j) => BLOCKS.slice(0, j + 1).flatMap((b) => b[1]));
  const without = (bk) => XS.filter((k) => !bk[1].includes(k));
  const uniq = (bk, ix) => { const yy = ix.map((i) => y[i]), full = r2of(yy, X(XS, ix)), red = r2of(yy, X(without(bk), ix)); return (full - red) / (1 - red); };
  const fit = S.olsFit(z(y), X(XS, all));
  return {
    n, steps: steps.map((ks, j) => ({ add: BLOCKS[j][0], x: ks, r2: r3(r2of(y, X(ks, all))), inc: r3(r2of(y, X(ks, all)) - (j ? r2of(y, X(steps[j - 1], all)) : 0)) })),
    full: boot(n, (ix) => r2of(ix.map((i) => y[i]), X(XS, ix)), rng),
    partial_r2: BLOCKS.map((bk) => Object.assign({ block: bk[0] }, boot(n, (ix) => uniq(bk, ix), rng))),
    coef: XS.map((k, j) => ({ x: k, b: r3(fit.b[j + 1]), se: r3(fit.se[j + 1]), partial_r: r3(S.partial(y, C[k], all.map((i) => XS.filter((q) => q !== k).map((q) => C[q][i])))) })),
    simple: simple(R),
  };
}
// Residuals of sq on the listed predictors over the rows with every value finite: Map id -> residual.
function resid(rows, xs) {
  const ids = Object.keys(rows).filter((id) => fin(rows[id], ['sq', ...xs]));
  if (ids.length < 30) return new Map();
  const res = S.olsFit(ids.map((id) => rows[id].sq), ids.map((id) => xs.map((k) => rows[id][k]))).resid; return new Map(ids.map((id, i) => [id, res[i]]));
}
function pairR(A, B, rng, sb) {
  const ids = [...A.keys()].filter((id) => B.has(id)), a = ids.map((id) => A.get(id)), b = ids.map((id) => B.get(id));
  if (ids.length < 30) return null;
  const bt = boot(ids.length, (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; }, rng);
  return { r: bt.est, ci: bt.ci, n: bt.n };
}
const sel = (R, f) => Object.fromEntries(Object.entries(R).map(([id, e]) => [id, f(e)]));
// Reliability of sq and of its residuals (after bat speed; after every block): split-half per season and year to year.
function reliability(V, xs, rng) {
  const ys = Object.keys(V).sort(), out = { x: xs, half: [], y2y: [] };
  for (const y of ys) { const h = pairR(resid(sel(V[y], (e) => e.h[0]), xs), resid(sel(V[y], (e) => e.h[1]), xs), rng, true); if (h) out.half.push(Object.assign({ season: +y }, h)); }
  for (let i = 0; i + 1 < ys.length; i++) { const r = pairR(resid(sel(V[ys[i]], (e) => e.all), xs), resid(sel(V[ys[i + 1]], (e) => e.all), xs), rng); if (r) out.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, r)); }
  return out;
}
// Worth: next season's run value per PA on this season's standardized blocks and the standardized full residual. Runs per
// 600 PA per 1 SD of the residual (the plan's value rule), and the same season's for context.
function worth(V, t, u, rng) {
  const res = resid(sel(V[t], (e) => e.all), XS), ids = [...res.keys()].filter((id) => V[u] && V[u][id] && Number.isFinite((V[u][id].all || {}).rv));
  if (ids.length < 30) return null;
  const rz = z(ids.map((id) => res.get(id))), C = XS.map((k) => z(ids.map((id) => V[t][id].all[k]))), rv = ids.map((id) => V[u][id].all.rv);
  const f = (ix) => S.olsFit(ix.map((i) => rv[i]), ix.map((i) => [...C.map((c) => c[i]), rz[i]])).b[XS.length + 1] * 600;
  return Object.assign({ from: +t, to: +u, unit: 'runs per 600 PA per 1 SD of the residual' }, boot(ids.length, f, rng));
}
// The swing-level grid and the two-error logistic (balls in play, competitive swings).
function grid(bip) {
  const bin = (v, E) => { for (let i = 0; i + 1 < E.length; i++) if (v < E[i + 1]) return i; return E.length - 2; };
  const nr = D_EDGES.length - 1, nc = A_EDGES.length - 1, k = Array.from({ length: nr }, () => new Array(nc).fill(0)), n = k.map((r) => r.slice());
  for (const [, d, a, s] of bip) { const i = bin(d, D_EDGES), j = bin(a, A_EDGES); n[i][j]++; k[i][j] += s; }
  const marg = (ax) => (ax ? A_EDGES : D_EDGES).slice(0, -1).map((_, i) => { let s = 0, m = 0; for (const x of bip) if (bin(ax ? x[2] : x[1], ax ? A_EDGES : D_EDGES) === i) { m++; s += x[3]; } return { p: r3(m ? s / m : NaN), n: m }; });
  const sd = [S.sd(bip.map((x) => x[1])), S.sd(bip.map((x) => x[2]))], X = bip.map(([, d, a]) => { const u = d / sd[0], v = a / sd[1]; return [u, u * u, v, v * v, u * v]; });
  const lg = S.logistic(bip.map((x) => x[3]), X, 1e-6);
  return { values: k.map((r, i) => r.map((c, j) => r3(n[i][j] >= 30 ? c / n[i][j] : NaN))), n, d: marg(false), a: marg(true), base: r3(S.mean(bip.map((x) => x[3]))),
    logit: { terms: ['d', 'd^2', 'a', 'a^2', 'd*a'], scale: sd.map(r3), b: lg.b.map(r3), se: lg.se.map(r3), n: bip.length, converged: lg.converged } };
}
// Squared-up against Savant's bat-tracking leaderboard, per definition and season: r with n.
function validate(dir, St) {
  const out = [];
  for (const y in St) {
    const f = path.join(dir, `battrack_${y}.csv`); if (!fs.existsSync(f)) continue;
    const lb = csv.rows(f), acc = St[y].acc, row = { season: +y, defs: {} };
    for (const k in DEFS) { const a = [], b = [];
      for (const o of lb) { const e = acc[o.id]; if (!e || (e.all.con || 0) < MIN || o.squared_up_per_bat_contact === '') continue; const v = DEFS[k][1](e.all); if (Number.isFinite(v)) { a.push(v); b.push(+o.squared_up_per_bat_contact); } }
      row.defs[k] = { r: r3(S.corr(a, b)), n: a.length, mean_diff: r3(100 * S.mean(a.map((x, i) => x - b[i]))) }; }
    const c = [], d = []; for (const o of lb) { const e = acc[o.id]; if (e) { c.push(e.all.con || 0); d.push(+o.contact); } }
    row.contacts = { r: r3(S.corr(c, d)), n: c.length, mean_diff: r3(S.mean(c.map((x, i) => x - d[i]))) };
    out.push(row);
  }
  return out;
}
// Squared-up on bat speed and zone contact only (the engine has no bat tracking 2.0): R², unit slopes, r with each.
function simple(R) {
  const ids = Object.keys(R).filter((id) => fin(R[id].all, ['sq', 'bat_speed', 'zone_contact'])), y = ids.map((id) => R[id].all.sq), c = (k) => ids.map((id) => R[id].all[k]);
  const f = S.olsFit(y, ids.map((id) => [R[id].all.bat_speed, R[id].all.zone_contact]));
  return { n: ids.length, r2: r3(f.r2), per_mph: r3(f.b[1]), per_zc: r3(f.b[2]), se: [r3(f.se[1]), r3(f.se[2])], r_bs: r3(S.corr(y, c('bat_speed'))), r_zc: r3(S.corr(y, c('zone_contact'))) };
}
const distOf = (a) => ({ n: a.length, mean: r3(S.mean(a)), sd: r3(S.sd(a)), p: Object.fromEntries(Object.entries(S.quantiles(a, [5, 25, 50, 75, 95])).map(([k, v]) => [k, r3(v)])) });
async function side(dir, share, withGrid) {
  const tab = T.load(dir), St = {};
  for (const y of Object.keys(tab.seasons).sort()) St[y] = await season(dir, +y, withGrid ? timingModel(tab.seasons[y].batter) : null, share);
  return { tab, St, V: rows(tab, St) };
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED);
  const M = await side(o.cache, PLATE_MLB, true), V = M.V, ys = Object.keys(V).sort();
  const VAL = validate(o.cache, M.St), NEST = Object.fromEntries(ys.map((y) => [y, nested(V[y], rng)]));
  const REL = { raw: reliability(V, [], rng), after_bs: reliability(V, ['bat_speed'], rng), full: reliability(V, XS, rng) };
  const WORTH = ys.slice(0, -1).map((t, i) => worth(V, t, ys[i + 1], rng)).filter(Boolean), SAME = ys.map((t) => worth(V, t, t, rng)).filter(Boolean);
  const G = grid(M.St['2025'].bip), G26 = grid(M.St['2026'].bip);
  const ladder = distOf(ys.flatMap((y) => Object.values(V[y]).map((e) => e.all.sq)).filter(Number.isFinite));
  const dist = Object.fromEntries(ys.map((y) => [y, distOf(Object.values(V[y]).map((e) => e.all.sq).filter(Number.isFinite))]));
  const gameDef = distOf(Object.keys(V['2025']).map((id) => M.St['2025'].acc[id].all).map((a) => ((a.conEv || 0) >= MIN ? 100 * a.sqPlAll / a.conEv : NaN)).filter(Number.isFinite));
  let E = null;
  if (o.engine) {
    const N = await side(o.engine, B3.tune.SWING.plateShare, false), ey = Object.keys(N.V).sort(), all = (f) => ey.flatMap((y) => Object.values(N.V[y]).map(f)).filter(Number.isFinite);
    const own = (a) => ((a.conEv || 0) >= MIN ? 100 * a.sqPlAll / a.conEv : NaN), first = N.V[ey[0]];
    const ownAll = ey.flatMap((y) => Object.entries(N.V[y]).map(([id]) => own(N.St[y].acc[id].all))).filter(Number.isFinite);
    E = { seasons: ey.map(Number), sq: distOf(all((e) => e.all.sq)), own_def: distOf(ownAll), half: pairR(resid(sel(first, (e) => e.h[0]), []), resid(sel(first, (e) => e.h[1]), []), rng, true),
      after_bs_half: pairR(resid(sel(first, (e) => e.h[0]), ['bat_speed']), resid(sel(first, (e) => e.h[1]), ['bat_speed']), rng, true), simple: simple(first) };
  }
  return write({ o, V, ys, VAL, NEST, REL, WORTH, SAME, G, G26, ladder, dist, gameDef, E, M, SEED, REPS, XS, BLOCKS, D_EDGES, A_EDGES, DEFS, f2, r3 });
}

function write(x) {
  const { o, V, ys, VAL, NEST, REL, WORTH, SAME, G, G26, ladder, dist, gameDef, E } = x, ms = Date.now() - o.t0, N25 = NEST['2025'];
  const at = (a, y) => a.find((s) => s.season === y || s.to === y), h25 = at(REL.full.half, 2025), h26 = at(REL.full.half, 2026), w25 = at(WORTH, 2025), w26 = at(WORTH, 2026);
  const ok = (h, w) => !!(h && w && h.r >= 0.25 && h.ci[0] > 0.10 && Math.abs(w.est) >= 2);
  const pr = (y, b) => NEST[y].partial_r2.find((p) => p.block === b), owner = (y) => (pr(y, 'spatial').est > pr(y, 'temporal').est ? 'Contact' : 'Timing');
  const defMin = Math.min(...VAL.map((v) => v.defs.savant.r));
  const gates = [
    { id: 'B2-def', question: 'Does squared-up per contact from the cache match Savant\'s bat-tracking leaderboard per batter?', rule: 'r >= 0.98 per batter, every season (batters with 30+ competitive contacts)',
      value: at(VAL, 2025).defs.savant.r, n: at(VAL, 2025).defs.savant.n, season: 2025, verdict: defMin >= 0.98 ? 'pass' : 'fail', replicated: at(VAL, 2026).defs.savant.r >= 0.98,
      consequence: 'pass: the decomposition runs on Savant\'s own definition; fail: stop, report the best r' },
    { id: 'G-SQ', question: 'Does a squared-up residual skill remain after bat speed and the spatial, temporal and plane blocks, and whose is it?',
      rule: 'residual split-half SB >= 0.25 with its interval\'s lower end > 0.10, and +-1 SD of the residual worth >= 2 runs per 600 PA (next season\'s run value per PA)',
      value: h25.r, ci: h25.ci, n: h25.n, season: 2025, worth: w25, verdict: ok(h25, w25) ? 'pass' : 'fail', replicated: ok(h26, w26), worth_2026: w26, sb_2026: h26,
      owner: owner('2025'), consequence: 'pass: bat.square stays, owned by Timing if the temporal block\'s partial r is larger, by Contact if the spatial; fail: squared-up emerges from the two errors and bat.square goes' },
  ];
  const sq = gates[1], ns = ys.map((y) => NEST[y].n);
  const cut = (E) => E.slice(0, -1).map((e, i) => (i + 2 < E.length ? e + '-' + E[i + 1] : e + '+'));
  const tbl = (g, id, season) => ({ id, season, cell: 'P(squared up | competitive ball in play), Savant\'s rule', rows: { label: '|contact depth - league model - own mean|, in', edges: x.D_EDGES }, cols: { label: '|launch angle - attack angle|, deg', edges: x.A_EDGES }, values: g.values, n: g.n, base: g.base, logit: g.logit });
  const ci = (b, se) => [r3(b - 1.96 * se), r3(b + 1.96 * se)];
  const obj = {
    schema: 'b3-audit/1', packet: 'B2', title: 'Squared-up decomposition', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run B2 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: x.SEED, reps: x.REPS },
    populations: ys.map((y) => ({ id: 'bat' + y.slice(2), unit: 'batter-season', filter: y + ', 250+ PA or 300+ competitive swings, 30+ competitive contacts', n: dist[y].n }))
      .concat([{ id: 'bat_all', unit: 'batter-season', filter: '2024-26 pooled, as above', n: ladder.n },
        { id: 'models', unit: 'batter-season', filter: 'as above, every block measure present (2024 / 2025 / 2026: ' + ns.join(' / ') + ')', n: N25.n },
        { id: 'bip25', unit: 'competitive ball in play', filter: '2025, exit speed, launch angle, attack angle and contact depth all present', n: G.logit.n },
        { id: 'bip26', unit: 'competitive ball in play', filter: '2026, as bip25', n: G26.logit.n }])
      .concat(E ? [{ id: 'engine', unit: 'batter-season', filter: 'engine seasons ' + E.seasons.join(', ') + ' (seeds 7, 8), same filter', n: E.sq.n }] : []),
    metrics: { sq_contact: { def: 'squared-up per competitive contact as Savant counts it: competitive balls in play with EV >= 0.8 x (1.23 x bat speed + 0.23 x pitch speed at the plate) / every competitive contact, fouls included', unit: '%', rating: sq.verdict === 'pass' ? sq.owner : 'none', pop: 'bat25',
      dist: dist['2025'], dist_by_season: dist, ladder, rel: { half: REL.raw.half, y2y: REL.raw.y2y }, resid_after_bat_speed: REL.after_bs, resid_full: REL.full,
      game_definition_2025: Object.assign({ def: 'the game\'s own (season.js): plate speed, every contact with an exit speed, fouls can be squared up' }, gameDef), leaderboard: VAL,
      engine: E } },
    relations: ys.map((y) => Object.assign({ id: 'nested_' + y, y: 'sq_contact', season: +y, method: 'OLS on standardized measures; steps add the blocks in order; partial_r2 = each block\'s unique share in the full model (its square root is the multiple partial r)', blocks: x.BLOCKS.map((b) => ({ block: b[0], x: b[1] })) }, NEST[y]))
      .concat([{ id: 'worth_next', method: 'run value per PA (delta_run_exp / PA, 200+ PA) of season t+1 on season t\'s standardized blocks and standardized full residual; the residual\'s coefficient x 600', rows: WORTH, n: Math.min(...WORTH.map((w) => w.n)) },
        { id: 'worth_same', method: 'as worth_next, the same season (noise on both sides; context only)', rows: SAME, n: Math.min(...SAME.map((w) => w.n)) }]),
    tables: [tbl(G, 'sq_by_errors', 2025), tbl(G26, 'sq_by_errors_2026', 2026),
      { id: 'sq_by_depth_error', season: 2025, cell: 'P(squared up | ball in play) by |depth error| alone', rows: { label: '|depth error|, in', edges: x.D_EDGES }, values: G.d.map((c) => c.p), n: G.d.map((c) => c.n) },
      { id: 'sq_by_vertical_error', season: 2025, cell: 'P(squared up | ball in play) by |LA - attack angle| alone', rows: { label: '|LA - attack angle|, deg', edges: x.A_EDGES }, values: G.a.map((c) => c.p), n: G.a.map((c) => c.n) }],
    targets: [
      { id: 'L1.' + (sq.verdict === 'pass' ? sq.owner.toLowerCase() : 'none') + '.sq_contact', layer: 1, rating: sq.verdict === 'pass' ? sq.owner : 'none', kind: 'ladder', stat: 'squared-up per contact (Savant\'s rule), %', pop: 'bat_all', n: ladder.n, p: ladder.p },
      { id: 'L1.sq.per_bat_speed', layer: 1, rating: 'Raw Power', kind: 'slope', stat: 'squared-up % per mph of mean bat speed, zone contact held', per: 'mph', value: N25.simple.per_mph, ci: ci(N25.simple.per_mph, N25.simple.se[0]), n: N25.simple.n },
      { id: 'L1.sq.per_zone_contact', layer: 1, rating: 'Contact', kind: 'slope', stat: 'squared-up % per point of zone contact, bat speed held', per: 'zone-contact point', value: N25.simple.per_zc, ci: ci(N25.simple.per_zc, N25.simple.se[1]), n: N25.simple.n },
      { id: 'L1.sq.errors_grid', layer: 1, rating: 'Timing and Contact', kind: 'table', stat: 'P(squared up | ball in play) on |depth error| x |LA - AA| (tables: sq_by_errors): the shape of timeLoss and lossOff', table: 'sq_by_errors', n: G.logit.n },
    ],
    gates,
    notes: ['Every r carries n; units: batters (batter-seasons or pairs) unless the population says swings.',
      'The full residual is orthogonal to every block by construction (OLS), so its partial r with a block is 0 in-sample; whose it is comes from each block\'s unique partial R^2 in the full model.',
      'Worth uses the plan\'s next-season rule; the 2025 column is 2024\'s residual against 2025\'s run value, the 2026 column 2025 against 2026.'],
  };
  const pc = (d) => f2(d.p[5]) + ' / ' + f2(d.p[50]) + ' / ' + f2(d.p[95]);
  const ci2 = (v) => f2(v.est !== undefined ? v.est : v.r) + ' [' + f2(v.ci[0]) + ', ' + f2(v.ci[1]) + '] (n ' + v.n + ')';
  const brief = `# B2 · Squared-up decomposition
Packet B2 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${x.SEED} · runtime ${Math.round(ms / 1000)} s (plus about 50 s for \`run tables\`)

**Answer.** **Savant's definition is matched** (r ${VAL.map((v) => v.defs.savant.r.toFixed(3)).join(' / ')} in 2024 / 2025 / 2026, n ${VAL.map((v) => v.defs.savant.n).join(' / ')} batters; B1's version had ${VAL.map((v) => f2(v.defs.b1.r)).join(' / ')}): squared-up balls in play, with the pitch's speed **at the plate**, over **every** competitive contact, fouls included. **G-SQ ${sq.verdict === 'pass' ? 'passes' : 'fails'}${sq.replicated ? ' and replicates in 2026' : ''}**: after bat speed and the spatial, temporal and plane blocks (R² ${ys.map((y) => f2(NEST[y].full.est)).join(' / ')}), a residual remains that is a skill (SB ${f2(h25.r)}, year to year ${REL.full.y2y.map((r) => f2(r.r)).join(' / ')}) worth ${f2(w25.est)} runs per 600 PA at 1 SD (interval ${f2(w25.ci[0])}–${f2(w25.ci[1])}). **Whose:** the spatial block, not the temporal (unique partial R² ${f2(pr('2025', 'spatial').est)} against ${f2(pr('2025', 'temporal').est)} in 2025, the same order every season), so by the packet's rule \`bat.square\` stays **on ${sq.owner}**, against Session 11's choice (Timing): the owner's call.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| B2-def | ${gates[0].rule} | r ${gates[0].value.toFixed(3)} (n ${gates[0].n}) | r ${at(VAL, 2026).defs.savant.r.toFixed(3)} (n ${at(VAL, 2026).defs.savant.n}) | ${gates[0].verdict} |
| G-SQ | ${sq.rule} | SB ${ci2(h25)}; worth ${ci2(w25)} | SB ${ci2(h26)}; worth ${ci2(w26)} | ${sq.verdict}${sq.replicated ? ', replicated' : ', not replicated'}; owner ${sq.owner} |

| Key number | MLB | Engine now | Note |
|---|---|---|---|
| squared-up per contact, Savant's rule, p5 / p50 / p95 | ${pc(dist['2025'])} (n ${dist['2025'].n}) | ${E ? pc(E.sq) + ' (n ' + E.sq.n + ')' : '—'} | MLB 2025; engine seeds 7, 8 |
| the game's own Sq-up% (fouls can count), p5 / p50 / p95 | ${pc(gameDef)} (n ${gameDef.n}) | ${E ? pc(E.own_def) : '—'} | what \`season.js\` counts; Savant's leaderboard reads the row above |
| split-half SB of squared-up | ${f2(at(REL.raw.half, 2025).r)} (n ${at(REL.raw.half, 2025).n}) | ${E && E.half ? f2(E.half.r) + ' (n ' + E.half.n + ')' : '—'} | |
| SB of its residual after bat speed | ${f2(at(REL.after_bs.half, 2025).r)} | ${E && E.after_bs_half ? f2(E.after_bs_half.r) : '—'} | |
| R² of bat speed + zone contact | ${f2(N25.simple.r2)} (n ${N25.simple.n}) | ${E ? f2(E.simple.r2) + ' (n ' + E.simple.n + ')' : '—'} | |
| points per mph of bat speed (zone contact held) | ${f2(N25.simple.per_mph)} ± ${f2(N25.simple.se[0])} | ${E ? f2(E.simple.per_mph) + ' ± ' + f2(E.simple.se[0]) : '—'} | ± one SE |
| points per zone-contact point (bat speed held) | ${f2(N25.simple.per_zc)} ± ${f2(N25.simple.se[1])} | ${E ? f2(E.simple.per_zc) + ' ± ' + f2(E.simple.se[1]) : '—'} | |
| r with bat speed; with zone contact | ${f2(N25.simple.r_bs)}; ${f2(N25.simple.r_zc)} | ${E ? f2(E.simple.r_bs) + '; ' + f2(E.simple.r_zc) : '—'} | |

**The nested models** (batter-seasons, standardized; n ${ns.join(' / ')} for 2024 / 2025 / 2026; intervals in \`B2.json\`).

| Step (adds) | R² 2024 | R² 2025 | R² 2026 | Unique partial R² in the full model, 2024 / 2025 / 2026 |
|---|---|---|---|---|
${x.BLOCKS.map((b, j) => `| ${b[0]} (${b[1].join(', ')}) | ${ys.map((y) => f2(NEST[y].steps[j].r2)).join(' | ')} | ${ys.map((y) => f2(pr(y, b[0]).est)).join(' / ')} (2025: ${f2(pr('2025', b[0]).ci[0])}–${f2(pr('2025', b[0]).ci[1])}) |`).join('\n')}

Full-model coefficients 2025 (standardized b; partial r): ${N25.coef.map((c) => c.x + ' ' + f2(c.b) + '; ' + f2(c.partial_r)).join(' · ')}.

| Residual of squared-up on | SB 2024 / 2025 / 2026 | Year to year 24→25 / 25→26 |
|---|---|---|
${[['nothing (raw)', REL.raw], ['bat speed', REL.after_bs], ['every block', REL.full]].map(([l, r]) => `| ${l} | ${r.half.map((h) => f2(h.r)).join(' / ')} | ${r.y2y.map((h) => f2(h.r) + ' (n ' + h.n + ')').join(' / ')} |`).join('\n')}

Worth of 1 SD of the full residual: next season ${WORTH.map((w) => w.from + '→' + w.to + ' ' + ci2(w)).join(', ')}; same season ${SAME.map((w) => w.from + ' ' + f2(w.est)).join(', ')} runs per 600 PA.

**The swing-level grid** (2025, P(squared up) on competitive balls in play, n ${G.logit.n}; league rate ${f2(G.base)}; rows |depth error| in inches, columns |launch angle − attack angle| in degrees; n per cell in the JSON, every cell ≥ ${Math.min(...G.n.flat())}).

| depth \\ vertical | ${cut(x.A_EDGES).join(' | ')} | all |
|---|${x.A_EDGES.slice(1).map(() => '---|').join('')}---|
${G.values.map((r, i) => `| ${cut(x.D_EDGES)[i]} | ${r.map(f2).join(' | ')} | ${f2(G.d[i].p)} |`).join('\n')}
| all | ${G.a.map((c) => f2(c.p)).join(' | ')} | ${f2(G.base)} |

Logistic on the two errors in SD units (${f2(G.logit.scale[0])} in, ${f2(G.logit.scale[1])} °): ${G.logit.terms.map((t, i) => t + ' ' + f2(G.logit.b[i + 1]) + ' ± ' + f2(G.logit.se[i + 1])).join(', ')} (2026: ${G26.logit.terms.map((t, i) => t + ' ' + f2(G26.logit.b[i + 1])).join(', ')}; n ${G26.logit.n}).

${TEXT}

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache"; then verify the hashes there
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run tables --cache=$ECACHE
node tools/audit.js run B2 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
  const w = require('./report').write('B2', obj, brief), rel = (f) => path.relative(path.join(__dirname, '..', '..', '..'), f);
  console.log('wrote ' + rel(w.json) + ' and ' + rel(w.brief) + '; B2-def ' + gates[0].verdict + ' (r ' + f2(defMin) + ' worst season), G-SQ ' + sq.verdict + ' (SB ' + f2(h25.r) + ', worth ' + f2(w25.est) + ', owner ' + sq.owner + ')');
}

const TEXT = `**Definitions tried** (r with the leaderboard's squared-up per bat contact, 2024 / 2025 / 2026; in \`B2.json\`, \`metrics.sq_contact.leaderboard\`): release speed, every tracked contact over tracked contacts (B1's) 0.82 / 0.86 / 0.86, mean +9 to +10 points; plate speed, the same sets 0.82 / 0.86 / 0.87; release speed, balls in play over all contacts 0.99, mean −1.6 points; **plate speed, balls in play over all contacts 0.998 / 0.999 / 0.999, mean within 0.05 points** (Savant's). Competitive contacts match the leaderboard's \`contact\` count at r 1.00 (mean off by 1 a batter).

**What it changes in Phase 2.**
- **The game's Sq-up% is not Savant's.** \`season.js\` counts every contact with an exit speed and lets a foul be squared up, as B1's formula did; Savant counts only balls in play as squared up and keeps fouls in the denominator. On MLB that is 46 against 33 at the median. Phase 2 should count it Savant's way (and its plate speed is 0.915 of release in MLB 2025 against the engine's \`SWING.plateShare\` 0.9). B1's \`sq_contact\` and \`sq_swing\` ladders are on the old rule; the ladder to use is B2's (\`L1.contact.sq_contact\`: 26.0 / 32.6 / 39.7 at p5 / p50 / p95, 2024–26, n 1,107).
- **\`bat.square\` stays** (G-SQ passes, replicated): squared-up keeps a stable part (SB 0.51, year to year 0.50–0.52) that bat speed, zone contact, miss distance, the vertical where-error, timing consistency, contact depth and attack-angle spread don't explain, worth 2.3–3.0 runs per 600 PA at 1 SD.
- **Whose (needs the owner):** by the packet's rule, **Contact**: the spatial block explains 0.16–0.24 of squared-up on its own, the temporal block 0.00–0.03, every season. Session 11's choice (owner's) put squaring up on Timing; B2 doesn't change it, it reports that hitter-level timing consistency barely predicts squared-up. Two readings for the owner: move \`bat.square\` to Contact, or keep it on Timing as a separate "barrel" skill that MLB's timing measures don't see. The plane block (attack-angle spread, Launch's) is nearly as large as the spatial (0.09–0.20).
- **Engine now:** squared-up (Savant's rule) runs about 3 points high (median 36.4 against 33.2), is a little more stable beyond bat speed (0.73 against 0.64), and costs half as much per mph of bat speed (−0.29 against −0.52 points per mph, zone contact held); the slope on zone contact is MLB's (0.28 both). For Raw Power's costs (B3's \`barrelCost\`) and \`bat.square\`'s spread.
- **The shape of the two losses** (\`L1.sq.errors_grid\`): the vertical where-error is the big term and bends (P flat to about 15°, 0.74 at 15–25°, 0.60 at 25–40°, 0.28 past 40°); the depth (timing) error is small and nearly linear in the logit (0.70 under 4 in to 0.59 at 9–13 in, 0.48 past 13), and the two interact less than additively in the logit (d × a +0.11 to +0.12): once one error is large, the other costs less. Phase 2 checks \`lossOff\` against the vertical column and \`timeLoss\` against the depth rows once the engine exports its own two errors (it has no attack angle or contact depth today).

**Claude's defaults (B2).**
- **Squared-up** = Savant's rule as found above: competitive swings (B1's rule: no bunts, bat speed at or above the batter's season 10th percentile, or exit speed 90+ with bat speed 60+), balls in play with EV ≥ 0.8 × (1.23 × bat speed + 0.23 × plate speed) over every competitive contact. Plate speed from Statcast's trajectory at the front of the plate (y = 17/12 ft); 0.915 × release speed when the trajectory is missing (MLB's 2025 mean ratio); the engine's own \`plateShare\` (0.9) for the engine. 30+ contacts for a season or a half.
- **Blocks** as the plan lists them: spatial = zone contact, miss distance, vertical where-error (B1 tags the last one Launch); temporal = timing consistency, mean contact depth; plane = attack-angle spread, ideal attack angle. B1's definitions and filters (250+ PA or 300+ competitive swings), read from the tables.
- **Whose:** the full residual has no correlation with any block in its own sample (least squares), so ownership is each block's unique partial R² in the full model (its square root is the block's multiple partial r with squared-up, given the rest); per-measure partial r are in the JSON.
- **Worth:** next season's run value per PA (\`delta_run_exp\` per PA, 200+ PA) on this season's standardized block measures and standardized residual; the residual's coefficient × 600. The gate's 2025 column is 2024's residual against 2025's runs, the 2026 column 2025 against 2026; same-season worth is context only.
- **The grid:** competitive balls in play with exit speed, launch angle, attack angle and contact depth. Depth error = |contact depth − the league timing model (B1's, per season) − the batter's own mean residual|, so it matches timing consistency; vertical error = |launch angle − attack angle|. Edges 0, 2, 4, 6, 9, 13 in and 0, 5, 10, 15, 25, 40 °. Logistic with both errors in SD units, their squares and their product (ridge 1e-6).
- Seed 20261212, 1,000 bootstrap resamples per interval.

**Caveats.**
- **Worth is the gate's weakest part:** 2.27 runs per 600 PA passes the 2-run rule on its point value, but its interval reaches 0.29 (2026's: 1.29–4.75). The plan's value rule uses one season's residual to predict the next, which understates true worth by the residual's reliability (about 0.5).
- **The vertical where-error is partly an outcome:** a mishit's launch angle scatters, so |LA − attack angle| is large because the ball wasn't squared up as much as the other way round. Read the grid as the joint shape the engine must reproduce, not as a causal curve. The same goes for the vertical where-error's weight in the spatial block.
- Contact depth stands in for timing in inches, not milliseconds; a faster bat covers more inches a millisecond.
- The grid uses balls in play only: fouls are never squared up by Savant's rule and mostly lack a launch angle in the cache.
- Qualified hitters only (survivorship); the engine runs split-half only (each engine season is a new league), and the nested models and the grid are MLB-only (the engine has no bat tracking 2.0).
- MLB on the game's own definition (46.2 median) sits near the engine's (47.3), so the displayed stat was calibrated on the old rule; on Savant's rule the engine is 3 points high.
- Size: \`B2.js\` about 320 lines, about 75 of them this brief's text: past the packets' 300 by the prose, as B1. No hook in \`tools/audit.js\` was needed (its \`run\` takes any packet ID).`;

module.exports = { run, plateSpeed, SQ, DEFS, season, rows, timingModel, resid, pairR, XS }; // the rest: tools/batladder.js (R2.2a)
