// Packet E2: the engine's Contact and Launch (backlog items 2 and 12; docs/overhaul/phase1-packets.md "E2").
// node tools/audit.js run E2 --cache=ECACHE --mlb=MLBDIR [--cf=CFDIR]
//   ECACHE: the engine cache (A5: pitches + players-YYYY.json with ratings), several seasons, each a new league.
//   MLBDIR: the MLB leaderboards (bat_Y.csv, battrack_Y.csv) and CACHE/tables/players.json.gz built on 2025 (run tables).
//   CFDIR: the counterfactual league: the same seeds with the generation's rating links set to zero (GEN.hitLinks = {},
//          in the sandbox only; built here when the folder has no manifest.json).
// Nameless: correlations, slopes and distributions with their n. Everything inside one population is bootstrapped at once
// (1,000 resamples of the whole table: each statistic is read off the resample's correlation matrix).
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const csv = require('../csv');
const cache = require('./cache');
const T = require('./tables');

const SEED = 20261211, REPS = 1000, MIN_PA = 250;
const RATINGS = ['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline'];
// Statistics of a hitter-season, in the order the tables print them.
const STATS = ['zone_contact', 'whiff', 'k', 'bb', 'avg', 'babip', 'woba', 'iso', 'sweet', 'popup', 'la_sd', 'la', 'pull', 'ev', 'bat_speed'];
const LABEL = { zone_contact: 'zone contact %', whiff: 'whiff % per swing', k: 'K %', bb: 'BB %', avg: 'AVG', babip: 'BABIP', woba: 'wOBA', iso: 'ISO',
  sweet: 'sweet-spot %', popup: 'popup %', la_sd: 'LA spread (SD)', la: 'mean launch angle', pull: 'pull %', ev: 'exit speed', bat_speed: 'bat speed' };
const WOBA = { bb: 0.689, hbp: 0.72, s: 0.884, d: 1.261, t: 1.601, hr: 2.072 }; // FanGraphs' recent linear weights (Claude's default; wRC+ is a linear function of wOBA)
const HITS = { single: 's', double: 'd', triple: 't', home_run: 'hr' };
const NOAB = { walk: 1, hit_by_pitch: 1, sac_fly: 1 };
const f2 = (x) => (Number.isFinite(x) ? (Math.round(x * 100) / 100).toFixed(2) : 'n/a');
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);

// ---------- the engine's hitter-seasons ----------
const add = (a, k, v) => { a[k] = (a[k] || 0) + (v === undefined ? 1 : v); };
function addRow(a, r) {
  if (r.events) {
    add(a, 'pa'); const e = r.events;
    if (!NOAB[e]) add(a, 'ab');
    if (HITS[e]) { add(a, 'h'); add(a, HITS[e]); }
    if (e === 'strikeout') add(a, 'k'); else if (e === 'walk') add(a, 'bb'); else if (e === 'hit_by_pitch') add(a, 'hbp'); else if (e === 'sac_fly') add(a, 'sf');
  }
  if (r.bunt || r.swing !== 1) return;
  const inz = r.zone === 'heart' || r.zone === 'shadowIn';
  add(a, 'sw'); if (r.whiff === 1) add(a, 'wh');
  if (inz) { add(a, 'zSw'); if (r.whiff === 1) add(a, 'zWh'); }
  if (Number.isFinite(r.bat_speed)) { add(a, 'bsN'); add(a, 'bsS', r.bat_speed); }
  if (r.inplay === 1 && Number.isFinite(r.launch_angle) && Number.isFinite(r.launch_speed)) {
    const la = r.launch_angle; add(a, 'bip'); add(a, 'laS', la); add(a, 'laQ', la * la); add(a, 'evS', r.launch_speed);
    if (la >= 8 && la <= 32) add(a, 'sweet'); if (r.bb_type === 'popup') add(a, 'pu');
    if (Number.isFinite(r.spray)) { add(a, 'dirN'); if ((r.stand === 'L' ? r.spray : -r.spray) > 15) add(a, 'pull'); }
  }
}
function measures(a) { // the hitter-season's statistics from its sums (NaN when too thin)
  const pa = a.pa || 0, ab = a.ab || 0, h = a.h || 0, hr = a.hr || 0, bip = a.bip || 0;
  const num = WOBA.bb * (a.bb || 0) + WOBA.hbp * (a.hbp || 0) + WOBA.s * (a.s || 0) + WOBA.d * (a.d || 0) + WOBA.t * (a.t || 0) + WOBA.hr * hr;
  return {
    zone_contact: a.zSw >= 20 ? 100 * (1 - (a.zWh || 0) / a.zSw) : NaN, whiff: a.sw >= 50 ? 100 * (a.wh || 0) / a.sw : NaN,
    k: pa >= 20 ? 100 * (a.k || 0) / pa : NaN, bb: pa >= 20 ? 100 * (a.bb || 0) / pa : NaN, avg: ab >= 20 ? h / ab : NaN,
    babip: ab - (a.k || 0) - hr + (a.sf || 0) >= 20 ? (h - hr) / (ab - (a.k || 0) - hr + (a.sf || 0)) : NaN,
    woba: pa >= 20 ? num / (ab + (a.bb || 0) + (a.sf || 0) + (a.hbp || 0)) : NaN,
    iso: ab >= 20 ? ((a.d || 0) + 2 * (a.t || 0) + 3 * hr) / ab : NaN,
    sweet: bip >= 30 ? 100 * (a.sweet || 0) / bip : NaN, popup: bip >= 30 ? 100 * (a.pu || 0) / bip : NaN,
    la_sd: bip >= 30 ? Math.sqrt((a.laQ - a.laS * a.laS / bip) / (bip - 1)) : NaN, la: bip >= 30 ? a.laS / bip : NaN,
    pull: a.dirN >= 30 ? 100 * (a.pull || 0) / a.dirN : NaN, ev: bip >= 30 ? a.evS / bip : NaN, bat_speed: a.bsN >= 50 ? a.bsS / a.bsN : NaN
  };
}
// { rows: [{ year, ratings, m, h: [m0, m1], pa }] } for batters with 250+ PA; ratings joined from players-YYYY.json.
async function engineRows(dir) {
  const acc = {}; // "year:id" -> { all, h: [odd, even games] }
  const n = await cache.each(dir, (r) => {
    if (r.batter === null) return;
    const k = r.game_date.slice(0, 4) + ':' + r.batter, e = (acc[k] = acc[k] || { all: {}, h: [{}, {}] });
    addRow(e.all, r); addRow(e.h[r.game_pk % 2], r);
  }, { cols: ['game_pk', 'game_date', 'batter', 'stand', 'zone', 'swing', 'whiff', 'inplay', 'bunt', 'events', 'bb_type', 'launch_speed', 'launch_angle', 'bat_speed', 'spray'] });
  const players = {}, rows = [];
  for (const k of Object.keys(acc).sort()) {
    const [y, id] = k.split(':'), e = acc[k]; if ((e.all.pa || 0) < MIN_PA) continue;
    if (!players[y]) players[y] = JSON.parse(fs.readFileSync(path.join(dir, 'players-' + y + '.json'), 'utf8')).players;
    const p = players[y]['p' + id]; if (!p) throw new Error('no ratings for player ' + k);
    rows.push({ year: +y, ratings: p.ratings, m: measures(e.all), h: [measures(e.h[0]), measures(e.h[1])], pa: e.all.pa });
  }
  return { rows, pitches: n };
}

// ---------- MLB's hitter-seasons (leaderboards; la_sd from the pitch cache's tables for 2025) ----------
const LB = { zone_contact: 'iz_contact_percent', whiff: 'whiff_percent', k: 'k_percent', bb: 'bb_percent', avg: 'batting_avg', babip: 'babip', woba: 'woba',
  iso: 'isolated_power', sweet: 'sweet_spot_percent', popup: 'popups_percent', la: 'launch_angle_avg', pull: 'pull_percent', ev: 'exit_velocity_avg' };
function mlbRows(dir, year) {
  const rd = (f) => (fs.existsSync(path.join(dir, f)) ? csv.rows(path.join(dir, f)) : []);
  const bt = Object.fromEntries(rd('battrack_' + year + '.csv').map((r) => [r.id, +r.avg_bat_speed]));
  let tab = null;
  const tf = path.join(dir, 'tables', 'players.json.gz');
  if (year === 2025 && fs.existsSync(tf)) tab = T.load(dir).seasons['2025'].batter;
  const rows = [];
  for (const r of rd('bat_' + year + '.csv')) {
    if (!(+r.pa >= MIN_PA)) continue;
    const m = Object.fromEntries(STATS.filter((s) => LB[s]).map((s) => [s, +r[LB[s]]]));
    if (STATS.filter((s) => LB[s]).some((s) => r[LB[s]] === '' || !Number.isFinite(m[s]))) continue;
    m.bat_speed = bt[r.player_id]; if (!Number.isFinite(m.bat_speed)) continue;
    const a = tab && tab[r.player_id] && tab[r.player_id].all;
    m.la_sd = a && a.laN >= 30 ? Math.sqrt((a.laQ - a.laS ** 2 / a.laN) / (a.laN - 1)) : NaN;
    if (m.avg < 1) { /* leaderboard AVG is a fraction already */ }
    rows.push({ year, m, pa: +r.pa });
  }
  return rows;
}

// ---------- bootstrap of a whole table at once ----------
// cols: { name: Float64Array }. spec(R) reads one resample's correlation matrix through R.r, R.p (partial), R.sd, R.beta.
function makeR(names, C, SD) {
  const ix = Object.fromEntries(names.map((k, i) => [k, i]));
  const R = {
    r: (a, b) => C[ix[a]][ix[b]], sd: (a) => SD[ix[a]],
    p(a, b, Z) { if (!Z.length) return R.r(a, b); const v = [a, b, ...Z].map((k) => ix[k]); const P = S.inverse(v.map((i) => v.map((j) => C[i][j]))); return -P[0][1] / Math.sqrt(P[0][0] * P[1][1]); },
    beta(y, X) { const v = X.map((k) => ix[k]); const A = S.inverse(v.map((i) => v.map((j) => C[i][j]))); return A.map((row) => row.reduce((t, x, j) => t + x * C[ix[X[j]]][ix[y]], 0)); } // standardized
  };
  return R;
}
function matrix(names, cols, n, w) {
  const V = names.length, mean = new Float64Array(V), sd = new Float64Array(V), sw = w.reduce((t, x) => t + x, 0);
  for (let a = 0; a < V; a++) { let s = 0; for (let i = 0; i < n; i++) s += w[i] * cols[a][i]; mean[a] = s / sw; }
  const C = Array.from({ length: V }, () => new Float64Array(V));
  for (let a = 0; a < V; a++) for (let b = a; b < V; b++) {
    let s = 0; const x = cols[a], y = cols[b], ma = mean[a], mb = mean[b];
    for (let i = 0; i < n; i++) if (w[i]) s += w[i] * (x[i] - ma) * (y[i] - mb);
    C[a][b] = C[b][a] = s / sw;
  }
  for (let a = 0; a < V; a++) sd[a] = Math.sqrt(C[a][a] * sw / (sw - 1));
  for (let a = 0; a < V; a++) for (let b = 0; b < V; b++) if (a !== b) C[a][b] /= Math.sqrt(C[a][a] * C[b][b]);
  for (let a = 0; a < V; a++) C[a][a] = 1;
  return { C, sd };
}
// specs: { id: (R) => number }. Returns { id: { v, ci: [lo, hi], n } } (v on the full sample, the interval from REPS resamples).
function bootAll(rowsByName, specs, rng) {
  const names = Object.keys(rowsByName), n = rowsByName[names[0]].length, cols = names.map((k) => Float64Array.from(rowsByName[k]));
  const w = new Float64Array(n).fill(1), full = matrix(names, cols, n, w), ids = Object.keys(specs), out = {}, draws = {};
  for (const id of ids) { out[id] = { v: specs[id](makeR(names, full.C, full.sd)), n }; draws[id] = []; }
  for (let k = 0; k < REPS; k++) {
    w.fill(0); for (let i = 0; i < n; i++) w[rng.int(n)]++;
    const m = matrix(names, cols, n, w), R = makeR(names, m.C, m.sd);
    for (const id of ids) { const v = specs[id](R); if (Number.isFinite(v)) draws[id].push(v); }
  }
  for (const id of ids) out[id].ci = [S.quantile(draws[id], 0.025), S.quantile(draws[id], 0.975)];
  return out;
}
const tab = (rows, names) => { // rows with every name finite -> { name: array }
  const ok = rows.filter((r) => names.every((k) => Number.isFinite(r[k]))), o = {};
  for (const k of names) o[k] = ok.map((r) => r[k]);
  return o;
};
const est = (e) => ({ r: r3(e.v), ci: e.ci.map(r3), n: e.n });

// ---------- the analyses ----------
// One engine league (or the counterfactual): ratings -> statistics, statistics -> wOBA, ratings -> wOBA, the generation's links.
const OWN = { contact: ['zone_contact', 'whiff', 'k'], launch: ['la_sd', 'popup', 'sweet', 'pull'] };
const MV = ['la_sd', 'popup', 'sweet', 'bat_speed'];
function engineAnalysis(rows, rng, mlbMv) {
  const flat = rows.map((e) => Object.assign({}, e.ratings, e.m));
  const cols = tab(flat, [...RATINGS, ...STATS]), n = cols.woba.length, specs = {};
  for (const g of RATINGS) {
    const others = RATINGS.filter((x) => x !== g);
    for (const s of STATS) {
      specs[`${g}|${s}|raw`] = (R) => R.r(g, s);
      if (g !== 'rawPower') specs[`${g}|${s}|rp`] = (R) => R.p(g, s, ['rawPower']);
      specs[`${g}|${s}|oth`] = (R) => R.p(g, s, others);
    }
  }
  for (const g of RATINGS) { const others = RATINGS.filter((x) => x !== g); specs[`${g}|woba|beta`] = (R) => R.beta('woba', RATINGS)[RATINGS.indexOf(g)] * R.sd('woba') / R.sd(g) * 10 * 1000; } // wOBA points per +10 rating points, all six ratings together
  for (const s of STATS) if (s !== 'woba') {
    specs[`${s}|woba|raw`] = (R) => R.r(s, 'woba'); if (s !== 'bat_speed') specs[`${s}|woba|bs`] = (R) => R.p(s, 'woba', ['bat_speed']);
    if (s !== 'bat_speed') specs[`${s}|bat_speed`] = (R) => R.r(s, 'bat_speed');
    specs[`${s}|woba|slope`] = (R) => R.r(s, 'woba') * R.sd('woba') / R.sd(s) * 1000; // wOBA points per point of the statistic
    specs[`${s}|sd`] = (R) => R.sd(s);
  }
  for (const g of ['contact', 'launch']) for (const s of [...OWN[g], 'woba']) specs[`${g}|${s}|a10`] = (R) => R.beta(s, RATINGS)[RATINGS.indexOf(g)] * R.sd(s) / R.sd(g) * 10; // stat units per +10 rating points, the other five held
  for (let i = 0; i < RATINGS.length; i++) for (let j = i + 1; j < RATINGS.length; j++) specs[`${RATINGS[i]}|${RATINGS[j]}|gen`] = (R) => R.r(RATINGS[i], RATINGS[j]);
  specs['woba|sd'] = (R) => R.sd('woba');
  MV.forEach((s, i) => { specs[`mv|${s}`] = (R) => R.beta('woba', MV)[i] * R.sd('woba') / R.sd(s) * 1000; });
  // Launch's wOBA effect through la_sd, popup and sweet, per +10 rating points: its slope on each (others held) x the statistic's wOBA slope (engine's own, or MLB's).
  const LS = ['la_sd', 'popup', 'sweet'];
  specs['chain|launch|eng'] = (R) => LS.reduce((t, s, i) => t + R.beta(s, RATINGS)[RATINGS.indexOf('launch')] * R.sd(s) / R.sd('launch') * 10 * R.beta('woba', MV)[i] * R.sd('woba') / R.sd(s) * 1000, 0);
  if (mlbMv) specs['chain|launch|mlb'] = (R) => LS.reduce((t, s) => t + R.beta(s, RATINGS)[RATINGS.indexOf('launch')] * R.sd(s) / R.sd('launch') * 10 * mlbMv[s], 0);
  // Mediation (Launch, Contact): the rating's coefficient on wOBA with and without the statistics it moves.
  for (const g of ['contact', 'launch']) {
    specs[`${g}|med|without`] = (R) => R.beta('woba', RATINGS)[RATINGS.indexOf(g)];
    specs[`${g}|med|with`] = (R) => { const X = [...RATINGS, ...OWN[g]], b = R.beta('woba', X); return b[RATINGS.indexOf(g)]; };
  }
  const res = bootAll(cols, specs, rng);
  const sdOf = (s) => res[`${s}|sd`] ? res[`${s}|sd`].v : res['woba|sd'].v;
  return { n, res, sdOf, cols };
}
// Split-half reliability (Spearman-Brown) of a statistic over the same hitters; and the engine's distribution.
function reliability(rows, s) {
  const ok = rows.filter((e) => Number.isFinite(e.h[0][s]) && Number.isFinite(e.h[1][s]));
  return { sb: r3(S.spearmanBrown(S.corr(ok.map((e) => e.h[0][s]), ok.map((e) => e.h[1][s])))), n: ok.length };
}
const dist = (rows, s) => { const v = rows.map((e) => e.m[s]).filter(Number.isFinite); return v.length ? { n: v.length, mean: r3(S.mean(v)), sd: r3(S.sd(v)), p: Object.fromEntries(Object.entries(S.quantiles(v, [5, 50, 95])).map(([k, x]) => [k, r3(x)])) } : null; };

// The MLB side: statistic -> wOBA with and without bat speed held fixed, per season.
function mlbAnalysis(rows, rng) {
  const names = STATS.filter((s) => rows.every((e) => true) && rows.some((e) => Number.isFinite(e.m[s]))), specs = {};
  const cols = tab(rows.map((e) => e.m), names), n = cols.woba.length;
  for (const s of names) if (s !== 'woba') {
    specs[`${s}|woba|raw`] = (R) => R.r(s, 'woba'); specs[`${s}|woba|slope`] = (R) => R.r(s, 'woba') * R.sd('woba') / R.sd(s) * 1000; specs[`${s}|sd`] = (R) => R.sd(s);
    if (s !== 'bat_speed') specs[`${s}|woba|bs`] = (R) => R.p(s, 'woba', ['bat_speed']);
    if (s !== 'bat_speed') specs[`${s}|bat_speed`] = (R) => R.r(s, 'bat_speed');
  }
  if (MV.every((s) => names.includes(s))) MV.forEach((s, i) => { specs[`mv|${s}`] = (R) => R.beta('woba', MV)[i] * R.sd('woba') / R.sd(s) * 1000; });
  const res = bootAll(cols, specs, rng);
  return { n, res, dist: Object.fromEntries(names.map((s) => [s, dist(rows, s)])) };
}

// The counterfactual league: the same seeds with the generation's links set to zero (sandbox only).
function buildCounterfactual(dir, main) {
  const man = cache.manifest(main), years = Object.keys(man.seasons).sort(), seed = man.seasons[years[0]].seed;
  const load = require('../load'), orig = load.loadCore, ep = require.resolve('./engine');
  load.loadCore = function () { const B3 = orig.apply(this, arguments); B3.players.GEN.hitLinks = {}; return B3; };
  delete require.cache[ep];
  try { return require('./engine').exportSeasons({ seasons: years.length, seed, out: dir, say: console.log }); } finally { load.loadCore = orig; delete require.cache[ep]; }
}


// Hitters' ratings across the league (every non-pitcher in players-YYYY.json): the generation's own links, before any selection.
function generationLinks(dir, rng) {
  const rows = [];
  for (const f of fs.readdirSync(dir).filter((x) => /^players-\d+\.json$/.test(x)).sort()) {
    const P = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).players;
    for (const id in P) if (!/^(SP|RP|P)$/.test(P[id].pos) && P[id].ratings && RATINGS.every((k) => Number.isFinite(P[id].ratings[k]))) rows.push(P[id].ratings);
  }
  const cols = tab(rows, RATINGS), specs = {};
  for (let i = 0; i < RATINGS.length; i++) for (let j = i + 1; j < RATINGS.length; j++) specs[`${RATINGS[i]}|${RATINGS[j]}`] = (R) => R.r(RATINGS[i], RATINGS[j]);
  return { n: cols.contact.length, res: bootAll(cols, specs, rng) };
}
// One season's r and partial r with a Fisher interval (a check that no single league carries the result).
function bySeason(rows, g, s) {
  const out = {};
  for (const y of [...new Set(rows.map((e) => e.year))].sort()) {
    const sub = rows.filter((e) => e.year === y && Number.isFinite(e.m[s])), n = sub.length;
    const x = sub.map((e) => e.ratings[g]), v = sub.map((e) => e.m[s]), oth = sub.map((e) => RATINGS.filter((k) => k !== g).map((k) => e.ratings[k]));
    const r = S.corr(x, v), pr = S.partial(x, v, oth), z = (q, df) => [Math.tanh(Math.atanh(q) - 1.96 / Math.sqrt(df)), Math.tanh(Math.atanh(q) + 1.96 / Math.sqrt(df))];
    out[y] = { n, raw: { r: r3(r), ci: z(r, n - 3).map(r3) }, oth: { r: r3(pr), ci: z(pr, n - 8).map(r3) } };
  }
  return out;
}

// Everything the output needs, from the caches. o: { cache, mlb, cf }.
async function compute(o, rng) {
  const D = { mlb: {} }, t0 = Date.now(), say = (m) => console.log(m + ' (' + Math.round((Date.now() - t0) / 1000) + ' s)');
  for (const y of [2025, 2024, 2026]) { D.mlb[y] = { rows: mlbRows(o.mlb, y) }; D.mlb[y].a = mlbAnalysis(D.mlb[y].rows, rng); say('MLB ' + y + ': ' + D.mlb[y].a.n); }
  const m25 = D.mlb[2025].a, mv = m25.res['mv|la_sd'] ? { la_sd: m25.res['mv|la_sd'].v, popup: m25.res['mv|popup'].v, sweet: m25.res['mv|sweet'].v } : null;
  D.eng = await engineRows(o.cache); D.engA = engineAnalysis(D.eng.rows, rng, mv); say('engine: ' + D.engA.n + ' hitter-seasons');
  D.rel = Object.fromEntries(STATS.map((s) => [s, reliability(D.eng.rows, s)]));
  D.gen = generationLinks(o.cache, rng); D.season = { contact: bySeason(D.eng.rows, 'contact', 'woba'), launch: bySeason(D.eng.rows, 'launch', 'woba') };
  if (o.cf) {
    if (!fs.existsSync(path.join(o.cf, 'manifest.json'))) { fs.mkdirSync(o.cf, { recursive: true }); buildCounterfactual(o.cf, o.cache); }
    D.cf = await engineRows(o.cf); D.cfA = engineAnalysis(D.cf.rows, rng, mv); D.cfGen = generationLinks(o.cf, rng); say('counterfactual: ' + D.cfA.n);
  }
  D.mv = mv; D.engPlayers = { n: D.gen.n };
  return D;
}

// ---------- the output ----------
const cell = (a, k) => (a && a.res[k] ? est(a.res[k]) : null);
const fmt = (e, d) => (e ? f2(e.r) + (d === false ? '' : ' [' + f2(e.ci[0]) + ', ' + f2(e.ci[1]) + ']') : 'n/a');
const val = (a, k) => (a && a.res[k] ? a.res[k].v : NaN);
const unit = (a, k) => { const e = a && a.res[k]; return e ? { v: r3(e.v), ci: e.ci.map(r3), n: e.n } : null; };

function stageVerdicts(D) { // the pre-registered rule (Claude's default, written before the run; see the brief)
  const A = D.engA, M = D.mlb[2025].a, C = D.cfA, out = {};
  const mainStat = { contact: 'zone_contact', launch: 'la_sd' };
  for (const g of ['contact', 'launch']) {
    const s = mainStat[g];
    const phys = Math.abs(val(A, `${g}|${s}|oth`)), mlbR = val(M, `${s}|woba|bs`), engR = val(A, `${s}|woba|bs`);
    const eng = engR * Math.sign(mlbR), mlb = Math.abs(mlbR); // the engine's value link on MLB's side of zero
    const shift = C ? val(C, `${g}|woba|raw`) - val(A, `${g}|woba|raw`) : NaN;
    const weak = { physics: phys < 0.5, value: eng < 0.67 * mlb, generation: Number.isFinite(shift) ? Math.abs(shift) >= 0.10 : null };
    const flagged = Object.keys(weak).filter((k) => weak[k]);
    out[g] = { stat: s, phys, eng, mlb, shift, weak, flagged, verdict: weak.generation === null ? 'inconclusive' : flagged.length === 1 ? 'pass' : 'inconclusive' };
  }
  return out;
}

function build(D, o, meta) {
  const A = D.engA, C = D.cfA, M = D.mlb, M25 = M[2025].a, SV = stageVerdicts(D);
  const pop = (id, unit, filter, n) => ({ id, unit, filter, n });
  const populations = [
    pop('eng', 'batter-season', 'the engine, ' + Object.keys(D.season.contact).length + ' generated leagues (seeds from A5), 250+ PA, ratings joined', A.n),
    pop('eng_hitters', 'hitter (non-pitcher player)', 'every non-pitcher in the same leagues, before any PA filter', D.gen.n),
    pop('cf', 'batter-season', 'the same seeds with the generation links GEN.hitLinks = {} (sandbox), 250+ PA', C.n),
    pop('cf_hitters', 'hitter (non-pitcher player)', 'every non-pitcher in the counterfactual leagues', D.cfGen.n),
    pop('mlb24', 'batter-season', "Savant leaderboard 2024, 250+ PA, bat speed joined", M[2024].a.n),
    pop('mlb25', 'batter-season', "Savant leaderboard 2025, 250+ PA, bat speed joined, launch-angle SD from the pitch cache", M25.n),
    pop('mlb26', 'batter-season', "Savant leaderboard 2026, 250+ PA, bat speed joined", M[2026].a.n)];
  const metrics = {};
  for (const st of STATS) metrics[st] = { def: LABEL[st] + (st === 'woba' ? ' (FanGraphs weights; wRC+ is linear in it)' : ''), pop: 'eng', dist: dist(D.eng.rows, st), rel: { half: D.rel[st] }, cf: dist(D.cf.rows, st), mlb25: M25.dist[st] };
  const ratingRows = (a, g) => STATS.map((st) => ({ y: st, raw: cell(a, `${g}|${st}|raw`), rp: g === 'rawPower' ? null : cell(a, `${g}|${st}|rp`), oth: cell(a, `${g}|${st}|oth`),
    oth_disattenuated: D.rel[st].sb > 0 ? r3(val(a, `${g}|${st}|oth`) / Math.sqrt(D.rel[st].sb)) : null, rel_sb: D.rel[st].sb, n: a.n }));
  const relations = [];
  for (const g of ['contact', 'launch', 'rawPower', 'timing']) relations.push({ id: 'rating_stat_' + g, method: 'Pearson r, partial r holding Raw Power (rp) and holding the other five hitting ratings (oth); bootstrap 95% intervals, ' + REPS + ' resamples of the table', pop: 'eng', n: A.n, rows: ratingRows(A, g) });
  for (const g of ['contact', 'launch']) relations.push({ id: 'rating_stat_cf_' + g, method: 'the same on the counterfactual leagues (generation links zero)', pop: 'cf', n: C.n, rows: ratingRows(C, g) });
  const chain = (a, id, popId) => ({ id, method: 'r of the statistic with wOBA, raw and holding bat speed (bs), slope in wOBA points per point of the statistic, SD across hitters, r with bat speed', pop: popId, n: a.n,
    rows: STATS.filter((st) => st !== 'woba' && a.res[`${st}|woba|raw`]).map((st) => ({ x: st, raw: cell(a, `${st}|woba|raw`), bs: cell(a, `${st}|woba|bs`), r_bat_speed: cell(a, `${st}|bat_speed`), slope: unit(a, `${st}|woba|slope`), sd: unit(a, `${st}|sd`), n: a.n })) });
  relations.push(chain(A, 'stat_woba_eng', 'eng'), chain(C, 'stat_woba_cf', 'cf'), chain(M[2024].a, 'stat_woba_mlb24', 'mlb24'), chain(M25, 'stat_woba_mlb25', 'mlb25'), chain(M[2026].a, 'stat_woba_mlb26', 'mlb26'));
  relations.push({ id: 'rating_woba', method: 'r with wOBA raw and holding the other five ratings; wOBA points per +10 rating points with all six in one regression (beta10); engine and counterfactual', pop: 'eng', n: A.n,
    rows: RATINGS.map((g) => ({ rating: g, raw: cell(A, `${g}|woba|raw`), oth: cell(A, `${g}|woba|oth`), beta10: unit(A, `${g}|woba|beta`), raw_cf: cell(C, `${g}|woba|raw`), oth_cf: cell(C, `${g}|woba|oth`), beta10_cf: unit(C, `${g}|woba|beta`), n: A.n, n_cf: C.n })) });
  const genRows = (G, n, pid) => Object.keys(G.res).map((k) => ({ pair: k.replace('|', ' x '), r: r3(G.res[k].v), ci: G.res[k].ci.map(r3), n, pop: pid }));
  relations.push({ id: 'generation_eng', method: 'rating x rating Pearson r over every non-pitcher (the generation links, before selection)', pop: 'eng_hitters', n: D.gen.n, rows: genRows(D.gen, D.gen.n, 'eng_hitters') });
  relations.push({ id: 'generation_cf', method: 'the same with the links set to zero', pop: 'cf_hitters', n: D.cfGen.n, rows: genRows(D.cfGen, D.cfGen.n, 'cf_hitters') });
  relations.push({ id: 'zone_contact_x_bat_speed', method: 'r of zone contact % with bat speed, per population', pop: 'eng', n: A.n, rows: [
    { pop: 'eng', r: cell(A, 'zone_contact|bat_speed'), n: A.n }, { pop: 'cf', r: cell(C, 'zone_contact|bat_speed'), n: C.n },
    { pop: 'mlb24', r: cell(M[2024].a, 'zone_contact|bat_speed'), n: M[2024].a.n }, { pop: 'mlb25', r: cell(M25, 'zone_contact|bat_speed'), n: M25.n }, { pop: 'mlb26', r: cell(M[2026].a, 'zone_contact|bat_speed'), n: M[2026].a.n }] });
  relations.push({ id: 'launch_chain', method: 'Launch: its slope on each statistic per +10 rating points (all six ratings held); the statistic in a regression of wOBA on LA SD, popup %, sweet-spot % and bat speed (wOBA points per point); the chain = sum of slope x value for the three; MLB-valued uses MLB 2025 values (a point estimate: its own interval is not carried)', pop: 'eng', n: A.n, rows: [
    ...['la_sd', 'popup', 'sweet', 'pull'].map((st) => ({ stat: st, a10: unit(A, `launch|${st}|a10`), value_eng: unit(A, `mv|${st}`), value_mlb25: unit(M25, `mv|${st}`), n: A.n, n_mlb25: M25.n })),
    { stat: 'chain', eng: unit(A, 'chain|launch|eng'), mlb_valued: unit(A, 'chain|launch|mlb'), beta10_total: unit(A, 'launch|woba|beta'), n: A.n }] });
  relations.push({ id: 'mediation', method: "standardized coefficient of the rating on wOBA (six ratings), without and with the statistics it moves (Contact: zone contact, whiff, K %; Launch: LA SD, popup, sweet, pull)", pop: 'eng', n: A.n, rows: ['contact', 'launch'].map((g) => ({ rating: g, without: unit(A, `${g}|med|without`), with: unit(A, `${g}|med|with`), n: A.n })) });
  relations.push({ id: 'by_season', method: 'r of the rating with wOBA within each generated league (Fisher 95% intervals); raw and holding the other five', pop: 'eng', n: A.n, rows: ['contact', 'launch'].flatMap((g) => Object.entries(D.season[g]).map(([y, v]) => ({ rating: g, league: +y, raw: v.raw, oth: v.oth, n: v.n }))) });
  const rule = { physics: 'weak if the rating\'s partial r (other five held) with its main own-stat is below 0.5 in absolute value', value: "weak if the engine's r of the own-stat with wOBA holding bat speed is below 0.67 times MLB 2025's on MLB's side of zero", generation: "weak if setting the generation links to zero moves the rating's raw r with wOBA by 0.10 or more (same seeds)" };
  const gates = ['contact', 'launch'].map((g) => ({ id: 'G-E2-' + g.toUpperCase(), question: 'Where is ' + g + "'s weak link: physics, value chain or generation?", rule: 'A stage is flagged when: physics ' + rule.physics + '; value ' + rule.value + '; generation ' + rule.generation + '. Verdict pass when exactly one stage is flagged (located), inconclusive otherwise.',
    value: r3(SV[g].shift), ci: [r3(SV[g].shift), r3(SV[g].shift)], n: A.n, season: 'engine leagues pooled', verdict: SV[g].verdict, replicated: null,
    detail: { stat: SV[g].stat, physics_partial_r: r3(SV[g].phys), engine_value_r_bs: r3(SV[g].eng), mlb25_value_r_bs: r3(SV[g].mlb), generation_shift_raw_r: r3(SV[g].shift), flagged: SV[g].flagged, n: A.n, n_mlb25: M25.n, n_cf: C.n },
    consequence: SV[g].flagged.length ? 'located in: ' + SV[g].flagged.join(', ') : 'no stage flagged by the rule; see the brief' }));
  const targets = [
    { id: 'L1.contact.zone_contact_x_bat_speed', layer: 1, rating: 'contact / raw_power', kind: 'relation', stat: 'r of zone contact with bat speed, MLB 2024 / 2025 / 2026', value: [r3(val(M[2024].a, 'zone_contact|bat_speed')), r3(val(M25, 'zone_contact|bat_speed')), r3(val(M[2026].a, 'zone_contact|bat_speed'))], n: [M[2024].a.n, M25.n, M[2026].a.n] },
    { id: 'L1.contact.zone_contact_woba_given_bat_speed', layer: 1, rating: 'contact', kind: 'relation', stat: 'partial r of zone contact with wOBA holding bat speed, MLB 2024 / 2025 / 2026', value: [r3(val(M[2024].a, 'zone_contact|woba|bs')), r3(val(M25, 'zone_contact|woba|bs')), r3(val(M[2026].a, 'zone_contact|woba|bs'))], n: [M[2024].a.n, M25.n, M[2026].a.n] },
    { id: 'L1.launch.la_sd_value', layer: 1, rating: 'launch', kind: 'slope', stat: 'wOBA points per degree of LA SD with popup %, sweet-spot % and bat speed held, MLB 2025', value: r3(val(M25, 'mv|la_sd')), ci: M25.res['mv|la_sd'].ci.map(r3), per: 'degree', n: M25.n }];
  return { populations, metrics, relations, gates, targets, SV };
}

async function run(o) {
  if (!o.mlb) throw new Error('E2: pass --mlb=FOLDER (the MLB leaderboards and the 2025 tables)');
  const rng = require('../load').loadCore().rng.create(SEED), fsx = require('fs');
  const D = await compute(o, rng), B = build(D, o);
  const man = cache.manifest(o.cache), t = Math.round((Date.now() - o.t0) / 1000);
  const obj = { schema: 'b3-audit/1', packet: 'E2', title: "The engine's Contact and Launch", built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js ' + o.argv.join(' ') },
    inputs: { sets: ['engine (A5)', 'lb 2024-2026', 'sc2025 (tables, launch-angle SD)'], manifest: cache.manifestHash(o.cache), cf_manifest: o.cf ? cache.manifestHash(o.cf) : null, mlb_release_manifest: o.release || null, seed: SEED, reps: REPS, engine_seasons: Object.keys(man.seasons).length },
    populations: B.populations, metrics: B.metrics, relations: B.relations, tables: [], targets: B.targets, gates: B.gates, notes: ['E2 has no pre-registered gate in plan 4.4; the two gates here are diagnostic rules fixed before the run (Claude\'s default).'] };
  const brief = require('./E2brief').text(D, B, obj, t);
  const w = require('./report').write('E2', obj, brief);
  console.log('wrote ' + path.relative(path.join(__dirname, '..', '..', '..'), w.json) + ' and the brief; contact: ' + B.SV.contact.verdict + ' (' + B.SV.contact.flagged + '), launch: ' + B.SV.launch.verdict + ' (' + B.SV.launch.flagged + ')');
}
module.exports = { run, build, stageVerdicts, cell, fmt, val, unit, compute, engineRows, mlbRows, engineAnalysis, mlbAnalysis, reliability, dist, buildCounterfactual, bootAll, generationLinks, bySeason, est, STATS, RATINGS, LABEL, OWN, SEED, REPS, MIN_PA, f2, r3 };
