// Packet B4: decisions and tendencies (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4).
// node tools/audit.js run B4 --cache=CACHE [--engine=ECACHE]   (run tables first, on both caches)
// Reads CACHE/tables/players.json.gz (tables.js), streams the cache twice for what the tables lack (first-pitch swings, thirds of
// the season for G-LAY, wOBA on contact, run value), and reads the lb sprint-speed leaderboards. Writes tools/lib/audit/out/B4.json
// and docs/overhaul/briefs/B4.md. Nameless: distributions, correlations, tables and counts only.
// THRESHOLDS (fixed here before any number was looked at; the three verdict rules are each a comment above their function).
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const csv = require('../csv');
const T = require('./tables');
const cache = require('./cache');

const SEED = 20261214, REPS = 1000, YEARS = ['2024', '2025', '2026'];
const nan = NaN, fin = Number.isFinite;
const r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null);
const r2 = (x) => (fin(x) ? Math.round(x * 100) / 100 : null);
const f2 = (x) => (x === null || x === undefined ? '—' : x.toFixed(2));
const f1 = (x) => (x === null || x === undefined ? '—' : x.toFixed(1));
const pct = (a, b, min) => ((b || 0) >= (min || 1) ? 100 * (a || 0) / b : nan);
const mean = (a, k, min) => ((a[k + 'N'] || 0) >= (min || 1) ? a[k + 'S'] / a[k + 'N'] : nan);
const qual = (a) => (a.pa || 0) >= 250 || (a.cSw || 0) >= 300;
const q3 = (xs) => S.quantiles(xs, [100 / 3, 200 / 3]); // tercile cuts
const cut = (x, c, k) => { let i = 0; while (i < k && x > c[i]) i++; return i; };
const cuts = (xs, ps) => { const q = S.quantiles(xs, ps); return ps.map((p) => q[p]); };
const tier = (x, c) => cut(x, c, c.length);
const OOZ = (z) => z && z !== 'heart' && z !== 'shadowIn';

// ---- the cache pass: what the tables lack, per batter-season (thirds and halves of the season's games, as tables.js halves) ----
async function collect(dir) {
  const games = {}; const k = (r) => r.game_date.slice(0, 4) + ':' + r.batter;
  await cache.each(dir, (r) => { (games[k(r)] = games[k(r)] || {})[r.game_pk] = r.game_date; }, { cols: ['game_pk', 'game_date', 'batter'] });
  const idx = {}; // key -> { pk: [half, third] }
  for (const key in games) {
    const pks = Object.keys(games[key]).sort((a, b) => (games[key][a] < games[key][b] ? -1 : games[key][a] > games[key][b] ? 1 : a - b));
    idx[key] = {}; pks.forEach((pk, i) => { idx[key][pk] = [i % 2, i % 3]; });
  }
  const out = {}; const z4 = () => ({ ofP: 0, ofSw: 0, ooP: 0, ooSw: 0 });
  await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), key = y + ':' + r.batter, [h, th] = idx[key][r.game_pk];
    const e = ((out[y] = out[y] || {})[r.batter] = out[y][r.batter] || { th: [z4(), z4(), z4()], fp: [0, 0], fph: [[0, 0], [0, 0]], wv: [0, 0], rs: 0 });
    if (fin(r.delta_run_exp)) e.rs += r.delta_run_exp;
    if (r.bunt) return;
    const t = r.pitch_type, off = T.OFF.has(t), fb = T.FB.has(t), sw = r.swing === 1;
    if (OOZ(r.zone) && (off || fb)) { const c = e.th[th]; if (off) { c.ooP++; if (sw) c.ooSw++; } else { c.ofP++; if (sw) c.ofSw++; } }
    if (r.count === '0-0') { e.fp[0]++; e.fph[h][0]++; if (sw) { e.fp[1]++; e.fph[h][1]++; } }
    if (r.inplay === 1 && fin(r.woba_value)) { e.wv[0]++; e.wv[1] += r.woba_value; }
  }, { cols: ['game_pk', 'game_date', 'batter', 'pitch_type', 'zone', 'swing', 'bunt', 'count', 'inplay', 'woba_value', 'delta_run_exp'] });
  return out;
}

// ---- per-batter values: tables (B1's) joined to the pass ----
function values(tab, X, dir) {
  const out = {};
  for (const y of Object.keys(tab.seasons).sort()) {
    const side = tab.seasons[y] && tab.seasons[y].batter; if (!side) continue;
    let sp = {}; const f = path.join(dir, `sprint_${y}.csv`);
    if (fs.existsSync(f)) sp = Object.fromEntries(csv.rows(f).map((r) => [r.player_id, +r.sprint_speed]));
    const o = (out[y] = {});
    for (const id in side) {
      const e = side[id], a = e.all; if (!qual(a) || !X[y] || !X[y][id]) continue;
      const x = X[y][id], one = (a, fp) => ({ zone_swing: pct(a.zSw, a.zP, 50), chase: pct(a.oSw, a.oP, 50), la: mean(a, 'la', 30), attack_angle: mean(a, 'aa', 50), pull: pct(a.pull, a.dirN, 30),
        fp_swing: fp[0] >= (a === e.all ? 40 : 20) ? 100 * fp[1] / fp[0] : nan });
      o[id] = Object.assign(one(a, x.fp), { id, pa: a.pa, attack_dir: mean(a, 'adir', 50), bat_speed: mean(a, 'bs', 50),
        zone_contact: 100 - pct(a.zWh, a.zSw, 20), swing_take: (a.rvN || 0) >= 100 ? 100 * a.rvS / a.rvN : nan, sprint: sp[id] === undefined ? nan : sp[id],
        woba_con: x.wv[0] >= 30 ? x.wv[1] / x.wv[0] : nan, wv_n: x.wv[0], wv_s: x.wv[1], rs: x.rs, runs600: a.pa >= 100 ? 600 * x.rs / a.pa : nan,
        h: [one(e.h[0], x.fph[0]), one(e.h[1], x.fph[1])], th: x.th });
    }
  }
  return out;
}

function boot(a, b, rng, sb) { // r with a 95% interval; sb: Spearman-Brown the split-half r
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: r3(bt.est), n: a.length, ci: bt.ci.map(r3) };
}
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r2(v)]));
const finRows = (rows, ks) => rows.filter((e) => ks.every((k) => fin(e[k])));

// ---- 1. the percentile maps and their reliability ----
const MAPS = [['zone_swing', 'swings per in-zone pitch', '%', 'Aggressiveness'], ['fp_swing', 'swings per first pitch (0-0, bunts out)', '%', 'Aggressiveness'],
  ['attack_angle', 'mean attack angle, competitive swings', 'deg', 'Swing Path'], ['la', 'mean launch angle, balls in play', 'deg', 'Swing Path'],
  ['pull', 'pull share (spray 15+ deg to the pull side), balls in play', '%', 'Swing Path']];
const TIERS = [10, 30, 70, 90]; // the five UI tiers' cut points (Claude's default)
function maps(V, rng, tag, noY2y) {
  const out = {}, ys = Object.keys(V).sort(), L = ys.includes('2025') ? '2025' : ys[0];
  const metric = (k, getv) => {
    const all = ys.flatMap((y) => Object.values(V[y]).map((e) => getv(e))).filter(fin), d = Object.values(V[L]).map((e) => getv(e)).filter(fin);
    const m = { pop: tag + '25', n: d.length, mean: r3(S.mean(d)), sd: r3(S.sd(d)), tiers25: mapP(S.quantiles(d, TIERS)), pooled: { n: all.length, tiers: mapP(S.quantiles(all, TIERS)), p: mapP(S.quantiles(all, [5, 50, 95])) }, rel: { y2y: [] } };
    const h = finRows(Object.values(V[L]).map((e) => ({ a: e.h[0], b: e.h[1] })).map((x) => ({ x: getv(x.a), y: getv(x.b) })), ['x', 'y']);
    m.rel.half = h.length >= 30 ? Object.assign({ season: +L }, boot(h.map((x) => x.x), h.map((x) => x.y), rng, true)) : null;
    for (let i = 0; i + 1 < ys.length && !noY2y; i++) {
      const j = S.join(Object.fromEntries(Object.entries(V[ys[i]]).map(([id, e]) => [id, getv(e)])), Object.fromEntries(Object.entries(V[ys[i + 1]]).map(([id, e]) => [id, getv(e)])));
      if (j.ids.length >= 30) m.rel.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, boot(j.a, j.b, rng)));
    }
    return m;
  };
  for (const [k] of MAPS) out[k] = metric(k, (e) => e[k]);
  // The Aggressiveness composite: the mean of the within-season z of zone swing and first-pitch swing (halves use the season's own mean and SD).
  const zs = {}; for (const y of ys) { const rows = Object.values(V[y]), st = {}; for (const k of ['zone_swing', 'fp_swing']) { const v = rows.map((e) => e[k]).filter(fin); st[k] = [S.mean(v), S.sd(v)]; } zs[y] = st; }
  const comp = (y) => (e) => (e.zone_swing === undefined ? nan : ((e.zone_swing - zs[y].zone_swing[0]) / zs[y].zone_swing[1] + (e.fp_swing - zs[y].fp_swing[0]) / zs[y].fp_swing[1]) / 2);
  for (const y of ys) for (const e of Object.values(V[y])) { e.agg = comp(y)(e); e.h.forEach((x) => { x.agg = comp(y)(x); }); }
  out.agg_index = metric('agg', (e) => e.agg); out.agg_index.def = 'mean of z(zone swing %) and z(first-pitch swing %), within season';
  const both = finRows(Object.values(V[L]), ['zone_swing', 'fp_swing']);
  out.zone_swing_x_fp_swing = Object.assign({ pop: tag + '25' }, boot(both.map((e) => e.zone_swing), both.map((e) => e.fp_swing), rng));
  return out;
}

// ---- 2. attack angle's links with launch angle and pull ----
function links(V, M, rng) {
  const rows = [];
  for (const y of Object.keys(V).sort()) {
    const R = finRows(Object.values(V[y]), ['attack_angle', 'la', 'pull', 'attack_dir']), c = (k) => R.map((e) => e[k]);
    const rel = (k) => M[k].rel.half && M[k].rel.half.r, dis = (r, a, b) => (rel(a) > 0 && rel(b) > 0 ? r3(S.disattenuate(r, rel(a), rel(b))) : null);
    const pr = (a, b) => boot(c(a), c(b), rng), fit = S.olsFit(c('la'), R.map((e) => [e.attack_angle]));
    const aaLa = pr('attack_angle', 'la'), aaPull = pr('attack_angle', 'pull'), laPull = pr('la', 'pull'), dirPull = pr('attack_dir', 'pull');
    rows.push({ season: +y, n: R.length, aa_la: Object.assign(aaLa, { dis: dis(aaLa.r, 'attack_angle', 'la') }), aa_pull: Object.assign(aaPull, { dis: dis(aaPull.r, 'attack_angle', 'pull') }),
      la_pull: Object.assign(laPull, { dis: dis(laPull.r, 'la', 'pull') }), attack_dir_pull: dirPull,
      la_per_aa: { b: r3(fit.b[1]), se: r3(fit.se[1]), n: R.length, unit: 'deg of launch angle per deg of attack angle' },
      partial_aa_pull_given_la: { r: r3(S.partial(c('attack_angle'), c('pull'), R.map((e) => [e.la]))), n: R.length },
      partial_la_pull_given_aa: { r: r3(S.partial(c('la'), c('pull'), R.map((e) => [e.attack_angle]))), n: R.length } });
  }
  return rows;
}

// ---- 3. G-AGG: GEN.aggLean's sign and size (corr of zone swing with chase; with swing/take run value) ----
// RULE (fixed first): lean needed (pass) when MLB's r(zone swing, chase) in 2025 has its interval's lower end above 0.30 and above the engine's upper
// end (engine seasons pooled, own bootstrap), and the same holds in 2026; the sign of the lean is the sign of MLB r minus engine r (low Discipline
// leans Aggressive when positive). Otherwise fail (a zero lean stands). inconclusive: the values pass but an n is under 150.
function agg(V, EV, rng) {
  const per = Object.keys(V).sort().map((y) => {
    const R = finRows(Object.values(V[y]), ['zone_swing', 'chase']), c = (k) => R.map((e) => e[k]), st = finRows(R, ['swing_take']), s = (k) => st.map((e) => e[k]);
    const zc = boot(c('zone_swing'), c('chase'), rng), fit = S.olsFit(c('zone_swing'), R.map((e) => [e.chase]));
    return { season: +y, n: R.length, zone_swing_chase: zc, zone_swing_per_chase: { b: r3(fit.b[1]), se: r3(fit.se[1]), n: R.length, unit: 'points of zone swing % per point of chase %' },
      zone_swing_swing_take: boot(s('zone_swing'), s('swing_take'), rng), chase_swing_take: boot(s('chase'), s('swing_take'), rng),
      partial_zs_st_given_chase: { r: r3(S.partial(s('zone_swing'), s('swing_take'), st.map((e) => [e.chase]))), n: st.length } };
  });
  let eng = null;
  if (EV) { const R = finRows(Object.values(EV).flatMap((s) => Object.values(s)), ['zone_swing', 'chase']);
    eng = Object.assign({ seasons: Object.keys(EV).map(Number) }, boot(R.map((e) => e.zone_swing), R.map((e) => e.chase), rng)); }
  const g = (y) => per.find((p) => p.season === y);
  const ok = (p) => eng && p.zone_swing_chase.ci[0] > 0.30 && p.zone_swing_chase.ci[0] > eng.ci[1];
  const big = per.every((p) => p.n >= 150) && eng && eng.n >= 150, vals = ok(g(2025)) && ok(g(2026));
  return { per, eng, gate: { id: 'G-AGG', question: 'GEN.aggLean: do MLB hitters who chase more also swing more at strikes beyond the engine, so low Discipline should lean Aggressive, and by how much?',
    rule: 'MLB corr(zone swing %, chase %) in 2025 has its 95% interval\'s lower end above 0.30 and above the engine\'s upper end, and the same in 2026; the lean\'s sign is the sign of (MLB r - engine r); n >= 150 each (inconclusive if only n fails)',
    value: r3(g(2025).zone_swing_chase.r), ci: g(2025).zone_swing_chase.ci, n: g(2025).n, season: 2025, replicated: vals ? true : false,
    verdict: vals ? (big ? 'pass' : 'inconclusive') : 'fail',
    consequence: 'pass: aggLean > 0 (low Discipline leans Aggressive) sized to close the gap (MLB r minus the engine\'s); fail: aggLean stays 0' } };
}

// ---- 4. G-LAY: the 3 x 3 of fastball chase (Discipline) by off-speed-minus-fastball chase gap (Vision), lift over log5 ----
// The three groups come from different thirds of each hitter's games (D from third d, V from third d+1, the outcome from third d+2; the three
// rotations pooled), so no pitch is in two of them and the cells are not selected on the noise they are judged on. Cell (i, j): row i = Discipline
// tercile (0 = lowest fastball chase), column j = Vision tercile (0 = lowest gap: the best reader). Expected = log5(row rate, column rate, league)
// on the outcome third's off-speed pitches off the plate; lift = observed / expected.
// RULE (fixed first, on the four corner cells, the strongest places for an interaction): pass = a corner whose 2025 lift's interval excludes 1 with
// |lift - 1| >= 0.05 and the same side of 1 in 2026, with 1,000+ pitches in the cell; inconclusive = such a corner but under 1,000 pitches; else fail.
const ROT = [[0, 1, 2], [1, 2, 0], [2, 0, 1]];
function layRows(R) { // per rotation: { d, v, p, sw } or null
  return R.map((e) => ROT.map(([d, v, o]) => { const D = e.th[d], V = e.th[v], O = e.th[o];
    return D.ofP >= 20 && V.ofP >= 20 && V.ooP >= 20 && O.ooP >= 1 ? { d: D.ofSw / D.ofP, v: V.ooSw / V.ooP - V.ofSw / V.ofP, p: O.ooP, sw: O.ooSw } : null; }));
}
function layStat(rows, ix) { // the nine cells pooled over the rotations
  const P = new Array(9).fill(0), W = new Array(9).fill(0), B = new Array(9).fill(0);
  for (let r = 0; r < 3; r++) {
    const rs = ix.map((i) => rows[i][r]).filter(Boolean); if (rs.length < 30) return null;
    const cd = q3(rs.map((x) => x.d)), cv = q3(rs.map((x) => x.v)), a = [cd[100 / 3], cd[200 / 3]], b = [cv[100 / 3], cv[200 / 3]];
    for (const x of rs) { const c = 3 * cut(x.d, a, 2) + cut(x.v, b, 2); P[c] += x.p; W[c] += x.sw; B[c]++; }
  }
  const tot = (f) => f.reduce((s, x) => s + x, 0), L = tot(W) / tot(P);
  const row = (i) => tot([0, 1, 2].map((j) => W[3 * i + j])) / tot([0, 1, 2].map((j) => P[3 * i + j])), col = (j) => tot([0, 1, 2].map((i) => W[3 * i + j])) / tot([0, 1, 2].map((i) => P[3 * i + j]));
  const rate = P.map((p, c) => W[c] / p), exp = P.map((_, c) => S.log5(row(Math.floor(c / 3)), col(c % 3), L)), lift = rate.map((x, c) => x / exp[c]);
  const odds = (p) => p / (1 - p), vor = [0, 1, 2].map((i) => odds(rate[3 * i + 2]) / odds(rate[3 * i]));
  return { P, W, B, rate, exp, lift, vor, ior: vor[2] / vor[0], L };
}
function lay(V, rng) {
  const seasons = {};
  for (const y of Object.keys(V).sort()) {
    const R = Object.values(V[y]), rows = layRows(R), n = R.length, all = Array.from({ length: n }, (_, i) => i), est = layStat(rows, all);
    const reps = [];
    for (let k = 0; k < REPS; k++) { const ix = all.map(() => rng.int(n)), s = layStat(rows, ix); if (s) reps.push(s); }
    const ci = (f) => { const v = reps.map(f).filter(fin); return [r3(S.quantile(v, 0.025)), r3(S.quantile(v, 0.975))]; };
    seasons[y] = { n, est, cells: est.lift.map((l, c) => ({ cell: c, lift: r3(l), ci: ci((s) => s.lift[c]), rate: r3(est.rate[c]), expected: r3(est.exp[c]), n: est.P[c], batters: est.B[c] })),
      vor: est.vor.map((v, i) => ({ row: i, odds_ratio: r3(v), ci: ci((s) => s.vor[i]), n: est.P[3 * i] + est.P[3 * i + 1] + est.P[3 * i + 2] })),
      ior: { value: r3(est.ior), ci: ci((s) => s.ior), n: est.P.reduce((s, x) => s + x, 0) }, league: r3(est.L) };
  }
  const corner = [0, 2, 6, 8], s25 = seasons['2025'], s26 = seasons['2026'];
  const hit = corner.map((c) => { const a = s25.cells[c], b = s26.cells[c];
    const rule = (a.ci[0] > 1 || a.ci[1] < 1) && Math.abs(a.lift - 1) >= 0.05 && (a.lift - 1) * (b.lift - 1) > 0; return { cell: c, rule, n: a.n }; });
  const full = hit.filter((h) => h.rule && h.n >= 1000), part = hit.filter((h) => h.rule);
  return { seasons, hit, gate: { id: 'G-LAY', question: 'Is layOff a real interaction of Discipline and Vision (lift over log5 on off-speed pitches off the plate)?',
    rule: 'on a corner cell of the 3 x 3: the 2025 lift\'s 95% interval excludes 1, |lift - 1| >= 0.05, and 2026\'s lift is on the same side of 1; 1,000+ pitches in the cell (inconclusive if only that fails)',
    value: r3(Math.max(...corner.map((c) => Math.abs(s25.cells[c].lift - 1)))), n: s25.cells[0].n + s25.cells[2].n + s25.cells[6].n + s25.cells[8].n, season: 2025,
    replicated: part.length > 0, verdict: full.length ? 'pass' : part.length ? 'inconclusive' : 'fail',
    consequence: 'pass: layOff is a function of both ratings (the table is the target); fail: layOff may stay a plain function of Recognition' } };
}

// ---- 5. Swing Path's value ----
// Mean launch angle quintiles x terciles of bat speed (Raw Power's proxy) and of sprint speed (Speed's); each season classified on its own qualified
// batters, then pooled. wOBA on contact (Savant's woba_value on balls in play, bunts out) and runs per 600 PA (delta_run_exp summed over every pitch of the
// season / PA; 100+ PA). Slopes: OLS of runs per 600 PA on launch angle in SDs (within season), per tercile group, pooled seasons, with a bootstrap over
// PLAYERS (a hitter's three seasons stay together) for the interval; terciles are fixed in the resampling.
// RULES (fixed first), in runs per 600 PA per SD of launch angle (2 = the plan's "material" bar, 4.4):
//  C1 neutral at average power and speed: the middle bat-speed tercile's slope and the middle sprint tercile's slope each have |est| < 2 (supported), or |est| >= 2 with an interval excluding 0 (contradicted).
//  C2 pays off with power: slope(top bat-speed tercile) - slope(bottom): est >= 2 and lower end > 0 (supported); upper end < 2 (contradicted).
//  C3 pays off with speed for the ground-ball side: slope(fastest sprint tercile) - slope(slowest): est <= -2 and upper end < 0 (supported); lower end > -2 (contradicted).
//  Gate: pass = all three supported and the contrasts' signs are the same in 2025 and 2026 alone; fail = any contradicted; inconclusive = the rest. Groups need 150+ batter-seasons.
function swing(V, rng) {
  const rows = [], CUTS = {};
  for (const y of Object.keys(V).sort()) {
    const R = Object.values(V[y]).filter((e) => fin(e.la) && fin(e.bat_speed) && fin(e.runs600) && fin(e.woba_con));
    const lq = cuts(R.map((e) => e.la), [20, 40, 60, 80]), bq = q3(R.map((e) => e.bat_speed)), sr = R.filter((e) => fin(e.sprint)), sq = q3(sr.map((e) => e.sprint));
    const lm = S.mean(R.map((e) => e.la)), ls = S.sd(R.map((e) => e.la));
    CUTS[y] = { la_quintiles: lq.map(r2), bat_speed_terciles: [bq[100 / 3], bq[200 / 3]].map(r2), sprint_terciles: [sq[100 / 3], sq[200 / 3]].map(r2), la_sd: r2(ls), n: R.length, n_sprint: sr.length };
    for (const e of R) rows.push({ y: +y, id: e.id, lq: tier(e.la, lq), bt: cut(e.bat_speed, [bq[100 / 3], bq[200 / 3]], 2), st: fin(e.sprint) ? cut(e.sprint, [sq[100 / 3], sq[200 / 3]], 2) : -1,
      z: (e.la - lm) / ls, la: e.la, r600: e.runs600, wc: e.woba_con, wvn: e.wv_n, wvs: e.wv_s, pa: e.pa, rs: e.rs, bs: e.bat_speed, sp: e.sprint, zc: e.zone_contact, ch: e.chase, zs: e.zone_swing });
  }
  const table = (sel, key) => { const t = [], n = []; for (let q = 0; q < 5; q++) { t.push([]); n.push([]); for (let g = 0; g < 3; g++) {
    const c = rows.filter((r) => sel(r) && r.lq === q && r[key] === g), pa = c.reduce((s, r) => s + r.pa, 0), wn = c.reduce((s, r) => s + r.wvn, 0);
    t[q].push({ n: c.length, pa, woba_con: r3(c.reduce((s, r) => s + r.wvs, 0) / wn), runs600: r2(600 * c.reduce((s, r) => s + r.rs, 0) / pa), la: r2(S.mean(c.map((r) => r.la))) }); n[q].push(c.length); } } return { cells: t, n }; };
  const slope = (rs, f, adj, key) => { const X = rs.map((r) => (adj ? [r.z, r.zc, r.ch, r.zs, f === 'bt' ? r.bs : r.sp] : [r.z])); return S.olsFit(rs.map((r) => (key === 'wc' ? 1000 * r.wc : r.r600)), X).b[1]; };
  const okA = (r) => fin(r.sp) && fin(r.zc) && fin(r.ch) && fin(r.zs);
  const groups = [['bt', 0], ['bt', 1], ['bt', 2], ['st', 0], ['st', 1], ['st', 2]];
  const players = {}; for (const r of rows) (players[r.id] = players[r.id] || []).push(r);
  const ids = Object.keys(players), sel = (rs, f, g) => rs.filter((r) => r[f] === g);
  const stats = (rs, adj, key) => { const s = groups.map(([f, g]) => slope(sel(rs, f, g), f, adj, key)); return s.concat([s[2] - s[0], s[5] - s[3]]); };
  const withSeason = (y) => rows.filter((r) => r.y === y);
  const est = { u: stats(rows, false), a: stats(rows.filter(okA), true), w: stats(rows, false, 'wc') }, bs = { u: [], a: [], w: [] };
  for (let k = 0; k < REPS; k++) { const rs = [].concat(...ids.map(() => players[ids[rng.int(ids.length)]]));
    try { bs.u.push(stats(rs, false)); } catch (e) { /* a degenerate resample */ } try { bs.a.push(stats(rs.filter(okA), true)); } catch (e) { /* as above */ } try { bs.w.push(stats(rs, false, 'wc')); } catch (e) { /* as above */ } }
  const ci = (b, i) => [r3(S.quantile(b.map((v) => v[i]), 0.025)), r3(S.quantile(b.map((v) => v[i]), 0.975))];
  const names = ['bat speed, low tercile', 'bat speed, middle tercile', 'bat speed, high tercile', 'sprint, slow tercile', 'sprint, middle tercile', 'sprint, fast tercile', 'high minus low bat speed', 'fast minus slow sprint'];
  const slopes = (k) => names.map((nm, i) => ({ group: nm, b: r2(est[k][i]), ci: ci(bs[k], i).map(r2), n: i < 6 ? sel(k === 'a' ? rows.filter(okA) : rows, groups[i][0], groups[i][1]).length : rows.filter(okA).length, unit: k === 'w' ? 'points of wOBA on contact (x1000) per SD of launch angle' : 'runs per 600 PA per SD of launch angle' }));
  const U = slopes('u'), A = slopes('a'), Wc = slopes('w');
  const single = (y) => { const rs = withSeason(y); try { const s = stats(rs, false); return { season: y, n: rs.length, high_minus_low_bat_speed: r2(s[6]), fast_minus_slow_sprint: r2(s[7]) }; } catch (e) { return { season: y, n: rs.length, high_minus_low_bat_speed: null, fast_minus_slow_sprint: null }; } };
  const rep = [single(2024), single(2025), single(2026)];
  const mid = [U[1], U[4]], c1s = mid.every((m) => Math.abs(m.b) < 2), c1c = mid.some((m) => Math.abs(m.b) >= 2 && (m.ci[0] > 0 || m.ci[1] < 0));
  const c2s = U[6].b >= 2 && U[6].ci[0] > 0, c2c = U[6].ci[1] < 2, c3s = U[7].b <= -2 && U[7].ci[1] < 0, c3c = U[7].ci[0] > -2;
  const sameSign = [2025, 2026].every((y) => { const s = rep.find((x) => x.season === y); return s.high_minus_low_bat_speed > 0 && s.fast_minus_slow_sprint < 0; });
  const floor = U.slice(0, 6).every((g) => g.n >= 150), claims = [{ id: 'C1', text: 'about value-neutral at average power and speed', verdict: c1c ? 'contradicted' : c1s ? 'supported' : 'undetermined' },
    { id: 'C2', text: 'pays off with power (Lift)', verdict: c2s ? 'supported' : c2c ? 'contradicted' : 'undetermined' }, { id: 'C3', text: 'pays off with speed (Ground-ball)', verdict: c3s ? 'supported' : c3c ? 'contradicted' : 'undetermined' }];
  const all = claims.every((c) => c.verdict === 'supported'), any = claims.some((c) => c.verdict === 'contradicted');
  return { n: rows.length, hitters: ids.length, withSprint: rows.filter((r) => fin(r.sp)).length, quintile_cuts: null, tables: { bat: table(() => true, 'bt'), sprint: table((r) => r.st >= 0, 'st'),
    bat25: table((r) => r.y === 2025, 'bt'), sprint25: table((r) => r.y === 2025 && r.st >= 0, 'st'), bat26: table((r) => r.y === 2026, 'bt'), sprint26: table((r) => r.y === 2026 && r.st >= 0, 'st') },
  slopes: U, slopes_adjusted: A, slopes_woba_con: Wc, cuts: CUTS, singles: rep, claims, rows_n: rows.length,
  gate: { id: 'B4-SWPATH', question: 'Is Swing Path about value-neutral at average power and speed, paying off with power (Lift) and speed (Ground-ball)?',
    rule: 'runs per 600 PA per SD of launch angle, pooled 2024-26, player-clustered bootstrap: C1 middle terciles |slope| < 2; C2 high minus low bat speed >= 2 with the interval above 0; C3 fast minus slow sprint <= -2 with the interval below 0; the contrasts keep their signs in 2025 and 2026 alone; groups 150+ batter-seasons (any contradicted: fail)',
    value: r2(U[6].b), ci: U[6].ci, n: rows.length, season: 2025, replicated: sameSign,
    verdict: all && sameSign ? (floor ? 'pass' : 'inconclusive') : any ? 'fail' : 'inconclusive',
    consequence: 'pass: the owner\'s Swing path payoffs (Lift with Raw Power, Ground-ball with Speed, Level safe) match MLB; fail: resize the payoffs to the slopes here' } };
}

// ---- the engine's side of the same measures ----
async function engineSide(dir, rng) {
  if (!dir) return null;
  const X = await collect(dir), V = values(T.load(dir), X, dir);
  return { V, maps: maps(V, rng, 'eng', true) };
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED);
  const X = await collect(o.cache), V = values(T.load(o.cache), X, o.cache), M = maps(V, rng, 'bat');
  const E = o.engine ? await engineSide(o.engine, rng) : null;
  const L = links(V, M, rng), A = agg(V, E && E.V, rng), Y = lay(V, rng), W = swing(V, rng);
  return require('./B4brief').write(o, { V, M, E, L, A, Y, W, SEED, REPS, ms: Date.now() - o.t0, cache, S });
}
module.exports = { run, collect, values };
