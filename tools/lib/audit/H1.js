// Packet H1: the variance ladder (docs/overhaul/phase1-packets.md Wave 4; plan sections 4.3 (H1 row), 4.4 (G-HZN), 6).
// node tools/audit.js run H1 --cache=CACHE --engine=ECACHE   (run tables first: the selection check reuses X4's ladder)
// Writes tools/lib/audit/out/H1.json and docs/overhaul/briefs/H1.md (H1brief.js); the raw results also go to CACHE/H1-raw.json,
// so `node tools/lib/audit/H1brief.js CACHE` rebuilds the outputs without rerunning. The three added tests are in H1x.js.
// Nameless: variances, shares, slopes and counts only.
//
// THE RULES (Claude's defaults, fixed and committed before any number of this packet was computed):
// Populations: pitcher-seasons with 250+ batters faced, batter-seasons with 250+ PA (plan 4.1). MLB 2025 against the engine's first
//   cached season (2027, seed 7), the same code; the engine's second season (2028, seed 8) beside it as the engine's own replicate.
// Units: pitchers: CSW % (per pitch: called strike or whiff), whiff % (per swing, bunts out), xwOBA against (per PA), wOBA against
//   (per PA, MLB 2025's mean woba_value by event, so the engine gets the same weights; the engine has no xwOBA, so its xwOBA row is
//   its wOBA), runs (per PA: runs scored from the PA's first pitch to the next PA's first pitch). Batters: xwOBA, wOBA, K % (per PA).
// Horizons (chunk -> parent): pitch (one pitch -> player-season), PA (-> player-season), half-inning (the pitcher's part of one
//   inning -> the pitcher's game), 2-3 innings (innings 1-3, 4-6, 7+ of one pitcher-game -> the pitcher's game), game (player-game
//   -> player-season), month (player-month -> player-season), season (player-season -> the league). Batters: PA, game, month, season
//   (a batter has about one PA a half-inning). Centering the half-inning and 2-3-inning chunks on the game takes the day's state
//   (Condition, H2's) out of them, so they measure clustering inside a game.
// Variance: V = sum_c n_c (m_c - m_parent)^2 / sum_c n_c over chunks whose parent has 2+ chunks (n_c events, m_c the chunk's mean).
//   Expected V: the mean over 200 draws (B3.rng, seeded) of the same V with every event redrawn from the player's own season events
//   (sub-season horizons: chance around each player's season rate) or from the league's events (season: chance around one rate).
//   Excess share = 1 - expected / observed (an ICC at the chunk's size). Interval: cluster bootstrap over players, 1000 resamples.
// Autocorrelation: the pitcher's half-innings within a game, each minus the game's rate, in inning order: lag 1 (games with 3+
//   half-innings) for the half-inning, lags 1 and 2 averaged (games with 4+) for 2-3 innings; null: the half-innings shuffled
//   within each game, 200 shuffles; p = (1 + shuffles >= observed) / 201 (one-sided: clustering).
// G-HZN, per horizon (half-inning, 2-3 innings), primary unit pitchers' CSW % (the densest pitcher-only process measure; the other
//   units are description): PASS if MLB 2025's excess share exceeds the engine's (2027) by >= 0.02 absolute AND MLB 2025's
//   autocorrelation beats the shuffle null at p < 0.01 (plan 4.4); FAIL otherwise; INCONCLUSIVE if fewer than 150 pitchers.
//   The 2026 replication is H4's (replicated: null here).
// Runs per half-inning: P(0), P(1), P(2), P(3+), mean, variance; MLB rebuilt from the base-out states (no score column in the MLB
//   cache): runs between two pitches = runners on + (1 if a new PA) - runners on next - outs added; the half's last play: a home run
//   scores everyone; a walk-off (bottom 9+, the game's last half, a non-out event) scores 1; otherwise (3 outs)
//   round(delta_run_exp + RE(bases, outs, count)), clipped to 0..runners on, RE = the mean rest-of-half runs by state (two passes).
//   Checks: MLB's runs a team-game against Baseball-Reference's (bref_bat.html, 4.45 in 2025); the same rebuild on the engine
//   (without delta_run_exp) against its exact scores.
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('./cache');
const report = require('./report');

const SEED = 20261216, DRAWS = 200, REPS = 1000, SHUF = 200, MIN_BF = 250, MIN_PA = 250, NMIN = 150, EXCESS = 0.02, P_MAX = 0.01;
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const OUTEV = /out|double_play|triple_play|strikeout|caught_stealing|pickoff|sac_bunt/;
const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'batter', 'pitcher', 'outs_when_up', 'on_1b', 'on_2b', 'on_3b',
  'balls', 'strikes', 'description', 'events', 'whiff', 'swing', 'bunt', 'woba_value', 'woba_denom', 'estimated_woba_using_speedangle', 'inplay', 'delta_run_exp', 'bat_score', 'post_bat_score'];
const HZ = { pitch: 'pitch', pa: 'PA', half: 'half-inning', short: '2-3 innings', game: 'game', month: 'month', season: 'season' };
const fin = Number.isFinite;

// ---- one season of one cache into rows, with runs per pitch ----
async function gather(dir, year) {
  const R = [];
  await cache.each(dir, (r) => { R.push(r); }, { years: [year], cols: COLS });
  const n = R.length, run = new Float64Array(n), exact = new Float64Array(n), rb = new Float64Array(n), on = (r) => (r.on_1b !== null) + (r.on_2b !== null) + (r.on_3b !== null);
  const halves = []; for (let a = 0; a < n;) { let b = a + 1; while (b < n && R[b].game_pk === R[a].game_pk && R[b].inning === R[a].inning && R[b].inning_topbot === R[a].inning_topbot) b++; halves.push([a, b]); a = b; }
  let neg = 0;
  for (const [a, b] of halves) for (let j = a; j < b - 1; j++) { const x = on(R[j]) + (R[j + 1].at_bat_number !== R[j].at_bat_number ? 1 : 0) - on(R[j + 1]) - (R[j + 1].outs_when_up - R[j].outs_when_up); if (x < 0) neg++; run[j] = Math.max(0, x); }
  const st = (r) => (((r.on_1b !== null) * 1 + (r.on_2b !== null) * 2 + (r.on_3b !== null) * 4) * 3 + Math.min(2, r.outs_when_up)) * 12 + Math.min(3, r.balls) * 3 + Math.min(2, r.strikes);
  const kind = halves.map(([a, b], h) => { const r = R[b - 1], last = h === halves.length - 1 || R[halves[h + 1][0]].game_pk !== r.game_pk;
    return r.events === 'home_run' ? 'hr' : r.inning_topbot === 'Bot' && r.inning >= 9 && last && r.events && !OUTEV.test(r.events) ? 'walkoff' : 'out3'; });
  const lastRuns = (h, RE) => { const [, b] = halves[h], r = R[b - 1]; if (kind[h] === 'hr') return on(r) + 1; if (kind[h] === 'walkoff') return 1;
    return RE && fin(r.delta_run_exp) ? Math.max(0, Math.min(on(r), Math.round(r.delta_run_exp + RE[st(r)]))) : 0; };
  halves.forEach((hv, h) => { run[hv[1] - 1] = lastRuns(h, null); });
  for (let pass = 0; pass < 2; pass++) { // RE(bases, outs, count): mean rest-of-half runs, halves that cannot walk off
    const s = new Float64Array(288), c = new Float64Array(288);
    for (const [a, b] of halves) { if (R[a].inning_topbot === 'Bot' && R[a].inning >= 9) continue; let rest = 0; for (let j = b - 1; j >= a; j--) { rest += run[j]; s[st(R[j])] += rest; c[st(R[j])]++; } }
    const RE = Array.from(s, (v, k) => (c[k] ? v / c[k] : 0)); halves.forEach((hv, h) => { run[hv[1] - 1] = lastRuns(h, RE); });
  }
  const hasScore = R.length && R[0].bat_score !== null;
  for (let j = 0; j < n; j++) { exact[j] = hasScore ? R[j].post_bat_score - R[j].bat_score : NaN; rb[j] = run[j]; }
  if (hasScore) { halves.forEach(([, b], h) => { rb[b - 1] = kind[h] === 'out3' ? 0 : lastRuns(h, null); }); for (let j = 0; j < n; j++) run[j] = exact[j]; }
  return { R, run, rb, exact, halves, kind, neg, hasScore, year };
}

// MLB 2025's wOBA weights: mean woba_value by event among PA with woba_denom 1 (events with denominator share >= 0.5)
function weights(D) {
  const m = {}; for (const r of D.R) if (r.events && !NOT_PA.test(r.events)) { const e = (m[r.events] = m[r.events] || [0, 0, 0]); e[0]++; if (r.woba_denom === 1) { e[1]++; e[2] += r.woba_value || 0; } }
  return Object.fromEntries(Object.entries(m).filter(([, e]) => e[1] >= 0.5 * e[0]).map(([k, e]) => [k, e[2] / e[1]]));
}

// ---- events per unit: y, player, and the chunk keys ----
function events(D, W) {
  const P = { csw: [], whiff: [], woba: [], xwoba: [], runs: [] }, B = { woba: [], xwoba: [], k: [] }, R = D.R;
  let paRuns = 0;
  for (let j = 0; j < R.length; j++) {
    const r = R[j], mo = +r.game_date.slice(5, 7), g = r.game_pk, base = { p: r.pitcher, b: r.batter, g, inn: r.inning, mo, pa: g * 200 + r.at_bat_number };
    if (j === 0 || R[j - 1].at_bat_number !== r.at_bat_number || R[j - 1].game_pk !== g) paRuns = 0;
    paRuns += D.run[j];
    P.csw.push([r.description === 'called_strike' || r.whiff === 1 ? 1 : 0, base]);
    if (r.swing === 1 && !r.bunt) P.whiff.push([r.whiff === 1 ? 1 : 0, base]);
    if (!r.events || NOT_PA.test(r.events)) continue;
    P.runs.push([paRuns, base]); B.k.push([/strikeout/.test(r.events) ? 1 : 0, base]);
    if (W[r.events] === undefined) continue;
    const w = W[r.events], xw = r.inplay === 1 && fin(r.estimated_woba_using_speedangle) ? r.estimated_woba_using_speedangle : w;
    P.woba.push([w, base]); P.xwoba.push([D.hasScore ? w : xw, base]); B.woba.push([w, base]); B.xwoba.push([D.hasScore ? w : xw, base]);
  }
  return { P, B };
}
function qualified(D, W) { const bf = new Map(), pa = new Map(); for (const r of D.R) if (r.events && !NOT_PA.test(r.events)) { bf.set(r.pitcher, (bf.get(r.pitcher) || 0) + 1); pa.set(r.batter, (pa.get(r.batter) || 0) + 1); }
  return { pit: new Set([...bf].filter(([, v]) => v >= MIN_BF).map(([k]) => k)), bat: new Set([...pa].filter(([, v]) => v >= MIN_PA).map(([k]) => k)) }; }

// ---- the ladder for one unit: list of [y, base] for qualified players; side 'p' or 'b' ----
function unitLadder(list, side, hzs, rng) {
  const n = list.length, y = new Float64Array(n), pl = new Int32Array(n), pid = new Map();
  list.forEach(([v, b], i) => { y[i] = v; const id = side === 'p' ? b.p : b.b; let k = pid.get(id); if (k === undefined) { k = pid.size; pid.set(id, k); } pl[i] = k; });
  const NP = pid.size, order = Int32Array.from({ length: n }, (_, i) => i).sort((a, b) => pl[a] - pl[b]), start = new Int32Array(NP + 1);
  for (let i = 0; i < n; i++) start[pl[i] + 1]++; for (let p = 0; p < NP; p++) start[p + 1] += start[p];
  const H = hzs.map((h) => { // chunk ids, parents, counts
    const ck = new Map(), pk = new Map(), chunk = new Int32Array(n), par = [], cpl = [];
    list.forEach(([, b], i) => { const p = pl[i], blk = Math.min(2, Math.floor((b.inn - 1) / 3));
      const key = h === 'pitch' ? i : h === 'pa' ? b.pa : h === 'half' ? (b.g * 20 + Math.min(19, b.inn)) * 4096 + p : h === 'short' ? (b.g * 3 + blk) * 4096 + p : h === 'game' ? b.g * 4096 + p : h === 'month' ? p * 13 + b.mo : p;
      const pkey = h === 'half' || h === 'short' ? b.g * 4096 + p : h === 'season' ? 0 : p;
      let c = ck.get(key); if (c === undefined) { c = ck.size; ck.set(key, c); let q = pk.get(pkey); if (q === undefined) { q = pk.size; pk.set(pkey, q); } par.push(q); cpl.push(p); } chunk[i] = c; });
    const NC = ck.size, cn = new Float64Array(NC), pn = new Float64Array(pk.size), pc = new Int32Array(pk.size);
    for (let i = 0; i < n; i++) cn[chunk[i]]++; for (let c = 0; c < NC; c++) { pn[par[c]] += cn[c]; pc[par[c]]++; }
    let used = 0, w = 0; for (let c = 0; c < NC; c++) if (pc[par[c]] >= 2) { used++; w += cn[c]; }
    return { h, chunk, par: Int32Array.from(par), cpl: Int32Array.from(cpl), cn, pn, pc, NC, used, size: w / used, league: h === 'season' };
  });
  const V = (yy, Hh, num) => { const cs = new Float64Array(Hh.NC), ps = new Float64Array(Hh.pn.length); num.fill(0);
    for (let i = 0; i < n; i++) cs[Hh.chunk[i]] += yy[i]; for (let c = 0; c < Hh.NC; c++) ps[Hh.par[c]] += cs[c];
    for (let c = 0; c < Hh.NC; c++) { const q = Hh.par[c]; if (Hh.pc[q] < 2) continue; const d = cs[c] / Hh.cn[c] - ps[q] / Hh.pn[q]; num[Hh.cpl[c]] += Hh.cn[c] * d * d; } };
  const obs = H.map(() => new Float64Array(NP)), sim = H.map(() => new Float64Array(NP)), den = H.map((Hh) => { const d = new Float64Array(NP); for (let c = 0; c < Hh.NC; c++) if (Hh.pc[Hh.par[c]] >= 2) d[Hh.cpl[c]] += Hh.cn[c]; return d; });
  H.forEach((Hh, k) => V(y, Hh, obs[k]));
  const yo = new Float64Array(n), yl = new Float64Array(n), tmp = new Float64Array(NP);
  for (let d = 0; d < DRAWS; d++) {
    for (let i = 0; i < n; i++) { const p = pl[i], s = start[p]; yo[i] = y[order[s + rng.int(start[p + 1] - s)]]; yl[i] = y[rng.int(n)]; }
    H.forEach((Hh, k) => { V(Hh.league ? yl : yo, Hh, tmp); for (let p = 0; p < NP; p++) sim[k][p] += tmp[p] / DRAWS; });
  }
  const mean = y.reduce((s, v) => s + v, 0) / n;
  const rows = H.map((Hh, k) => { const O = obs[k].reduce((s, v) => s + v, 0), E = sim[k].reduce((s, v) => s + v, 0), Dn = den[k].reduce((s, v) => s + v, 0);
    const bs = []; for (let r = 0; r < REPS; r++) { let o = 0, e = 0; for (let i = 0; i < NP; i++) { const p = rng.int(NP); o += obs[k][p]; e += sim[k][p]; } bs.push(1 - e / o); }
    const srt = bs.slice().sort((a, b) => a - b);
    return { horizon: Hh.h, obs_var: O / Dn, exp_var: E / Dn, share: 1 - E / O, ci: [srt[Math.floor(0.025 * REPS)], srt[Math.floor(0.975 * REPS)]], boot: bs, n_chunks: Hh.used, chunk_size: Hh.size, n_players: NP }; });
  return { n, mean, players: NP, rows, H, y };
}

// ---- autocorrelation of the pitcher's half-innings within a game (from the half horizon's chunks) ----
function autocorr(L, rng) {
  const Hh = L.H.find((h) => h.h === 'half'), cs = new Float64Array(Hh.NC); for (let i = 0; i < L.n; i++) cs[Hh.chunk[i]] += L.y[i];
  const games = new Map(); for (let c = 0; c < Hh.NC; c++) { const q = Hh.par[c]; if (!games.has(q)) games.set(q, []); games.get(q).push(c); } // chunk ids are in first-seen (inning) order
  const G = [...games.values()].filter((g) => g.length >= 3).map((g) => { const tot = g.reduce((s, c) => s + cs[c], 0) / g.reduce((s, c) => s + Hh.cn[c], 0); return Float64Array.from(g, (c) => cs[c] / Hh.cn[c] - tot); });
  const stat = (arrs) => { let s0 = 0, s1 = 0, t0 = 0, t2 = 0; for (const d of arrs) { let a = 0, b = 0; for (let k = 0; k < d.length; k++) { a += d[k] * d[k]; if (k + 1 < d.length) b += d[k] * d[k + 1]; }
      s0 += a; s1 += b; if (d.length >= 4) { let c2 = 0; for (let k = 0; k + 2 < d.length; k++) c2 += d[k] * d[k + 2]; let bb = 0; for (let k = 0; k + 1 < d.length; k++) bb += d[k] * d[k + 1]; t0 += a; t2 += (bb + c2) / 2; } }
    return [s1 / s0, t2 / t0]; };
  const o = stat(G), ge = [0, 0], nulls = [[], []];
  for (let s = 0; s < SHUF; s++) { const sh = G.map((d) => { const x = Float64Array.from(d); for (let k = x.length - 1; k > 0; k--) { const j = rng.int(k + 1); const t = x[k]; x[k] = x[j]; x[j] = t; } return x; }); const v = stat(sh); for (let k = 0; k < 2; k++) { nulls[k].push(v[k]); if (v[k] >= o[k]) ge[k]++; } }
  const mn = (a) => a.reduce((s, v) => s + v, 0) / a.length;
  return { half: { r: o[0], null_mean: mn(nulls[0]), p: (1 + ge[0]) / (SHUF + 1), n_games: G.length }, short: { r: o[1], null_mean: mn(nulls[1]), p: (1 + ge[1]) / (SHUF + 1), n_games: G.filter((d) => d.length >= 4).length }, n: G.length };
}

function halfRuns(D, key) { // runs per half-inning (team): the distribution
  const v = D.halves.map(([a, b]) => { let s = 0; for (let j = a; j < b; j++) s += D[key][j]; return s; }), n = v.length, m = v.reduce((s, x) => s + x, 0) / n;
  const P = [0, 1, 2].map((k) => v.filter((x) => x === k).length / n).concat([v.filter((x) => x >= 3).length / n]);
  return { n, mean: m, var: v.reduce((s, x) => s + (x - m) ** 2, 0) / (n - 1), p0: P[0], p1: P[1], p2: P[2], p3plus: P[3], vals: v, games: new Set(D.R.map((r) => r.game_pk)).size };
}

async function side(dir, year, W, rng, say) {
  const D = await gather(dir, year), q = qualified(D), E = events(D, W || weights(D)), t = Date.now(), out = { year, pitches: D.R.length, neg_transitions: D.neg, units: {} };
  const PH = ['pitch', 'pa', 'half', 'short', 'game', 'month', 'season'];
  for (const [u, list] of Object.entries(E.P)) { const L = unitLadder(list.filter(([, b]) => q.pit.has(b.p)), 'p', u === 'csw' || u === 'whiff' ? PH : PH.slice(1), rng); out.units['pit_' + u] = { n: L.n, mean: L.mean, players: L.players, rows: L.rows, ac: autocorr(L, rng) }; }
  for (const [u, list] of Object.entries(E.B)) { const L = unitLadder(list.filter(([, b]) => q.bat.has(b.b)), 'b', ['pa', 'game', 'month', 'season'], rng); out.units['bat_' + u] = { n: L.n, mean: L.mean, players: L.players, rows: L.rows }; }
  out.runs = halfRuns(D, 'run'); out.rgame = out.runs.mean * out.runs.n / (2 * out.runs.games);
  if (D.hasScore) { const rb = halfRuns(D, 'rb'); out.rebuild = { n: rb.n, exact_share: rb.vals.filter((x, i) => x === out.runs.vals[i]).length / rb.n, runs_ratio: rb.mean / out.runs.mean }; }
  out.halfKinds = { hr: D.kind.filter((k) => k === 'hr').length, walkoff: D.kind.filter((k) => k === 'walkoff').length, out3: D.kind.filter((k) => k === 'out3').length };
  say(year + ': ' + D.R.length + ' pitches, ' + ((Date.now() - t) / 1000).toFixed(0) + ' s of ladders; runs a team-game ' + out.rgame.toFixed(3));
  return { out, W: W || weights(D) };
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = (s) => console.log('  ' + s), t0 = Date.now();
  if (!o.engine) throw new Error('H1 needs --engine=ECACHE (the same code on the engine)');
  const mlb = await side(o.cache, 2025, null, rng, say), W = mlb.W;
  const eng = await side(o.engine, 2027, W, rng, say), eng2 = await side(o.engine, 2028, W, rng, say);
  const strip = (s) => { for (const u of Object.values(s.out.units)) for (const r of u.rows) delete r.boot; delete s.out.runs.vals; return s.out; };
  const diff = {}; // MLB minus engine excess share, bootstrap draws paired by index (independent resamples)
  for (const u of Object.keys(mlb.out.units)) { diff[u] = {}; for (const r of mlb.out.units[u].rows) { const e = eng.out.units[u].rows.find((x) => x.horizon === r.horizon); if (!e) continue;
    const d = r.boot.map((v, k) => v - e.boot[k]).sort((a, b) => a - b); diff[u][r.horizon] = { est: r.share - e.share, ci: [d[Math.floor(0.025 * REPS)], d[Math.floor(0.975 * REPS)]] }; } }
  const X = await require('./H1x').run(o, mlb, eng, B3, say);
  const raw = { mlb: strip(mlb), eng: strip(eng), eng2: strip(eng2), diff, W, X, runtime: Math.round((Date.now() - t0) / 1000) };
  fs.writeFileSync(path.join(o.cache, 'H1-raw.json'), JSON.stringify(raw));
  return require('./H1brief').build(o, raw, report);
}
module.exports = { run, SEED, DRAWS, REPS, SHUF, MIN_BF, MIN_PA, NMIN, EXCESS, P_MAX, HZ, NOT_PA };
