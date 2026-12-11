// H1's three added tests (Claude's defaults, from X4's flags and the owner's questions of Dec 11; called by H1.js).
// THE RULES (fixed and committed before any number below was computed; description, not ledger gates):
// (1) Command's walk test. Pitchers with 250+ batters faced in both seasons of a pair (2024->25, 2025->26). Each pitcher-season's
//   games alternate into two halves by date. Change (t+1 minus t) in BB % (walks incl. intentional per batter faced) and in zone %
//   adjusted as P4 does (in-zone minus the league's rate by pitch type x count, points) from one half, against the change in runs
//   saved per 9 innings (-delta_run_exp per batter faced x 38.4) from the OTHER half (so a walk is never on both sides), with the
//   change in X2's Stuff (per 100 pitches, the whole season) held; both orientations stacked, cluster bootstrap by pitcher (1000).
//   Corrected slope = raw / the change's split-half reliability (r of the two halves' changes). Beside it: the same-half slope
//   (mechanical) and the linear-weights cost of 1 BB point (a walk PA's mean run value minus the mean PA's, x 0.01 x 38.4).
//   Reading: "walks matter within a pitcher" if the corrected cross-half BB slope's interval excludes 0 (negative).
// (2) Timing at short horizons. MLB 2025, every swing with a contact depth (intercept y): its error = depth minus B1's league timing
//   model (depth ~ inside + height + speed + breaking + off-speed, fitted on contact swings). Engine 2027: the swing's timing (ms)
//   times the pitch's speed, in inches. Bands: fastballs (FF SI FC) at 95+ mph against every other pitch. Per band: whiff per swing and
//   squared-up per contact (B2's rule: EV >= 0.8 x (1.23 bat speed + 0.23 pitch speed)) by |error| bin; within-batter slopes (linear
//   probability, batter means removed) per inch of |error|; fast minus rest. Season level: each batter's timing SD (contact swings, odd
//   dates, 50+) against the even dates' whiff % and squared-up % per band (30+ swings / 20+ contacts per band), bat speed held, per SD.
//   Reading: "timing matters more against velocity" if the fast-minus-rest within slope's interval excludes 0 (more whiffs per inch).
// (3) Selection check. X4's ladder (same proxies, model and outcome) on all players with 100+ PA or batters faced, beside X4's own
//   populations (B1's filter, 250+ batters faced) rerun with the same code (a parity check on X4's point estimates). Reading: survivorship
//   flattens a skill if its 100+ runs per SD lies above the 250+ interval; the proxies' split-half reliabilities beside it, since a
//   wider, noisier population also attenuates.
'use strict';
const S = require('../stats');
const cache = require('./cache');
const T = require('./tables');
const B1 = require('./B1');
const X4 = require('./X4');
const { NOT_PA } = require('./H1');

const REPS = 1000, PER9 = 38.4, FBT = new Set(['FF', 'SI', 'FC']), BINS = [0, 1, 2, 4, 6];
const fin = Number.isFinite, inZ = (z) => z === 'heart' || z === 'shadowIn';
const q = (a, p) => { const s = a.filter(fin).sort((x, y) => x - y); return s[Math.min(s.length - 1, Math.floor(p * s.length))]; };
function bootIds(ids, stat, rng) { // stat(list of ids) -> { key: number }; cluster bootstrap by id
  const est = stat(ids), reps = []; for (let k = 0; k < REPS; k++) { const s = []; for (let i = 0; i < ids.length; i++) s.push(ids[rng.int(ids.length)]); reps.push(stat(s)); }
  const ci = {}; for (const k in est) ci[k] = [q(reps.map((r) => r[k]), 0.025), q(reps.map((r) => r[k]), 0.975)]; return { est, ci, n: ids.length };
}

// ---- (1) the walk test ----
async function walkTest(dir, VP, rng) {
  const lg = {}, ps = {}; let cur = null, curRv = 0; const pav = { walk: [0, 0], all: [0, 0] };
  await cache.each(dir, (r) => { if (r.zone && r.pitch_type && r.count) { const k = r.game_date.slice(0, 4) + r.pitch_type + r.count, c = (lg[k] = lg[k] || [0, 0]); c[0]++; if (inZ(r.zone)) c[1]++; } },
    { cols: ['game_date', 'pitch_type', 'count', 'zone'] });
  await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), e = ((ps[y] = ps[y] || {})[r.pitcher] = ps[y][r.pitcher] || {}), g = (e[r.game_pk] = e[r.game_pk] || { d: r.game_date, bf: 0, bb: 0, rv: 0, zN: 0, zIn: 0, zEx: 0 });
    const pa = r.game_pk * 1000 + r.at_bat_number; if (pa !== cur) { cur = pa; curRv = 0; } if (fin(r.delta_run_exp)) { g.rv += r.delta_run_exp; curRv += r.delta_run_exp; }
    if (r.zone && r.pitch_type && r.count) { const c = lg[y + r.pitch_type + r.count]; g.zN++; g.zIn += inZ(r.zone) ? 1 : 0; g.zEx += c[1] / c[0]; }
    if (r.events && !NOT_PA.test(r.events)) { g.bf++; const w = /walk/.test(r.events); if (w) g.bb++; pav.all[0]++; pav.all[1] += curRv; if (w) { pav.walk[0]++; pav.walk[1] += curRv; } }
  }, { cols: ['game_pk', 'game_date', 'at_bat_number', 'pitcher', 'pitch_type', 'count', 'zone', 'events', 'delta_run_exp'] });
  const V = {}; // season -> id -> { bf, h: [ {bb, z, y}, ... ] }
  for (const y in ps) for (const id in ps[y]) {
    const gs = Object.entries(ps[y][id]).sort((a, b) => (a[1].d < b[1].d ? -1 : a[1].d > b[1].d ? 1 : a[0] - b[0])), h = [0, 1].map(() => ({ bf: 0, bb: 0, rv: 0, zN: 0, zIn: 0, zEx: 0 }));
    gs.forEach(([, g], i) => { for (const k in h[i % 2]) h[i % 2][k] += g[k]; });
    const bf = h[0].bf + h[1].bf; if (bf < 100) continue;
    (V[y] = V[y] || {})[id] = { bf, h: h.map((x) => ({ bb: 100 * x.bb / x.bf, z: 100 * (x.zIn - x.zEx) / x.zN, y: -PER9 * x.rv / x.bf })) };
  }
  const rows = [];
  for (const t of ['2024', '2025']) { const A = V[t] || {}, B = V[+t + 1] || {};
    for (const id in A) { const a = A[id], b = B[id], sa = VP[t] && VP[t][id], sb = VP[+t + 1] && VP[+t + 1][id]; if (!b || a.bf < 250 || b.bf < 250 || !sa || !sb) continue;
      const d = (k, h) => b.h[h][k] - a.h[h][k]; if (![0, 1].every((h) => fin(d('bb', h)) && fin(d('z', h)) && fin(d('y', h)))) continue;
      rows.push({ id: t + ':' + id, pid: id, t, s: sb.stuff - sa.stuff, bb: [d('bb', 0), d('bb', 1)], z: [d('z', 0), d('z', 1)], y: [d('y', 0), d('y', 1)] }); } }
  const rel = (rs, k) => S.corr(rs.map((r) => r[k][0]), rs.map((r) => r[k][1]));
  const fit = (rs, xs, same) => { const Y = [], X = []; for (const r of rs) for (const h of [0, 1]) { Y.push(r.y[same ? h : 1 - h]); X.push(xs.map((k) => r[k][h]).concat([r.s])); } return S.ols(Y, X); };
  const stat = (rs) => { const b1 = fit(rs, ['bb']), b2 = fit(rs, ['z']), b3 = fit(rs, ['bb', 'z']), m = fit(rs, ['bb'], true), rb = rel(rs, 'bb'), rz = rel(rs, 'z');
    return { bb: b1[1], bb_corr: b1[1] / rb, z: b2[1], z_corr: b2[1] / rz, bb_joint: b3[1], z_joint: b3[2], stuff: b1[2], bb_same_half: m[1], rel_bb: rb, rel_z: rz }; };
  const res = {};
  for (const [k, sel] of [['pooled', null], ['2024-25', '2024'], ['2025-26', '2025']]) {
    const rs0 = rows.filter((r) => !sel || r.t === sel), by = new Map(); for (const r of rs0) { if (!by.has(r.pid)) by.set(r.pid, []); by.get(r.pid).push(r); }
    res[k] = Object.assign(bootIds([...by.keys()], (ids) => stat([].concat(...ids.map((i) => by.get(i)))), rng), { pairs: rs0.length });
  }
  const walkRuns = pav.walk[1] / pav.walk[0] - pav.all[1] / pav.all[0];
  return { res, walk_minus_mean_pa: walkRuns, mech_per_point: -0.01 * walkRuns * PER9, n_walks: pav.walk[0], n_pa: pav.all[0], halves: V };
}

// ---- (2) timing at short horizons ----
async function timingTest(dir, year, engine, rng) {
  const W = []; const xtx = Array.from({ length: 6 }, () => new Array(6).fill(0)), xty = new Array(6).fill(0);
  await cache.each(dir, (r) => {
    if (r.swing !== 1 || r.bunt || !fin(r.release_speed)) return;
    const off = T.OFF.has(r.pitch_type), brk = T.BRK.has(r.pitch_type), w = { b: r.batter, odd: +r.game_date.slice(8, 10) % 2, fast: FBT.has(r.pitch_type) && r.release_speed >= 95 ? 1 : 0, wh: r.whiff === 1 ? 1 : 0, sq: -1, bs: r.bat_speed, e: NaN };
    if (!w.wh && fin(r.launch_speed) && fin(r.bat_speed)) w.sq = r.launch_speed >= 0.8 * (1.23 * r.bat_speed + 0.23 * r.release_speed) ? 1 : 0;
    if (engine) { if (!fin(r.timing)) return; w.e = r.timing / 1000 * r.release_speed * 5280 / 3600 * 12; } else {
      const iy = r.intercept_ball_minus_batter_pos_y_inches; if (!fin(iy) || !fin(r.plate_x) || !fin(r.plate_z) || !r.sz_top) return;
      w.x = [1, r.stand === 'L' ? r.plate_x : -r.plate_x, r.plate_z - (r.sz_top + r.sz_bot) / 2, r.release_speed, brk ? 1 : 0, off && !brk ? 1 : 0]; w.d = iy;
      if (!w.wh) for (let i = 0; i < 6; i++) { xty[i] += w.x[i] * iy; for (let j = 0; j < 6; j++) xtx[i][j] += w.x[i] * w.x[j]; } }
    W.push(w);
  }, { years: [year], cols: ['game_date', 'batter', 'stand', 'pitch_type', 'release_speed', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'intercept_ball_minus_batter_pos_y_inches', 'whiff', 'swing', 'bunt', 'launch_speed', 'bat_speed', 'timing'] });
  if (!engine) { const Ai = S.inverse(xtx), beta = Ai.map((row) => row.reduce((t, v, j) => t + v * xty[j], 0)); for (const w of W) w.e = w.d - w.x.reduce((t, v, j) => t + v * beta[j], 0); }
  const bin = (a) => { let k = 0; while (k + 1 < BINS.length && a >= BINS[k + 1]) k++; return k; };
  const tab = [0, 1].map(() => BINS.map(() => [0, 0, 0, 0])); for (const w of W) { const c = tab[w.fast][bin(Math.abs(w.e))]; c[0]++; c[1] += w.wh; if (w.sq >= 0) { c[2]++; c[3] += w.sq; } }
  const per = new Map(); // batter -> per band [whiff: n sx sy sxx sxy, sq: n sx sy sxx sxy]
  for (const w of W) { let a = per.get(w.b); if (!a) { a = new Float64Array(20); per.set(w.b, a); } const x = Math.abs(w.e), o = w.fast * 10;
    a[o] += 1; a[o + 1] += x; a[o + 2] += w.wh; a[o + 3] += x * x; a[o + 4] += x * w.wh; if (w.sq >= 0) { a[o + 5] += 1; a[o + 6] += x; a[o + 7] += w.sq; a[o + 8] += x * x; a[o + 9] += x * w.sq; } }
  const within = (ids) => { const s = new Float64Array(8); for (const id of ids) { const a = per.get(id); for (let band = 0; band < 2; band++) for (let m = 0; m < 2; m++) { const o = band * 10 + m * 5, n = a[o]; if (n < 2) continue;
      s[band * 4 + m * 2] += a[o + 4] - a[o + 1] * a[o + 2] / n; s[band * 4 + m * 2 + 1] += a[o + 3] - a[o + 1] * a[o + 1] / n; } }
    const b = (k) => 100 * s[k] / s[k + 1]; return { whiff_rest: b(0), sq_rest: b(2), whiff_fast: b(4), sq_fast: b(6), whiff_diff: b(4) - b(0), sq_diff: b(6) - b(2) }; };
  const wi = bootIds([...per.keys()], within, rng);
  const bat = new Map(); for (const w of W) { let a = bat.get(w.b); if (!a) { a = { e: [], bs: [], ev: [0, 0, 0, 0, 0, 0, 0, 0] }; bat.set(w.b, a); }
    if (w.odd && w.sq >= 0) a.e.push(w.e); if (fin(w.bs)) a.bs.push(w.bs); if (!w.odd) { const o = w.fast * 4; a.ev[o]++; a.ev[o + 1] += w.wh; if (w.sq >= 0) { a.ev[o + 2]++; a.ev[o + 3] += w.sq; } } }
  const B = [...bat].filter(([, a]) => a.e.length >= 50 && a.ev[0] >= 30 && a.ev[4] >= 30 && a.ev[2] >= 20 && a.ev[6] >= 20 && a.bs.length >= 50).map(([id, a]) => ({ id, tsd: S.sd(a.e), bs: S.mean(a.bs), wr: 100 * a.ev[1] / a.ev[0], wf: 100 * a.ev[5] / a.ev[4], sr: 100 * a.ev[3] / a.ev[2], sf: 100 * a.ev[7] / a.ev[6] }));
  const z = (k) => { const m = S.mean(B.map((b) => b[k])), s = S.sd(B.map((b) => b[k])); return (v) => (v - m) / s; }, zt = z('tsd'), zb = z('bs'), byB = new Map(B.map((b) => [b.id, b]));
  const between = (ids) => { const rs = ids.map((i) => byB.get(i)), X = rs.map((b) => [zt(b.tsd), zb(b.bs)]), o = {}; for (const k of ['wr', 'wf', 'sr', 'sf']) o[k] = S.ols(rs.map((b) => b[k]), X)[1]; o.w_diff = o.wf - o.wr; o.s_diff = o.sf - o.sr; return o; };
  const be = bootIds(B.map((b) => b.id), between, rng);
  const es = W.map((w) => Math.abs(w.e));
  return { year, swings: W.length, fast_swings: W.filter((w) => w.fast).length, batters: per.size, err_p50: q(es, 0.5), err_p90: q(es, 0.9), timing_sd_p50: q(B.map((b) => b.tsd), 0.5),
    bins: BINS, table: tab, within: wi, between: Object.assign(be, { n_batters: B.length }) };
}

// ---- (3) the selection check ----
async function selection(dir, rng, say) {
  const tab = T.load(dir), out = {}, BK = X4.BAT.map((b) => b[0]), PK = X4.PIT.map((p) => p[0]);
  const K = T.K; // B1's league timing model per season, for the timing SD halves (reliability)
  const tm = (side) => { const A = Array.from({ length: K }, () => new Array(K).fill(0)), v = new Array(K).fill(0); for (const id in side) { const a = side[id].all; if (!a.xtx) continue; for (let i = 0; i < K; i++) { v[i] += a.xty[i]; for (let j = 0; j < K; j++) A[i][j] += a.xtx[i * K + j]; } } const Ai = S.inverse(A); return Ai.map((r) => r.reduce((t, x, j) => t + x * v[j], 0)); };
  const tsd = B1.M.find((m) => m[0] === 'timing_sd')[4];
  for (const [pop, min] of [['x4', null], ['100', 100]]) {
    const VB = X4.batters(tab, dir, min); X4.standardize(VB, BK.concat(['yb']));
    const VP = await X4.pitchers(tab, dir, say, min || 250); await X4.walks(dir, VP); X4.standardize(VP, PK.concat(['put_away', 'walks']));
    const LB = X4.ladder(VB, BK, 600, rng, 'batters'), LP = X4.ladder(VP, PK, X4.PER_GAME, rng, 'pitchers'), LW = X4.ladder(VP, ['velocity', 'extension', 'movement', 'walks'], X4.PER_GAME, rng, 'walks');
    const relT = [];
    for (const y of ['2024', '2025', '2026']) { const side = tab.seasons[y].batter, b = tm(side), a = [], c = [];
      for (const id in VB[y] || {}) { const h = side[id].h, u = tsd(h[0], { b, half: true }), w = tsd(h[1], { b, half: true }); if (fin(u) && fin(w)) { a.push(u); c.push(w); } }
      relT.push({ season: +y, sb: S.spearmanBrown(S.corr(a, c)), n: a.length });
    }
    const pick = (L, k) => { const r = L.pooled.rows.find((x) => x.skill === k); return { b: r.b, ci: r.ci, per_game_10: r.per_game_10, ci_game: r.ci_game, n: L.pooled.n, ids: L.pooled.ids, y2025: L['2025'].rows.find((x) => x.skill === k).b, y2026: L['2026'].rows.find((x) => x.skill === k).b }; };
    out[pop] = { timing: pick(LB, 'timing'), command: pick(LP, 'command'), walks: pick(LW, 'walks'), raw_power: pick(LB, 'raw_power'), velocity: pick(LP, 'velocity'), rel_timing: relT,
      n_bat: Object.fromEntries(Object.entries(VB).map(([y, v]) => [y, Object.keys(v).length])), n_pit: Object.fromEntries(Object.entries(VP).map(([y, v]) => [y, Object.keys(v).length])), VP };
    say('selection ' + pop + ': timing ' + out[pop].timing.b.toFixed(2) + ', command ' + out[pop].command.b.toFixed(3) + ', walks ' + out[pop].walks.b.toFixed(3));
  }
  return out;
}

const relW = (VP, H) => ['2024', '2025', '2026'].map((y) => { const a = [], b = []; for (const id in VP[y] || {}) { const h = H[y] && H[y][id]; if (h && fin(h.h[0].bb) && fin(h.h[1].bb)) { a.push(h.h[0].bb); b.push(h.h[1].bb); } }
  return { season: +y, sb: S.spearmanBrown(S.corr(a, b)), n: a.length }; });
async function run(o, mlb, eng, B3, say) {
  const rng = B3.rng.create(20261217), sel = await selection(o.cache, rng, say), wt = await walkTest(o.cache, sel.x4.VP, rng);
  for (const pop of ['x4', '100']) { sel[pop].rel_walks = relW(sel[pop].VP, wt.halves); delete sel[pop].VP; }
  delete wt.halves; say('walk test: pooled BB slope ' + wt.res.pooled.est.bb_corr.toFixed(3));
  const tm = await timingTest(o.cache, 2025, false, rng), te = await timingTest(o.engine, 2027, true, rng);
  say('timing: MLB fast-minus-rest whiff slope ' + tm.within.est.whiff_diff.toFixed(2) + ', engine ' + te.within.est.whiff_diff.toFixed(2));
  return { walk: wt, timing: { mlb: tm, eng: te }, sel };
}
module.exports = { run, walkTest, timingTest, selection };
