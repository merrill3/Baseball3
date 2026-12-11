// Packet X4: the value ladder and the synergy pairs (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4, 9).
// node tools/audit.js run X4 --cache=CACHE   (run tables first). Reads CACHE/tables/players.json.gz (tables.js), streams the cache once
// through X2.gather and scores every pitch with X2's saved model (Stuff, Location), and reads the lb leaderboards (sprint, brv baserunning,
// oaa, frame) and the MLB Stats API birth dates in CACHE. Writes tools/lib/audit/out/X4.json and docs/overhaul/briefs/X4.md (X4brief.js).
// Nameless: coefficients, intervals and counts only.
//
// THE RULES (Claude's defaults, fixed and committed before any number below was computed):
// Skills as Phase 2 defines them (Deception retired; squaring up under Contact; pitchers' Stuff and Location from X2), each standardized
// within its season over the qualified population. Batters (B1's filter, 250+ PA or 300+ competitive swings, in both seasons):
//   Contact = zone contact % and squared-up per contact (two hooks), Raw Power = bat speed, Timing = -timing SD, Launch = -vertical
//   where-error SD, Swing Path = mean launch angle, Discipline = -chase %, Vision = -(off-speed minus fastball chase), Aggressiveness =
//   zone swing %, Speed = sprint speed, Baserunning = Savant's runner runs per 600 PA (beyond Speed, which is in the same model).
//   Outcome: next season's batting run value (sum of delta_run_exp) plus runner runs, per 600 PA.
// Pitchers (250+ batters faced in both seasons; P1's filter): Velocity = mean fastball (FF SI FC) speed, Extension = mean fastball
//   extension, Movement = X2 Stuff per 100 pitches with Velocity and Extension partialled out within season (so Velocity's coefficient is its
//   whole worth), Command = X2 Location per 100 pitches. Outcome: next season's -delta_run_exp per batter faced x 38.4 (runs per 9 innings).
// Units: runs per SD; runs a team-game per +10 points = runs per PA (or BF) per SD x 38.4 x 10 / 12.2 (a whole lineup or staff).
// Discovery "2025" = skills 2024 -> outcome 2025; confirmation "2026" = skills 2025 -> outcome 2026; "pooled" = both (bootstrap clustered by ID).
//
// G-SYN, per pair (plan 4.4's "a real interaction", in regression form: lift at +1 SD both = 1 + share, share = b_ab / (b_a + b_b)):
//   the ladder model plus the pair's product z_a x z_b (and the partner's main effect when it is not already in the ladder). PASS (keep,
//   resize to MLB's share): in 2025 the product's 95% interval excludes 0, share >= 0.10 (so |lift - 1| >= 0.05 too), and 2026's product
//   has the same sign. FAIL (retire): anything else, including a real but negative interaction (an anti-synergy: flagged). INCONCLUSIVE: only
//   the n floor (150 in each season pair) fails, or the product is real but b_a + b_b's interval holds 0 (share undefined).
//   Pairs (B3.tune.RATE.synergy): contact x rawPower (zone contact x bat speed); recognition x discipline (Vision x Discipline); velocity x
//   putAway (fastball speed x the best secondary's whiff per swing: the non-fastball type with 100+ pitches and 40+ swings with the highest
//   whiffs per swing); velocity x command (Velocity x Location); speed x baserunning (outcome: next season's runner runs per 600 PA only).
//   Beside the engine's 25 % at 80 and 80 (+1.64 SD): MLB's share at +1.64 SD both = 1.64 x share (the product grows as z^2, mains as z).
// The tiers (a proposal for the value floor; the floor is the owner's call): runs a team-game per +10 points, pooled point estimate:
//   A >= 0.30, B 0.15-0.30, C 0.05-0.15, D < 0.05 (below the floor without help from elsewhere).
// X4-SWPATH (the owner's Swing Path check; not a ledger gate): hitters qualified in both seasons, delta = t+1 minus t: delta batting run
//   value per 600 PA ~ delta mean attack angle + delta mean bat speed (competitive swings), each regressor's season-mean noise removed
//   (classical errors-in-variables: noise variance from the two halves, (m0 - m1)^2 / 4, averaged); beside the cross-section on the same
//   hitters in season t (run value per 600 PA ~ attack angle + bat speed). Ratio = within / cross per degree, cluster bootstrap by hitter,
//   both season pairs pooled. Verdict: "matches" if the ratio's 95% interval holds 1 and its lower end >= 0.5; "smaller" if its upper end < 1;
//   "larger" if its lower end > 1; "inconclusive" otherwise or if n < 150 pairs. Launch angle in place of attack angle beside it (secondary:
//   its noise is shared with the run value, so the within slope is biased up). Implied size = B4's +3.8 runs per 600 PA per SD x ratio.
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const S = require('../stats');
const csv = require('../csv');
const T = require('./tables');
const B1 = require('./B1');
const X = require('./X2');
const report = require('./report');
const cache = require('./cache');

const SEED = 20261215, REPS = 1000, SD_PTS = 12.2, PER_GAME = 38.4, PER10 = 10 / SD_PTS, NMIN = 150, B4_SWPATH = 3.8;
const TIERS = [['A', 0.30], ['B', 0.15], ['C', 0.05], ['D', -Infinity]];
const fin = Number.isFinite, nan = NaN;
const BAT = [['contact_zone', 'Contact (zone contact %)'], ['contact_sq', 'Contact (squared-up per contact)'], ['raw_power', 'Raw Power (bat speed)'],
  ['timing', 'Timing (-timing SD)'], ['launch', 'Launch (-vertical where-error SD)'], ['swing_path', 'Swing Path (mean launch angle)'], ['discipline', 'Discipline (-chase %)'],
  ['vision', 'Vision (-(off-speed minus fastball chase))'], ['aggressiveness', 'Aggressiveness (zone swing %)'], ['speed', 'Speed (sprint speed)'], ['baserunning', 'Baserunning (runner runs per 600 PA, beyond Speed)']];
const PIT = [['velocity', 'Velocity (fastball mph)'], ['extension', 'Extension (fastball ft)'], ['movement', 'Movement (X2 Stuff beyond Velocity and Extension)'], ['command', 'Command (X2 Location)']];
const PAIRS = [['contact_power', 'Contact x Raw Power', 'bat', 'contact_zone', 'raw_power', 'y'], ['recognition_discipline', 'Recognition x Discipline', 'bat', 'vision', 'discipline', 'y'],
  ['velocity_putaway', 'Velocity x put-away pitch', 'pit', 'velocity', 'put_away', 'y'], ['velocity_command', 'Velocity x Command', 'pit', 'velocity', 'command', 'y'],
  ['speed_baserunning', 'Speed x Baserunning', 'bat', 'speed', 'baserunning', 'yb']];
const ENGINE_SHARE = { contact_power: 0.24, recognition_discipline: 0.25, velocity_putaway: 0.12, velocity_command: 0.24, speed_baserunning: 0.25 }; // DESIGN.md 10.4 / 7

// ---- per-season values ----
function timingModel(side) { // B1's league timing model (depth on location, speed and type), from the tables' sufficient statistics
  const K = T.K, A = Array.from({ length: K }, () => new Array(K).fill(0)), v = new Array(K).fill(0);
  for (const id in side) { const a = side[id].all; if (!a.xtx) continue; for (let i = 0; i < K; i++) { v[i] += a.xty[i]; for (let j = 0; j < K; j++) A[i][j] += a.xtx[i * K + j]; } }
  const Ai = S.inverse(A); return Ai.map((r) => r.reduce((t, x, j) => t + x * v[j], 0));
}
const lbMap = (dir, f, key, fn) => { const p = path.join(dir, f); return fs.existsSync(p) ? new Map(csv.rows(p).map((r) => [String(r[key]), fn(r)])) : new Map(); };
const hm = (h, k, min) => ((h[k + 'N'] || 0) >= min ? h[k + 'S'] / h[k + 'N'] : nan);
function batters(tab, dir, minPA) { // minPA (H1's selection check): plain PA floor in place of B1's filter
  const M = Object.fromEntries(B1.M.map((m) => [m[0], m[4]])), out = {};
  for (const y of Object.keys(tab.seasons)) {
    const side = tab.seasons[y].batter, b = timingModel(side), o = (out[y] = {});
    const sp = lbMap(dir, `sprint_${y}.csv`, 'player_id', (r) => +r.sprint_speed), br = lbMap(dir, `brv_${y}.csv`, 'player_id', (r) => +r.runner_runs_tot);
    for (const id in side) {
      const e = side[id], a = e.all; if (minPA ? !((a.pa || 0) >= minPA) : !((a.pa || 0) >= 250 || (a.cSw || 0) >= 300) || !(a.pa >= 100)) continue;
      const g = (k) => M[k](a, { b, half: false }), runs = br.has(id) ? br.get(id) : 0; // not on the board: no runner runs (Claude's default)
      o[id] = { contact_zone: g('zone_contact'), contact_sq: g('sq_contact'), raw_power: g('bat_speed'), timing: -g('timing_sd'), launch: -g('vwe_sd'), swing_path: g('la'),
        discipline: -g('chase'), vision: -g('gap'), aggressiveness: g('zone_swing'), speed: sp.has(id) ? sp.get(id) : nan, baserunning: 600 * runs / a.pa,
        rv600: 600 * (a.rvS || 0) / a.pa, y: 600 * ((a.rvS || 0) + runs) / a.pa, yb: 600 * runs / a.pa, aa: g('attack_angle'), la: g('la'), bs: g('bat_speed'),
        h: e.h.map((h) => ({ aa: hm(h, 'aa', 25), la: hm(h, 'la', 15), bs: hm(h, 'bs', 25) })) };
    }
  }
  return out;
}
// Pitchers: one cache pass (X2.gather), each pitch scored with X2's saved model; fastball speed and extension; the best secondary's whiffs.
let GD = null; // X2.gather's result, kept for a second call (H1's selection check)
async function pitchers(tab, dir, say, minBF) {
  const M = JSON.parse(fs.readFileSync(path.join(report.OUT, 'X2-model.json'), 'utf8')).model, D = GD || (GD = await X.gather(dir, say)), NB = X.NB;
  const acc = D.P.map(() => ({ n: 0, st: 0, lo: 0, fv: 0, fn: 0, fe: 0, fen: 0, t: {} })), f = new Float64Array(NB);
  for (let i = 0; i < D.n; i++) {
    const g = D.G[i], ti = g >> 1, a = acc[D.PS[i]]; for (let j = 0; j < NB; j++) f[j] = D.F[i * NB + j];
    const s = X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]); a.n++; a.st += 100 * s.stuff; a.lo += 100 * s.location;
    if (ti <= 2) { a.fv += f[0]; a.fn++; if (fin(f[3])) { a.fe += f[3]; a.fen++; } } else {
      const q = (a.t[ti] = a.t[ti] || [0, 0, 0]), oc = D.OC[i]; q[0]++; if (oc === 2 || oc === 3 || oc === 5) q[1]++; if (oc === 2) q[2]++;
    }
  }
  const out = {};
  for (const [key, k] of D.psKeys) {
    const [y, id] = key.split(':'), side = tab.seasons[y] && tab.seasons[y].pitcher, e = side && side[id], a = acc[k];
    if (!e || !((e.all.pa || 0) >= (minBF || 250)) || a.fn < 100) continue;
    let pw = nan; for (const ti in a.t) { const q = a.t[ti]; if (q[0] >= 100 && q[1] >= 40) pw = fin(pw) ? Math.max(pw, 100 * q[2] / q[1]) : 100 * q[2] / q[1]; }
    (out[y] = out[y] || {})[id] = { velocity: a.fv / a.fn, extension: a.fen >= 100 ? a.fe / a.fen : nan, stuff: a.st / a.n, command: a.lo / a.n, put_away: pw,
      y: PER_GAME * -(e.all.rvS || 0) / e.all.pa, sp: (D.P[k].gs || 0) >= 0.5 * D.P[k].g };
  }
  for (const y in out) { // Movement = Stuff beyond Velocity and Extension, within season
    const ids = Object.keys(out[y]).filter((id) => fin(out[y][id].extension)), fit = S.olsFit(ids.map((id) => out[y][id].stuff), ids.map((id) => [out[y][id].velocity, out[y][id].extension]));
    ids.forEach((id, i) => { out[y][id].movement = fit.resid[i]; });
  }
  return out;
}
// z-scores within season over everyone with every key finite; returns season -> id -> row with z.<key>
function standardize(V, keys) {
  for (const y in V) {
    const ok = Object.values(V[y]).filter((r) => keys.every((k) => fin(r[k])));
    for (const k of keys) { const xs = ok.map((r) => r[k]), m = S.mean(xs), s = S.sd(xs); for (const r of Object.values(V[y])) (r.z = r.z || {})[k] = fin(r[k]) ? (r[k] - m) / s : nan; }
  }
}
// rows for a season pair: { id, x: z at t (keys), y: outcome at t+1 }
function pairs(V, t, keys, yk) {
  const A = V[t] || {}, B = V[String(+t + 1)] || {}, out = [];
  for (const id in A) if (B[id] && keys.every((k) => fin(A[id].z[k])) && fin(B[id][yk])) out.push({ id, x: keys.map((k) => A[id].z[k]), y: B[id][yk], a: A[id], b: B[id] });
  return out;
}
const SETS = [['2025', ['2024']], ['2026', ['2025']], ['pooled', ['2024', '2025']]];
// OLS on rows with a cluster bootstrap by id; stat(b) maps the coefficients (intercept first) to named numbers.
function bootFit(rows, xf, stat, rng) {
  const ids = [...new Set(rows.map((r) => r.id))], by = new Map(ids.map((id) => [id, rows.filter((r) => r.id === id)]));
  const fit = (rs) => stat(S.ols(rs.map((r) => r.y), rs.map(xf)), rs);
  const est = fit(rows), reps = [];
  for (let k = 0; k < REPS; k++) { const rs = []; for (let i = 0; i < ids.length; i++) rs.push(...by.get(ids[rng.int(ids.length)])); reps.push(fit(rs)); }
  const ci = {}; for (const key in est) { const v = reps.map((r) => r[key]).filter(fin); ci[key] = v.length > REPS / 2 ? [S.quantile(v, 0.025), S.quantile(v, 0.975)] : null; }
  return { est, ci, n: rows.length, ids: ids.length };
}
const toGame = (b, per) => b / per * PER_GAME * PER10; // runs per SD (per `per` PA or BF) -> runs a team-game per +10 points
const tierOf = (v) => TIERS.find(([, lo]) => v >= lo)[0];

function ladder(V, keys, per, rng, label) {
  const out = {};
  for (const [set, ts] of SETS) {
    const rows = [].concat(...ts.map((t) => pairs(V, t, keys, 'y')));
    const R = bootFit(rows, (r) => r.x, (b) => Object.fromEntries(keys.map((k, j) => [k, b[j + 1]])), rng);
    out[set] = { n: R.n, ids: R.ids, rows: keys.map((k) => ({ skill: k, b: R.est[k], ci: R.ci[k], per_game_10: toGame(R.est[k], per), ci_game: R.ci[k] && R.ci[k].map((v) => toGame(v, per)) })) };
  }
  out.pooled.rows.forEach((r) => { r.tier = tierOf(r.per_game_10); });
  out.label = label; return out;
}
// A synergy pair: the ladder model + the partner (if new) + the product; share = b_ab / (b_a + b_b).
function pair(V, keys, P, rng) {
  const [id, label, side, a, b, yk] = P, ks = yk === 'yb' ? [a, b] : keys.includes(b) ? keys.slice() : keys.concat([b]), ia = ks.indexOf(a), ib = ks.indexOf(b), np = ks.length;
  const res = {};
  for (const [set, ts] of SETS) {
    const rows = [].concat(...ts.map((t) => pairs(V, t, ks, yk)));
    const R = bootFit(rows, (r) => r.x.concat([r.x[ia] * r.x[ib]]), (c) => ({ b_a: c[ia + 1], b_b: c[ib + 1], b_ab: c[np + 1], mains: c[ia + 1] + c[ib + 1], share: c[np + 1] / (c[ia + 1] + c[ib + 1]) }), rng);
    const h = bootFit(rows, (r) => r.x.concat([Math.max(0, r.x[ia]) * Math.max(0, r.x[ib])]), (c) => ({ b_hinge: c[np + 1] }), rng); // the engine's form (both above average), description only
    res[set] = { n: R.n, ids: R.ids, est: R.est, ci: R.ci, hinge: { b: h.est.b_hinge, ci: h.ci.b_hinge, n: h.n } };
  }
  const d = res['2025'], c = res['2026'], excl0 = d.ci.b_ab && (d.ci.b_ab[0] > 0 || d.ci.b_ab[1] < 0), same = Math.sign(c.est.b_ab) === Math.sign(d.est.b_ab);
  const mainsOk = d.ci.mains && d.ci.mains[0] > 0;
  let verdict, why;
  if (d.n < NMIN || c.n < NMIN) { verdict = 'inconclusive'; why = 'n floor'; } else if (!excl0) { verdict = 'fail'; why = 'no real interaction (the product\'s interval holds 0)'; } else if (d.est.b_ab < 0) { verdict = 'fail'; why = 'a real negative interaction (anti-synergy)'; } else if (!mainsOk) { verdict = 'inconclusive'; why = 'real product, but the main effects\' sum holds 0'; } else if (d.est.share >= 0.10 && same) { verdict = 'pass'; why = 'real, share >= 0.10, same sign in 2026'; } else { verdict = 'fail'; why = d.est.share < 0.10 ? 'share below 0.10' : '2026 sign differs'; }
  return { id, label, side, a, b, outcome: yk === 'yb' ? 'runner runs per 600 PA' : side === 'bat' ? 'run value + runner runs per 600 PA' : 'runs saved per 9 innings', sets: res, verdict, why, same_sign_2026: same, engine_share_80: ENGINE_SHARE[id] };
}

// ---- X4-SWPATH: within-hitter change against the cross-section ----
function swpath(V, rng) {
  const rows = [];
  for (const t of ['2024', '2025']) {
    const A = V[t] || {}, B = V[String(+t + 1)] || {};
    for (const id in A) { const a = A[id], b = B[id]; if (b && [a.aa, b.aa, a.la, b.la, a.bs, b.bs, a.rv600, b.rv600].every(fin)) rows.push({ id, t, a, b, y: 0 }); }
  }
  const noise = (rs, k, side) => { const v = rs.map((r) => r[side].h).filter((h) => fin(h[0][k]) && fin(h[1][k])).map((h) => (h[0][k] - h[1][k]) ** 2 / 4); return v.length ? S.mean(v) : 0; };
  const cov = (u, v) => { const mu = S.mean(u), mv = S.mean(v); let s = 0; for (let i = 0; i < u.length; i++) s += (u[i] - mu) * (v[i] - mv); return s / (u.length - 1); };
  const solve2 = (c11, c12, c22, y1, y2) => { const det = c11 * c22 - c12 * c12; return [(c22 * y1 - c12 * y2) / det, (c11 * y2 - c12 * y1) / det]; };
  function slopes(rs, k) { // per degree of k: within (raw, corrected), cross (corrected), ratio
    const dx = rs.map((r) => r.b[k] - r.a[k]), db = rs.map((r) => r.b.bs - r.a.bs), dy = rs.map((r) => r.b.rv600 - r.a.rv600);
    const nx = noise(rs, k, 'a') + noise(rs, k, 'b'), nb = noise(rs, 'bs', 'a') + noise(rs, 'bs', 'b');
    const raw = solve2(cov(dx, dx), cov(dx, db), cov(db, db), cov(dx, dy), cov(db, dy))[0];
    const wc = solve2(cov(dx, dx) - nx, cov(dx, db), cov(db, db) - nb, cov(dx, dy), cov(db, dy))[0];
    const cx = rs.map((r) => r.a[k]), cb = rs.map((r) => r.a.bs), cy = rs.map((r) => r.a.rv600);
    const cr = solve2(cov(cx, cx) - noise(rs, k, 'a'), cov(cx, cb), cov(cb, cb) - noise(rs, 'bs', 'a'), cov(cx, cy), cov(cb, cy))[0];
    return { within_raw: raw, within: wc, cross: cr, ratio: wc / cr, rel_delta: 1 - nx / cov(dx, dx), sd_delta: Math.sqrt(cov(dx, dx)), sd_cross: Math.sqrt(cov(cx, cx)) };
  }
  const boot = (rs, k) => {
    const ids = [...new Set(rs.map((r) => r.id))], by = new Map(ids.map((id) => [id, rs.filter((r) => r.id === id)])), est = slopes(rs, k), reps = [];
    for (let j = 0; j < REPS; j++) { const s = []; for (let i = 0; i < ids.length; i++) s.push(...by.get(ids[rng.int(ids.length)])); reps.push(slopes(s, k)); }
    const ci = {}; for (const key in est) { const v = reps.map((r) => r[key]).filter(fin); ci[key] = [S.quantile(v, 0.025), S.quantile(v, 0.975)]; }
    return { n: rs.length, ids: ids.length, est, ci };
  };
  const out = {};
  for (const k of ['aa', 'la']) out[k] = { pooled: boot(rows, k), '2024-25': boot(rows.filter((r) => r.t === '2024'), k), '2025-26': boot(rows.filter((r) => r.t === '2025'), k) };
  const p = out.aa.pooled, lo = p.ci.ratio[0], hi = p.ci.ratio[1];
  const verdict = p.n < NMIN ? 'inconclusive' : hi < 1 ? 'smaller' : lo > 1 ? 'larger' : lo >= 0.5 ? 'matches' : 'inconclusive';
  out.verdict = verdict; out.implied = { b: B4_SWPATH * p.est.ratio, ci: p.ci.ratio.map((r) => B4_SWPATH * r), n: p.n };
  return out;
}

// ---- defense, described: next season's fielding runs (OAA board) and framing runs per pitch on this season's (one predictor each) ----
function defense(dir, rng) {
  const res = {};
  const one = (rows, per) => { const z = (xs) => { const m = S.mean(xs), s = S.sd(xs); return xs.map((x) => (x - m) / s); }, zx = z(rows.map((r) => r.x)); rows.forEach((r, i) => { r.zx = zx[i]; });
    const R = bootFit(rows, (r) => [r.zx], (b) => ({ b: b[1] }), rng); return { n: R.n, b: R.est.b, ci: R.ci.b, per_game_10: R.est.b * per * PER10, ci_game: R.ci.b && R.ci.b.map((v) => v * per * PER10) }; };
  for (const [kind, f, key, fx, per] of [['fielding', 'oaa', 'player_id', (r) => +r.fielding_runs_prevented, 8 / 162], ['framing', 'frame', 'id', (r) => (+r.pitches >= 2000 ? +r.rv_tot / +r.pitches : nan), 146]]) {
    const rows = [];
    for (const t of ['2024', '2025']) { const A = lbMap(dir, `${f}_${t}.csv`, key, fx), B = lbMap(dir, `${f}_${+t + 1}.csv`, key, fx); for (const [id, x] of A) if (fin(x) && fin(B.get(id))) rows.push({ id, x, y: B.get(id) }); }
    res[kind] = one(rows, per);
  }
  return res;
}

// Added after the first run showed Command (X2 Location) worth about 0 (description only, not a rule): Command as -walks per batter faced.
async function walks(dir, VP) {
  const c = {}, NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
  await cache.each(dir, (r) => { if (!r.events || NOT_PA.test(r.events)) return; const k = r.game_date.slice(0, 4) + ':' + r.pitcher, a = (c[k] = c[k] || [0, 0]); a[0]++; if (/walk/.test(r.events)) a[1]++; }, { cols: ['game_date', 'pitcher', 'events'] });
  for (const y in VP) for (const id in VP[y]) { const a = c[y + ':' + id]; VP[y][id].walks = a && a[0] ? -100 * a[1] / a[0] : nan; }
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = (s) => console.log('  ' + s);
  const tab = T.load(o.cache), VB = batters(tab, o.cache), BK = BAT.map((b) => b[0]);
  standardize(VB, BK.concat(['yb']));
  const VP = await pitchers(tab, o.cache, say), PK = PIT.map((p) => p[0]);
  await walks(o.cache, VP); standardize(VP, PK.concat(['put_away', 'walks']));
  say('batter-seasons ' + Object.keys(VB).map((y) => y + ' ' + Object.keys(VB[y]).length).join(', ') + '; pitcher-seasons ' + Object.keys(VP).map((y) => y + ' ' + Object.keys(VP[y]).length).join(', '));
  const LB = ladder(VB, BK, 600, rng, 'batters'), LP = ladder(VP, PK, PER_GAME, rng, 'pitchers');
  const SP = {}; for (const [role, sel] of [['sp', (r) => r.sp], ['rp', (r) => !r.sp]]) { // pitchers by role at t (description)
    const W = {}; for (const y in VP) W[y] = Object.fromEntries(Object.entries(VP[y]).filter(([, r]) => sel(r))); SP[role] = ladder(W, PK, PER_GAME, rng, role); }
  const LW = ladder(VP, ['velocity', 'extension', 'movement', 'walks'], PER_GAME, rng, 'pitchers, Command = -walks'), LW2 = ladder(VP, PK.concat(['walks']), PER_GAME, rng, 'pitchers, Location and -walks');
  const PR = PAIRS.map((P) => pair(P[2] === 'bat' ? VB : VP, P[2] === 'bat' ? BK : PK, P, rng));
  const SW = swpath(VB, rng), DF = defense(o.cache, rng);
  return require('./X4brief').write(o, { LB, LP, SP, LW, LW2, PR, SW, DF, BAT, PIT, TIERS, SEED, REPS, PER_GAME, SD_PTS, NMIN, B4_SWPATH, ms: Date.now() - o.t0 });
}
module.exports = { run, RULES: { TIERS, NMIN, B4_SWPATH, SEED }, batters, pitchers, standardize, ladder, walks, BAT, PIT, PER_GAME }; // H1 reuses the ladder
