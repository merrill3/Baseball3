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

function write(x) { if (process.env.B2_DUMP) { fs.writeFileSync(process.env.B2_DUMP, JSON.stringify(x, (k, v) => (k === 'M' || k === 'V' || k === 'o' ? undefined : v), 1)); return; } return writeOut(x); }
function writeOut() { throw new Error('todo'); }

module.exports = { run, plateSpeed, SQ, DEFS };
