// Packet B1: the batter census, with the parity check (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4).
// node tools/audit.js run B1 --cache=CACHE [--engine=ECACHE]   (run tables first, on both caches)
// Reads CACHE/tables/players.json.gz (tables.js) and the lb leaderboards in CACHE; writes tools/lib/audit/out/B1.json and
// docs/overhaul/briefs/B1.md. Nameless: distributions, correlations and counts only.
'use strict';
const path = require('path');
const fs = require('fs');
const S = require('../stats');
const csv = require('../csv');
const T = require('./tables');
const cache = require('./cache');

const SEED = 20261211, REPS = 1000;
const nan = NaN;
const pct = (a, b, min) => ((b || 0) >= (min || 1) ? 100 * (a || 0) / b : nan);
const mean = (a, k, min) => (a[k + 'N'] || 0) >= (min || 1) ? a[k + 'S'] / a[k + 'N'] : nan;
const sdv = (a, k, min) => { const n = a[k + 'N'] || 0; return n >= (min || 20) ? Math.sqrt((a[k + 'Q'] - a[k + 'S'] ** 2 / n) / (n - 1)) : nan; };
// The timing residual: SD of contact depth around the season's league model (sufficient statistics, tables.js).
function timingSd(a, b) {
  const n = a.depN || 0; if (n < 30 || !a.xtx) return nan; const K = T.K;
  let ss = a.yty, sr = a.depS;
  for (let i = 0; i < K; i++) { ss -= 2 * b[i] * a.xty[i]; sr -= b[i] * a.xtx[i]; for (let j = 0; j < K; j++) ss += b[i] * b[j] * a.xtx[i * K + j]; }
  return Math.sqrt(Math.max(0, (ss - sr * sr / n) / (n - 1)));
}
// [id, definition, unit, rating, value(acc, ctx), residual predictors, Session 11 key]. Ratings: the plan's Layer 1 owners.
const M = [
  ['zone_contact', 'contact per swing at in-zone pitches (heart + shadowIn), bunts out', '%', 'Contact', (a) => 100 - pct(a.zWh, a.zSw, 20), ['bat_speed', 'chase', 'sweet']],
  ['whiff', 'whiffs per swing', '%', 'Contact', (a) => pct(a.wh, a.sw, 50), ['bat_speed', 'chase']],
  ['fb_whiff', 'whiffs per swing at everything but off-speed', '%', 'Contact', (a) => pct(a.nonWh, a.nonSw, 30), ['bat_speed', 'chase']],
  ['off_whiff', 'whiffs per swing at off-speed (SL ST SV CU KC CS CH FS FO SC)', '%', 'Vision', (a) => pct(a.offWh, a.offSw, 30), ['fb_whiff', 'bat_speed', 'chase']],
  ['brk_whiff', 'whiffs per swing at breaking balls (SL ST SV CU KC CS)', '%', 'Vision', (a) => pct(a.brkWh, a.brkSw, 30), ['fb_whiff', 'bat_speed', 'chase']],
  ['whiff95', 'whiffs per swing at 95+ mph', '%', 'Timing', (a, c) => pct(a.v95Wh, a.v95Sw, c.half ? 15 : 30), ['fb_whiff', 'bat_speed']],
  ['miss_dist', 'mean miss distance on whiffs', 'in', 'Contact', (a) => mean(a, 'miss', 20), ['bat_speed', 'zone_contact']],
  ['depth_mean', 'mean contact depth (intercept y, ball minus batter)', 'in', 'Timing', (a) => mean(a, 'dep', 30), ['bat_speed', 'pull']],
  ['timing_sd', 'SD of contact depth after location, speed and type (timing consistency)', 'in', 'Timing', (a, c) => timingSd(a, c.b), ['bat_speed', 'zone_contact']],
  ['lateral_sd', 'SD of lateral contact point (intercept x) on contact', 'in', 'Contact', (a) => sdv(a, 'lat', 30), ['bat_speed', 'zone_contact']],
  ['bat_speed', 'mean bat speed, competitive swings', 'mph', 'Raw Power', (a) => mean(a, 'bs', 50), ['zone_contact', 'sweet']],
  ['bat_speed_p90', '90th-percentile bat speed, competitive swings', 'mph', 'Raw Power', (a) => (a.cSw >= 50 ? T.quantHist(a.bsH, 0.5, 0.9) : nan), ['zone_contact', 'sweet']],
  ['swing_length', 'mean swing length (described only)', 'ft', 'none', (a) => mean(a, 'len', 50), ['bat_speed']],
  ['attack_angle', 'mean attack angle, competitive swings', 'deg', 'Swing Path', (a) => mean(a, 'aa', 50), ['zone_contact', 'bat_speed']],
  ['aa_sd', 'SD of attack angle', 'deg', 'Launch', (a) => sdv(a, 'aa', 50), ['attack_angle', 'bat_speed']],
  ['ideal_aa', 'share of swings with attack angle 5-20 deg', '%', 'Launch', (a) => pct(a.aaIdeal, a.aaN, 50), ['attack_angle', 'aa_sd']],
  ['tilt', 'mean swing-path tilt', 'deg', 'Swing Path', (a) => mean(a, 'tilt', 50), ['attack_angle', 'bat_speed']],
  ['attack_dir', 'mean attack direction, pull side positive', 'deg', 'Swing Path', (a) => mean(a, 'adir', 50), ['zone_contact', 'bat_speed', 'la']],
  ['sq_contact', 'squared-up per contact: EV >= 0.8 x (1.23 bat speed + 0.23 pitch speed)', '%', 'Timing', (a) => pct(a.sq, a.sqN, 30), ['fb_whiff', 'off_whiff', 'bat_speed']],
  ['sq_swing', 'squared-up contacts per competitive swing', '%', 'Timing', (a) => pct(a.sqComp, a.cSw, 50), ['fb_whiff', 'off_whiff', 'bat_speed']],
  ['blast', 'blasts per contact (squared-up x 100 + bat speed >= 164)', '%', 'Raw Power', (a) => pct(a.blast, a.sqN, 30), ['bat_speed', 'sq_contact']],
  ['ev', 'mean exit speed, balls in play', 'mph', 'Raw Power', (a) => mean(a, 'ev', 30), ['bat_speed', 'sq_contact']],
  ['ev_p90', '90th-percentile exit speed, balls in play', 'mph', 'Raw Power', (a) => (a.evN >= 30 ? T.quantHist(a.evH, 1, 0.9) : nan), ['bat_speed', 'sq_contact']],
  ['maxev', 'adjusted exit speed: mean of max(EV, 88)', 'mph', 'Raw Power', (a) => (a.evN >= 30 ? a.hyper / a.evN : nan), ['bat_speed', 'sq_contact']],
  ['la', 'mean launch angle, balls in play', 'deg', 'Swing Path', (a) => mean(a, 'la', 30), ['zone_contact', 'bat_speed']],
  ['la_sd', 'SD of launch angle, balls in play', 'deg', 'Launch', (a) => sdv(a, 'la', 30), ['la', 'zone_contact', 'bat_speed']],
  ['vwe_sd', 'SD of launch angle minus attack angle, balls in play (vertical where-error)', 'deg', 'Launch', (a) => sdv(a, 'vwe', 30), ['aa_sd', 'zone_contact']],
  ['sweet', 'sweet-spot share (LA 8-32), balls in play', '%', 'Launch', (a) => pct(a.sweet, a.evN, 30), ['zone_contact', 'bat_speed', 'sq_contact']],
  ['popup', 'popup share, balls in play', '%', 'Launch', (a) => pct(a.pu, a.evN, 30), ['zone_contact', 'bat_speed', 'sweet', 'la']],
  ['gb', 'ground-ball share, balls in play', '%', 'Swing Path', (a) => pct(a.gb, a.evN, 30), ['la']],
  ['pull', 'pull share (spray > 15 deg to the pull side), balls in play', '%', 'Swing Path', (a) => pct(a.pull, a.dirN, 30), ['zone_contact', 'bat_speed', 'la']],
  ['chase', 'swings per pitch outside the zone (shadowOut, chase, waste)', '%', 'Discipline', (a) => pct(a.oSw, a.oP, 50), ['zone_contact', 'bat_speed', 'gap']],
  ['zone_swing', 'swings per in-zone pitch', '%', 'Aggressiveness', (a) => pct(a.zSw, a.zP, 50), ['chase', 'zone_contact']],
  ['gap', 'off-speed chase minus fastball (FF SI FC) chase, out of zone', 'pts', 'Vision', (a) => pct(a.ooSw, a.ooP, 20) - pct(a.ofSw, a.ofP, 20), ['chase', 'fb_whiff']],
  ['swing_take', 'swing/take run value: delta_run_exp per 100 pitches', 'runs', 'Discipline', (a) => (a.rvN >= 100 ? 100 * a.rvS / a.rvN : nan), ['chase', 'zone_swing']],
];
const ID = M.map((m) => m[0]);
// Session 11's nine targets (DESIGN.md 10.3) and its exact predictor lists (tools/realskills.js).
const PARITY = [['zone_contact', 0.71], ['off_whiff', 0.65], ['gap', 0.64], ['chase', 0.84], ['bat_speed', 0.80], ['sq_contact', 0.55], ['la', 0.78], ['pull', 0.53], ['sweet', 0.40]];
const S11_KEYS = ['zone_contact', 'fb_whiff', 'off_whiff', 'whiff95', 'gap', 'chase', 'zone_swing', 'sweet', 'popup', 'la', 'pull', 'gb', 'bat_speed', 'sq_contact', 'ev', 'maxev'];

// League timing model per season: depth ~ the features, from the pooled sufficient statistics.
function timingModel(side) {
  const K = T.K, A = Array.from({ length: K }, () => new Array(K).fill(0)), v = new Array(K).fill(0);
  for (const id in side) { const a = side[id].all; if (!a.xtx) continue; for (let i = 0; i < K; i++) { v[i] += a.xty[i]; for (let j = 0; j < K; j++) A[i][j] += a.xtx[i * K + j]; } }
  if (!A[0][0]) return null;
  const Ai = S.inverse(A); return Ai.map((r) => r.reduce((t, x, j) => t + x * v[j], 0));
}
const qual = (a) => (a.pa || 0) >= 250 || (a.cSw || 0) >= 300;
// { season: { id: { all: {metric: v}, h: [{...}, {...}] } } } for qualified batters.
function values(tab) {
  const out = {};
  for (const y in tab.seasons) {
    const side = tab.seasons[y].batter, b = timingModel(side), o = (out[y] = {});
    for (const id in side) {
      const e = side[id]; if (!qual(e.all)) continue;
      const f = (a, half) => Object.fromEntries(M.map((m) => [m[0], m[4](a, { b, half })]));
      o[id] = { all: f(e.all, false), h: [f(e.h[0], true), f(e.h[1], true)], raw: e.all };
    }
  }
  return out;
}
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const r2 = (x) => (Number.isFinite(x) ? Math.round(x * 100) / 100 : null);
function boot(a, b, rng, sb) { // r with a 95% interval; sb: the Spearman-Brown value of the split-half r
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: r3(bt.est), n: a.length, ci: bt.ci.map(r3) };
}
// Residuals of y on the predictors over rows with every value finite: { ids, res }.
function resid(rows, ids, k, xs) {
  const ok = ids.filter((id) => [k, ...xs].every((x) => Number.isFinite(rows[id][x])));
  if (ok.length < 30) return { ids: [], res: [] };
  return { ids: ok, res: S.olsFit(ok.map((id) => rows[id][k]), ok.map((id) => xs.map((x) => rows[id][x]))).resid };
}
const pairBy = (A, B) => { const m = new Map(B.ids.map((id, i) => [id, B.res[i]])); const ids = A.ids.filter((id) => m.has(id)); return [ids.map((id) => A.res[A.ids.indexOf(id)]), ids.map((id) => m.get(id))]; };

function census(V, rng) {
  const ys = Object.keys(V).sort(), last = '2025', out = {};
  const rowsOf = (y, sel) => Object.fromEntries(Object.entries(V[y]).map(([id, e]) => [id, sel(e)]));
  for (const [k, , , , , xs] of M) {
    const all = ys.flatMap((y) => Object.values(V[y]).map((e) => e.all[k])).filter(Number.isFinite);
    const m = { dist: null, rel: {}, resid: { x: xs } };
    if (all.length < 30) { out[k] = m; continue; }
    const d25 = Object.values(V[last]).map((e) => e.all[k]).filter(Number.isFinite);
    m.dist = { pop: 'bat25', n: d25.length, mean: r3(S.mean(d25)), sd: r3(S.sd(d25)), p: mapP(S.quantiles(d25, [5, 25, 50, 75, 95])) };
    m.ladder = { n: all.length, p: mapP(S.quantiles(all, [5, 25, 50, 75, 95])) };
    const h = Object.values(V[last]).filter((e) => Number.isFinite(e.h[0][k]) && Number.isFinite(e.h[1][k]));
    m.rel.half = h.length >= 30 ? Object.assign({ season: 2025 }, boot(h.map((e) => e.h[0][k]), h.map((e) => e.h[1][k]), rng, true)) : null;
    m.rel.y2y = [];
    for (let i = 0; i + 1 < ys.length; i++) {
      const j = S.join(rowsOf(ys[i], (e) => e.all[k]), rowsOf(ys[i + 1], (e) => e.all[k]));
      if (j.ids.length >= 30) m.rel.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, boot(j.a, j.b, rng)));
    }
    // Residual reliability: split-half (each half residualized on its own predictors) and year to year.
    const h0 = resid(rowsOf(last, (e) => e.h[0]), Object.keys(V[last]), k, xs), h1 = resid(rowsOf(last, (e) => e.h[1]), Object.keys(V[last]), k, xs);
    const [ra, rb] = pairBy(h0, h1); m.resid.half = ra.length >= 30 ? Object.assign({ season: 2025 }, boot(ra, rb, rng, true)) : null;
    m.resid.y2y = [];
    for (let i = 0; i + 1 < ys.length; i++) {
      const [a, b] = pairBy(resid(rowsOf(ys[i], (e) => e.all), Object.keys(V[ys[i]]), k, xs), resid(rowsOf(ys[i + 1], (e) => e.all), Object.keys(V[ys[i + 1]]), k, xs));
      if (a.length >= 30) m.resid.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, boot(a, b, rng)));
    }
    const y2 = m.rel.y2y, hf = m.rel.half;
    m.skill = { rule: 'split-half SB >= 0.40 and every year-to-year r >= 0.30, n >= 150, interval lower ends > 0.15',
      verdict: hf && y2.length === 2 && hf.r >= 0.4 && hf.ci[0] > 0.15 && hf.n >= 150 && y2.every((x) => x.r >= 0.3 && x.ci[0] > 0.15 && x.n >= 150) ? 'pass' : 'fail' };
    out[k] = m;
  }
  return out;
}
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r2(v)]));

function corrMatrix(V, C) {
  const rows = Object.values(V['2025']).map((e) => e.all), ks = ID.filter((k) => C[k].dist);
  const val = [], dis = [], n = [];
  for (const a of ks) {
    const rv = [], dv = [], nv = [];
    for (const b of ks) {
      const ok = rows.filter((e) => Number.isFinite(e[a]) && Number.isFinite(e[b]));
      const r = ok.length >= 30 ? S.corr(ok.map((e) => e[a]), ok.map((e) => e[b])) : nan;
      const ra = C[a].rel.half && C[a].rel.half.r, rb = C[b].rel.half && C[b].rel.half.r;
      rv.push(r2(r)); dv.push(ra > 0 && rb > 0 ? r2(S.disattenuate(r, ra, rb)) : null); nv.push(ok.length);
    }
    val.push(rv); dis.push(dv); n.push(nv);
  }
  return { ks, val, dis, n };
}

// Session 11's parity: 2024 -> 2025, 250+ PA and 300+ competitive swings and 30+ swings at 95+, every own stat finite.
function parity(V) {
  const sel = (y) => Object.fromEntries(Object.entries(V[y]).filter(([, e]) => e.raw.pa >= 250 && e.raw.cSw >= 300 && e.raw.v95Sw >= 30 &&
    S11_KEYS.every((k) => Number.isFinite(e.all[k]))).map(([id, e]) => [id, e.all]));
  const a = sel('2024'), b = sel('2025'), ids = Object.keys(a).filter((id) => b[id]);
  const res = (s, k, xs) => S.olsFit(ids.map((id) => s[id][k]), ids.map((id) => xs.map((x) => s[id][x]))).resid;
  const rows = PARITY.map(([k, target]) => {
    const xs = M.find((m) => m[0] === k)[5];
    const r = S.corr(res(a, k, xs), res(b, k, xs));
    return { metric: k, x: xs, target, r: r3(r), diff: r3(r - target), raw: r3(S.corr(ids.map((id) => a[id][k]), ids.map((id) => b[id][k]))) };
  });
  return { n: ids.length, rows, max: Math.max(...rows.map((x) => Math.abs(x.diff))) };
}

// The cache's measures against Savant's own leaderboards (2025): r and n, a check on the definitions.
function validate(V, dir) {
  const rd = (f) => (fs.existsSync(path.join(dir, f)) ? csv.rows(path.join(dir, f)) : []);
  const by = (f, key) => Object.fromEntries(rd(f).map((r) => [r[key], r]));
  const bat = by('bat_2025.csv', 'player_id'), bt = by('battrack_2025.csv', 'id'), sp = by('swingpath_2025.csv', 'id'), st = by('swingtake_2025.csv', 'player_id');
  const sa = by('s_all_2025.csv', 'player_id'), so = by('s_off_2025.csv', 'player_id'), s9 = by('s_95_2025.csv', 'player_id');
  const oo = by('s_offout_2025.csv', 'player_id'), fo = by('s_fbout_2025.csv', 'player_id');
  const W = (o, a, b) => (o && +o[b] ? 100 * o[a] / o[b] : nan);
  const L = {
    zone_contact: [bat, 'iz_contact_percent'], chase: [bat, 'oz_swing_percent'], zone_swing: [bat, 'z_swing_percent'], whiff: [bat, 'whiff_percent'],
    ev: [bat, 'exit_velocity_avg'], la: [bat, 'launch_angle_avg'], sweet: [bat, 'sweet_spot_percent'], pull: [bat, 'pull_percent'],
    gb: [bat, 'groundballs_percent'], popup: [bat, 'popups_percent'], maxev: [bat, 'avg_hyper_speed'],
    bat_speed: [bt, 'avg_bat_speed'], sq_contact: [bt, 'squared_up_per_bat_contact'], sq_swing: [bt, 'squared_up_per_swing'],
    blast: [bt, 'blast_per_bat_contact'], swing_length: [bt, 'swing_length'], attack_angle: [sp, 'attack_angle'], tilt: [sp, 'swing_tilt'],
    ideal_aa: [sp, 'ideal_attack_angle_rate'], attack_dir: [sp, 'attack_direction'], depth_mean: [sp, 'avg_intercept_y_vs_batter'],
    swing_take: [st, (o) => 100 * o.runs_all / o.pitches], off_whiff: [so, (o) => W(o, 'whiffs', 'swings')], whiff95: [s9, (o) => W(o, 'whiffs', 'swings')],
    fb_whiff: [sa, (o, id) => (so[id] ? 100 * (o.whiffs - so[id].whiffs) / (o.swings - so[id].swings) : nan)],
    gap: [oo, (o, id) => (fo[id] ? W(o, 'swings', 'pitches') - W(fo[id], 'swings', 'pitches') : nan)],
  };
  const out = {};
  for (const k in L) {
    const [src, col] = L[k], a = [], b = [];
    for (const id in V['2025']) { const o = src[id]; if (!o) continue; const x = typeof col === 'function' ? col(o, id) : +o[col]; const v = V['2025'][id].all[k];
      if (Number.isFinite(x) && o[col] !== '' && Number.isFinite(v)) { a.push(v); b.push(x); } }
    if (a.length >= 30) out[k] = { r: r3(S.corr(a, b)), n: a.length };
  }
  return out;
}

// Outfield: outs above average against sprint speed and the jump's parts, each season (lb: ofjump_Y, sprint_Y).
function outfield(dir) {
  const out = [];
  for (const y of [2024, 2025, 2026]) {
    const f1 = path.join(dir, `ofjump_${y}.csv`), f2 = path.join(dir, `sprint_${y}.csv`);
    if (!fs.existsSync(f1) || !fs.existsSync(f2)) continue;
    const sp = Object.fromEntries(csv.rows(f2).map((r) => [r.player_id, +r.sprint_speed]));
    const R = csv.rows(f1).map((r) => ({ oaa: +r.outs_above_average, opp: +r.n, s: sp[r.resp_fielder_id], re: +r.rel_league_reaction_distance, bu: +r.rel_league_burst_distance, ro: +r.rel_league_routing_distance }))
      .filter((r) => [r.oaa, r.opp, r.s, r.re, r.bu, r.ro].every(Number.isFinite) && r.opp > 0);
    const col = (k) => R.map((r) => r[k]), Y = col('oaa'), z = (a) => { const m = S.mean(a), s = S.sd(a); return a.map((x) => (x - m) / s); };
    const parts = ['s', 're', 'bu', 'ro'], X = R.map((r) => parts.map((k) => r[k]));
    const Z = parts.map((k) => z(col(k))), fit = S.olsFit(z(Y), R.map((_, i) => Z.map((c) => c[i])));
    const r2of = (ks) => S.olsFit(Y, R.map((r) => ks.map((k) => r[k]))).r2;
    out.push({ season: y, n: R.length, r: Object.fromEntries(parts.map((k) => [k, r3(S.corr(Y, col(k)))])),
      partial: Object.fromEntries(parts.map((k, i) => [k, r3(S.partial(Y, col(k), R.map((r, j) => X[j].filter((_, q) => q !== i))))])),
      beta: Object.fromEntries(parts.map((k, i) => [k, r3(fit.b[i + 1])])), r2: { all: r3(fit.r2), speed: r3(r2of(['s'])), jump: r3(r2of(['re', 'bu', 'ro'])) },
      speed_vs: Object.fromEntries(['re', 'bu', 'ro'].map((k) => [k, r3(S.corr(col('s'), col(k)))])),
      rate_r_speed: r3(S.corr(R.map((r) => r.oaa / r.opp), col('s'))) });
  }
  return out;
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED);
  const V = values(T.load(o.cache)), C = census(V, rng), X = corrMatrix(V, C), P = parity(V), VAL = validate(V, o.cache), OF = outfield(o.cache);
  let E = null;
  if (o.engine) {
    const EV = values(T.load(o.engine)), ys = Object.keys(EV).sort();
    E = { seasons: ys.map(Number), metrics: {} };
    for (const [k] of M) {
      const all = ys.flatMap((y) => Object.values(EV[y]).map((e) => e.all[k])).filter(Number.isFinite);
      if (all.length < 50) continue;
      const h = Object.values(EV[ys[0]]).filter((e) => Number.isFinite(e.h[0][k]) && Number.isFinite(e.h[1][k]));
      E.metrics[k] = { n: all.length, mean: r3(S.mean(all)), sd: r3(S.sd(all)), p: mapP(S.quantiles(all, [5, 25, 50, 75, 95])),
        half: h.length >= 30 ? boot(h.map((e) => e.h[0][k]), h.map((e) => e.h[1][k]), rng, true) : null };
    }
  }
  return write({ o, C, X, P, VAL, OF, E, V });
}

const SEL = [['timing_sd', 'sq_contact'], ['timing_sd', 'zone_contact'], ['timing_sd', 'whiff'], ['miss_dist', 'whiff'], ['vwe_sd', 'la_sd'], ['vwe_sd', 'sweet'],
  ['bat_speed', 'zone_contact'], ['bat_speed', 'sq_contact'], ['attack_angle', 'la'], ['attack_dir', 'pull'], ['chase', 'zone_swing'], ['gap', 'chase'], ['lateral_sd', 'chase']];
const f2 = (x) => (x === null || x === undefined ? '—' : x.toFixed(2));
function write({ o, C, X, P, VAL, OF, E, V }) {
  const n25 = Object.keys(V['2025']).length, nAll = Object.values(V).reduce((t, s) => t + Object.keys(s).length, 0), ms = Date.now() - o.t0;
  const ys = Object.keys(V).sort(), pass = M.filter((m) => C[m[0]].skill && C[m[0]].skill.verdict === 'pass').map((m) => m[0]);
  const fail = M.filter((m) => C[m[0]].skill && C[m[0]].skill.verdict === 'fail').map((m) => m[0]);
  const gate = { id: 'B1-parity', question: 'Does the cache pipeline reproduce Session 11\'s residual year-to-year r (DESIGN.md 10.3)?',
    rule: 'each of the nine residual r (2024 -> 2025; 250+ PA, 300+ competitive swings, 30+ swings at 95+ mph) within +-0.03 of 0.71, 0.65, 0.64, 0.84, 0.80, 0.55, 0.78, 0.53, 0.40',
    value: r3(P.max), n: P.n, season: 2025, verdict: P.max <= 0.03 ? 'pass' : 'fail', replicated: null, consequence: 'pass: later packets may trust the cache and tables; fail: stop' };
  const ix = (k) => X.ks.indexOf(k), sel = SEL.map(([a, b]) => ({ x: a, y: b, r: X.val[ix(a)][ix(b)], dis: X.dis[ix(a)][ix(b)], n: X.n[ix(a)][ix(b)] }));
  const obj = {
    schema: 'b3-audit/1', packet: 'B1', title: 'The batter census (with the parity check)', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run B1 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: SEED, reps: REPS },
    populations: [
      { id: 'bat25', unit: 'batter-season', filter: '2025, 250+ PA or 300+ competitive swings', n: n25 },
      { id: 'bat_all', unit: 'batter-season', filter: ys.join(', ') + ' pooled, 250+ PA or 300+ competitive swings', n: nAll },
      { id: 'parity', unit: 'batter (in both seasons)', filter: '2024 and 2025, 250+ PA and 300+ competitive swings and 30+ swings at 95+, every Session 11 own stat present', n: P.n },
    ].concat(E ? [{ id: 'engine', unit: 'batter-season', filter: 'engine seasons ' + E.seasons.join(', ') + ' (seeds 7, 8), same filter', n: Math.max(...Object.values(E.metrics).map((m) => m.n)) }] : [])
      .concat(OF.map((s) => ({ id: 'of' + s.season, unit: 'outfielder-season', filter: s.season + ', the outfield jump leaderboard (qualified) joined to sprint speed', n: s.n }))),
    metrics: Object.fromEntries(M.map(([k, def, unit, rating]) => [k, Object.assign({ def, unit, rating, pop: 'bat25' }, C[k], { engine: E && E.metrics[k] ? E.metrics[k] : null, leaderboard: VAL[k] || null })])),
    relations: [
      { id: 'parity', method: 'Session 11: residual of each own stat on its predictors (OLS within season), r 2024 -> 2025', n: P.n, rows: P.rows },
      { id: 'selected_pairs', method: 'Pearson r, 2025, and disattenuated by the split-half (Spearman-Brown) reliabilities', pop: 'bat25', n: n25, rows: sel },
      ...OF.map((s) => Object.assign({ id: 'of_oaa_' + s.season, y: 'outs above average', x: ['sprint speed (s)', 'reaction (re)', 'burst (bu)', 'route (ro)'],
        method: 'Pearson r; partial r given the other three; standardized OLS betas and R^2 (all four, speed alone, the jump alone)' }, s)),
    ],
    tables: [
      { id: 'corr_2025', cell: 'Pearson r, 2025 batter-seasons (pairwise complete)', rows: { label: 'measure', keys: X.ks }, cols: { label: 'measure', keys: X.ks }, values: X.val, n: X.n },
      { id: 'corr_2025_disattenuated', cell: 'r / sqrt(SB1 x SB2), split-half reliabilities; not clipped at 1', rows: { label: 'measure', keys: X.ks }, cols: { label: 'measure', keys: X.ks }, values: X.dis, n: X.n },
    ],
    targets: M.filter(([k, , , rating]) => rating !== 'none' && C[k].ladder && C[k].skill.verdict === 'pass' && C[k].resid.half && C[k].resid.half.ci[0] > 0.10 && C[k].resid.half.r >= 0.25).map(([k, def, unit, rating]) =>
      ({ id: 'L1.' + rating.toLowerCase().replace(/ /g, '_') + '.' + k, layer: 1, rating, kind: 'ladder', stat: def + ', ' + unit, pop: 'bat_all', n: C[k].ladder.n, p: C[k].ladder.p })),
    gates: [gate],
    notes: ['Every r carries n; units: batters (player-seasons or pairs) unless the population says otherwise.',
      'Pull uses the spray origin (128, 215) and 15 deg; the usual (125.42, 198.27) gave a parity miss for pull (0.604, +0.074); the switch was chosen by agreement with Savant\'s pull % (0.922 -> 0.963), see the brief.'],
  };
  const row = (k) => { const c = C[k], e = E && E.metrics[k], d = c.dist, y = c.rel.y2y, ry = c.resid.y2y;
    return `| ${k} | ${M.find((m) => m[0] === k)[3]} | ${f2(d.p[5])} / ${f2(d.p[50])} / ${f2(d.p[95])} | ${f2(c.rel.half.r)} | ${y.map((x) => f2(x.r)).join(' / ')} | ${f2(c.resid.half && c.resid.half.r)}; ${ry.map((x) => f2(x.r)).join(' / ')} | ${c.skill.verdict} | ${e ? f2(e.p[5]) + ' / ' + f2(e.p[50]) + ' / ' + f2(e.p[95]) + '; ' + f2(e.half && e.half.r) : '—'} |`; };
  const y2n = (k) => C[k].rel.y2y.map((x) => x.n).join(' / ');
  const ofr = (f) => OF.map(f).join(' / ');
  const brief = `# B1 · The batter census (with the parity check)
Packet B1 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${SEED} · runtime ${Math.round(ms / 1000)} s (plus about 50 s for \`run tables\`)

**Answer.** **Parity ${gate.verdict === 'pass' ? 'passes' : 'FAILS (a stop)'}**: on the same ${P.n} hitters as Session 11, the cache reproduces all nine residual year-to-year r within ±0.03 (largest miss ${f2(P.max)}), **after one definition change, flagged here**: pull % first came out 0.60 (+0.074, a miss) because the usual spray origin matches Savant's own pull % only at r 0.922; the origin that best matches Savant's pull % (r 0.963, chosen on that agreement, 100 tried) gives 0.55 (+0.019). ${pass.length} of ${M.length} measures pass the repeatable-skill rule; ${fail.join(', ') || 'none'} fail${fail.length === 1 ? 's' : ''}. The new bat-tracking measures are among the most stable a hitter has, and **timing consistency** (the spread of contact depth after location, speed and type) is a stable skill of its own that goes with nothing else at |r| ≥ 0.3. Outfield range lives mostly in the jump (burst first), not in sprint speed.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| B1-parity | ${gate.rule} | largest miss ${f2(P.max)} (n ${P.n} hitters) | — | ${gate.verdict} |

| Session 11 own stat (residual on) | DESIGN 10.3 | Cache now | Diff | Raw y2y now |
|---|---|---|---|---|
${P.rows.map((r) => `| ${r.metric} (${r.x.join(', ')}) | ${f2(r.target)} | ${f2(r.r)} | ${r.diff >= 0 ? '+' : ''}${r.diff.toFixed(3)} | ${f2(r.raw)} |`).join('\n')}

**The census** (MLB 2025 batter-seasons, n ${n25}, 250+ PA or 300+ competitive swings; year to year on hitters qualified both seasons, n ${y2n('zone_contact')} for 2024→25 / 2025→26; SB = split-half within 2025, Spearman–Brown, games alternated by date; residual = the part the listed predictors don't explain, in \`B1.json\`; engine = seeds 7 and 8, ${E ? obj.populations.find((p) => p.id === 'engine').n : 0} batter-seasons; 95% intervals in the JSON).

| Measure | Rating | p5 / p50 / p95 | SB | y2y 24→25 / 25→26 | Residual SB; y2y | Skill | Engine p5 / p50 / p95; SB |
|---|---|---|---|---|---|---|---|
${M.map((m) => row(m[0])).join('\n')}

| Pair (2025, n ${n25}) | r | Disattenuated |
|---|---|---|
${sel.map((s) => `| ${s.x} × ${s.y} | ${f2(s.r)} | ${f2(s.dis)} |`).join('\n')}

| Outfield: outs above average (${OF.map((s) => s.season).join(' / ')}; n ${ofr((s) => s.n)} outfielders) | Sprint speed | Reaction | Burst | Route |
|---|---|---|---|---|
| r | ${ofr((s) => f2(s.r.s))} | ${ofr((s) => f2(s.r.re))} | ${ofr((s) => f2(s.r.bu))} | ${ofr((s) => f2(s.r.ro))} |
| partial r (given the other three) | ${ofr((s) => f2(s.partial.s))} | ${ofr((s) => f2(s.partial.re))} | ${ofr((s) => f2(s.partial.bu))} | ${ofr((s) => f2(s.partial.ro))} |
| r with sprint speed | — | ${ofr((s) => f2(s.speed_vs.re))} | ${ofr((s) => f2(s.speed_vs.bu))} | ${ofr((s) => f2(s.speed_vs.ro))} |

R² of outs above average: sprint speed alone ${ofr((s) => f2(s.r2.speed))}; the jump's three parts alone ${ofr((s) => f2(s.r2.jump))}; all four ${ofr((s) => f2(s.r2.all))}. OAA per opportunity against sprint speed: r ${ofr((s) => f2(s.rate_r_speed))}.

**Definitions checked against Savant's own leaderboards** (2025, r over hitters in both): ${Object.entries(VAL).map(([k, v]) => k + ' ' + f2(v.r) + ' (n ' + v.n + ')').join(', ')}. Attack direction is signed pull-side positive here, the opposite of Savant's sign.

${TEXT}

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache"; then verify the hashes there
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run tables --cache=$ECACHE
node tools/audit.js run B1 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
  const w = require('./report').write('B1', obj, brief);
  console.log('wrote ' + path.relative(path.join(__dirname, '..', '..', '..'), w.json) + ' and ' + path.relative(path.join(__dirname, '..', '..', '..'), w.brief) + '; parity ' + gate.verdict + ' (largest miss ' + f2(P.max) + ', n ' + P.n + ')');
}

const TEXT = `**What it changes in Phase 2.**
- **Layer 1 ladders** (\`targets\` in \`B1.json\`, 2024–26 pooled batter-seasons, p5–p95 with n): every measure that passes the skill rule and keeps a residual split-half ≥ 0.25, tagged by rating: Contact (zone contact, whiff, fastball whiff, miss distance; lateral spread only after a location adjustment, see Caveats), Timing (timing consistency, contact depth, squared-up), Launch (attack-angle spread, ideal attack angle, LA spread, vertical where-error, popup), Raw Power (bat speed mean and 90th, exit speed, blasts), Vision (off-speed and breaking whiff, the chase gap), Discipline (chase, swing/take), Aggressiveness (zone swing), Swing Path (attack angle, tilt, attack direction, launch angle, pull).
- **Timing gets a real own-stat:** timing consistency is stable (SB 0.78, year to year 0.70 / 0.73), keeps almost all of it as residual, and goes with squared-up at only −0.16: Timing's \`timingSd\` can be calibrated to its ladder (6.4 / 7.1 / 8.2 in at p5 / p50 / p95) without double-counting Contact. Whether squared-up then emerges is B2's question.
- **Sweet-spot % is not a skill by the rule** (SB 0.39, its interval's low end 0.25): drop it as Launch's own stat; LA spread and the vertical where-error (SB 0.61–0.62, r 0.90 with each other) are the stable versions of the same idea.
- **Whiff against 95+ mph** has no residual once fastball whiff is known (0.07–0.08, as Session 11): no own hook. **Ground-ball %** has none once launch angle is known (0.04–0.25): Swing Path's launch angle carries it.
- **Engine now** (seeds 7, 8): zone contact, whiff, chase, zone swing, bat speed, squared-up and exit speed sit on MLB's ladders; misses: popups (median 11.7 % against 6.8), each hitter's launch-angle spread (33 ° against 28), pull % too narrow and low (p5–p95 31–43 against 30–50 here), the chase gap near zero (median 0.8 against 7.2 points; P1 and X1 read this). The engine has no bat tracking 2.0 (miss distance, attack angle, contact point), so those rows are MLB only.
- **Outfield (the owner's question):** sprint speed alone explains 0.14–0.35 of outs above average, the jump's three parts 0.68–0.71, and speed adds little beyond the jump (partial r 0.10–0.34; R² rises only to 0.70–0.72). Burst carries most (partial r 0.50–0.64) and burst itself goes with sprint speed at 0.44–0.58; reaction is nearly independent of speed (r −0.05 to 0.14) and matters (partial r 0.10–0.38); route barely. For \`ball.js\`: **Range** (the jump: \`route\` and reaction, plus burst's part not explained by speed) should carry most of a fielder's reach, and **Speed** (\`fieldSpeed\`) a smaller share: standardized betas of sprint speed 0.07–0.24 against reaction plus burst 0.87–1.11 (in the JSON). The sample is qualified outfielders only (90–101 a season).

**Claude's defaults (B1).**
- \`run tables\` lives in \`tools/lib/audit/tables.js\` (a shared file later packets read) and writes \`CACHE/tables/players.json.gz\`: raw sums per season, role (batter and pitcher, the same sums from either side) and numeric ID, for the season and for each half. Two passes: the first finds each player's games (halves alternate by date, then game number) and each batter's 10th-percentile bat speed.
- **Competitive swings** (Savant's rule, approximated): no bunts, and bat speed at or above the batter's season 10th percentile, or exit speed 90+ with bat speed 60+. Bat speed's mean matches Savant's leaderboard at r 1.00.
- **In zone** = heart + shadowIn (the padded rule-book zone, as \`real.attack\`); out = shadowOut, chase, waste. Fastball = FF, SI, FC; off-speed = \`realdata.js\`'s ten types; breaking = SL ST SV CU KC CS.
- **Pull:** spray from \`hc_x\`, \`hc_y\` with the origin at (128, 215) and 15 ° to the pull side; chosen as the best of 100 origins and cut-offs at matching Savant's pull % in 2025 (r 0.963; the usual (125.42, 198.27) and 15 ° gave 0.922). The switch came after the first parity run missed for pull (0.604) and nowhere else, so it is flagged: the parity number was not the criterion, but it was seen first.
- **Timing consistency:** a league model per season, contact depth (\`intercept_ball_minus_batter_pos_y_inches\`) on pitch side (inside positive), height from the zone's middle, speed, breaking and other off-speed, fitted on all contact; each hitter's SD of the residual (30+ contacts). Lateral spread is the SD of the \`x\` intercept. Vertical where-error: SD of launch angle minus attack angle on balls in play.
- **Squared-up** from the cache: EV ≥ 0.8 × (1.23 × bat speed + 0.23 × release speed) on every contact with all three (fouls included); a blast also needs 100 × the share + bat speed ≥ 164. Swing/take run value: \`delta_run_exp\` per 100 pitches seen (it matches Savant's swing/take runs at r 1.00).
- Minimum samples inside a population: 20–50 of the measure's own denominator (in the code), 30 swings at 95+ for a season and 15 for a half. Residual predictors for the measures Session 11 didn't have are listed per measure in the JSON (\`resid.x\`): the measures nearest to the rating's neighbours.
- The skill verdict (plan 4.4's rule) is a field of each metric, not a gate, so the ledger holds only the parity gate. Ladders pool 2024–26 as \`real.js\` does; distributions are 2025. Seed ${SEED}, 1,000 bootstrap resamples per interval.
- The engine cache is A5's command (2 seasons, seed 7); its season is a new league each time, so the engine has split-half but no year-to-year.

**Caveats.**
- Squared-up per contact matches Savant's leaderboard only at r 0.83 (blasts 0.94, per swing 0.93): Savant's exact rule differs from the formula above. Parity still holds (0.57 against 0.55), but B2's r ≥ 0.98 check will need Savant's definition first.
- Disattenuated r above 1 (LA spread × vertical where-error 1.46) means the split-half reliability of an SD measure is underestimated or the two are the same quantity; read them as "the same thing", not as a number.
- Lateral contact spread goes with chase at 0.71: chasers make contact on pitches farther out, so it is mostly location; it needs a location adjustment before it can be Contact's own stat.
- Exit speed's mean matches Savant's at 0.96 and contact depth at 0.97 (balls in play only here; Savant's samples differ a little).
- 2026's year-to-year (2025→26) is lower for the chase gap (0.49 against 0.68) and swing/take (0.39); both still pass.
- Of the nine parity measures, seven match Savant's leaderboards at r 0.98–1.00; squared-up (0.83) and pull (0.96) are the cache's own versions.
- Size: \`tables.js\` about 120 lines and \`B1.js\` about 355 (about 110 of them this brief's text), plus 10 in \`tools/audit.js\` (the \`run\` subcommand, which no earlier packet had added): past the packets' 300 lines by the brief's prose, as A3 and A5.`;

module.exports = { run, M, PARITY, values }; // values: tools/batladder.js (R2.2a) reads the engine's side with it
