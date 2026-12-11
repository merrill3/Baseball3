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
  if (o.dry) { console.log(JSON.stringify({ P, VAL, OF }, null, 1)); for (const k of ID) { const c = C[k]; console.log(k.padEnd(14), c.dist && c.dist.n, c.dist && JSON.stringify(c.dist.p), 'SB', c.rel.half && c.rel.half.r, 'y2y', (c.rel.y2y || []).map((x) => x.r).join('/'), 'res', c.resid.half && c.resid.half.r, (c.resid.y2y || []).map((x) => x.r).join('/'), c.skill && c.skill.verdict, 'eng', E && E.metrics[k] ? JSON.stringify(E.metrics[k].p) + ' SB ' + (E.metrics[k].half && E.metrics[k].half.r) : '-'); } return; }
  return require('./B1-report').write({ o, M, C, X, P, VAL, OF, E, V, SEED, REPS, manifest: cache.manifestHash(o.cache), emanifest: o.engine ? cache.manifestHash(o.engine) : null });
}

module.exports = { run, M, PARITY };
