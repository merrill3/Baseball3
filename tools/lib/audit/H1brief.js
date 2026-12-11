// H1's gate, JSON and brief (called by H1.run; `node tools/lib/audit/H1brief.js CACHE [commit]` rebuilds them from CACHE/H1-raw.json).
// Nameless: shares, variances, slopes and counts only.
'use strict';
const fs = require('fs');
const path = require('path');
const H = require('./H1');
const cache = require('./cache');

const fin = Number.isFinite;
const sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const f2 = (x) => (fin(x) ? x.toFixed(2) : 'n/a'), f3 = (x) => (fin(x) ? x.toFixed(3) : 'n/a'), f1 = (x) => (fin(x) ? x.toFixed(1) : 'n/a'), f4 = (x) => (fin(x) ? x.toFixed(4) : 'n/a');
const pm = (x, f) => (fin(x) && x > 0 ? '+' : '') + (f || f3)(x);
const ci = (c, f) => (c ? '[' + (f || f3)(c[0]) + ', ' + (f || f3)(c[1]) + ']' : '');
const P_UNITS = [['pit_csw', 'CSW %'], ['pit_whiff', 'whiff %'], ['pit_xwoba', 'xwOBA (engine: wOBA)'], ['pit_woba', 'wOBA'], ['pit_runs', 'runs per PA']];
const B_UNITS = [['bat_xwoba', 'xwOBA (engine: wOBA)'], ['bat_woba', 'wOBA'], ['bat_k', 'K %']];
const row = (side, u, h) => side.units[u] && side.units[u].rows.find((r) => r.horizon === h);

function gates(raw) {
  return ['half', 'short'].map((h) => {
    const m = row(raw.mlb, 'pit_csw', h), e = row(raw.eng, 'pit_csw', h), d = raw.diff.pit_csw[h], ac = raw.mlb.units.pit_csw.ac[h], eac = raw.eng.units.pit_csw.ac[h];
    const okN = m.n_players >= H.NMIN, a = d.est >= H.EXCESS, b = ac.p < H.P_MAX;
    return { id: 'G-HZN.' + (h === 'half' ? 'inning' : 'short'), question: 'Do pitchers\' ' + H.HZ[h] + ' chunks cluster beyond the engine (a ' + H.HZ[h] + ' mechanism)?',
      rule: 'primary unit CSW % (pitchers, 250+ batters faced); excess share = 1 - expected / observed within-game variance of the ' + H.HZ[h] + ' chunks (expected: 200 draws of each event from the pitcher\'s own season); PASS if MLB 2025\'s share exceeds the engine\'s (2027, seed 7) by >= 0.02 absolute AND MLB 2025\'s ' + (h === 'half' ? 'lag-1' : 'lag-1-and-2') + ' autocorrelation of the pitcher\'s half-innings within a game beats a within-game shuffle null (200 shuffles) at p < 0.01 (plan 4.4); INCONCLUSIVE under 150 pitchers; the 2026 replication is H4\'s',
      value: sig(d.est), ci: d.ci.map(sig), n: m.n_players, season: 2025, verdict: !okN ? 'inconclusive' : a && b ? 'pass' : 'fail', replicated: null,
      consequence: 'pass: a within-game state at this horizon needs its own mechanism in Phase 3 (Layer 3 target: MLB\'s share); fail: the horizon is a check only, owned by the PA model, fatigue and the order',
      detail: { mlb_share: sig(m.share), mlb_ci: m.ci.map(sig), engine_share: sig(e.share), engine_ci: e.ci.map(sig), n_chunks_mlb: m.n_chunks, n_chunks_engine: e.n_chunks, excess_met: a,
        autocorr_mlb: sig(ac.r), null_mean_mlb: sig(ac.null_mean), p_mlb: sig(ac.p), n_games_mlb: ac.n_games, autocorr_engine: sig(eac.r), null_mean_engine: sig(eac.null_mean), p_engine: sig(eac.p), autocorr_met: b } };
  });
}

function build(o, raw, report) {
  const G = gates(raw), X = raw.X, M = raw.mlb, E = raw.eng, E2 = raw.eng2, hz = (u) => M.units[u].rows.map((r) => r.horizon);
  const shareTable = (u, label) => ({ id: 'excess_' + u, cell: 'excess share (1 - expected / observed variance) of ' + label + ', by horizon: MLB 2025, engine 2027, engine 2028, MLB minus engine 2027',
    rows: { label: 'horizon', edges: hz(u).map((h) => H.HZ[h]) }, cols: { label: 'MLB, engine, engine 2028, MLB - engine', edges: [0, 1, 2, 3] },
    values: hz(u).map((h) => [row(M, u, h).share, row(E, u, h).share, row(E2, u, h).share, raw.diff[u][h].est].map(sig)), n: hz(u).map((h) => [row(M, u, h).n_chunks, row(E, u, h).n_chunks, row(E2, u, h).n_chunks, row(M, u, h).n_chunks]) });
  const runsT = { id: 'runs_per_half_inning', cell: 'runs per half-inning (team): P(0), P(1), P(2), P(3+), mean, variance; MLB 2025 rebuilt from base-out states, engine exact',
    rows: { label: 'source', edges: ['MLB 2025', 'engine 2027', 'engine 2028'] }, cols: { label: 'P0 P1 P2 P3+ mean var', edges: [0, 1, 2, 3, 4, 5] },
    values: [M, E, E2].map((s) => [s.runs.p0, s.runs.p1, s.runs.p2, s.runs.p3plus, s.runs.mean, s.runs.var].map(sig)), n: [M, E, E2].map((s) => [s.runs.n, s.runs.n, s.runs.n, s.runs.n, s.runs.n, s.runs.n]) };
  const tm = X.timing.mlb, te = X.timing.eng, binLab = tm.bins.map((b, i) => (i + 1 < tm.bins.length ? b + '-' + tm.bins[i + 1] : b + '+') + ' in');
  const timT = (t, src) => ({ id: 'timing_bins_' + src, cell: 'whiff % of swings and squared-up % of contacts by |timing error| bin, rest then fast (FF SI FC 95+): ' + src, rows: { label: '|error| bin', edges: binLab },
    cols: { label: 'whiff rest, sq rest, whiff fast, sq fast', edges: [0, 1, 2, 3] }, values: t.table[0].map((c, k) => { const f = t.table[1][k]; return [100 * c[1] / c[0], 100 * c[3] / c[2], 100 * f[1] / f[0], 100 * f[3] / f[2]].map(sig); }),
    n: t.table[0].map((c, k) => { const f = t.table[1][k]; return [c[0], c[2], f[0], f[2]]; }) });
  const est = (b, k, n) => ({ value: sig(b.est[k]), ci: b.ci[k].map(sig), n });
  const W = X.walk.res, S1 = X.sel;
  const selRow = (pop, k) => ({ runs_per_sd: sig(S1[pop][k].b), ci: S1[pop][k].ci ? S1[pop][k].ci.map(sig) : null, per_game_10: sig(S1[pop][k].per_game_10), n: S1[pop][k].n, ids: S1[pop][k].ids, y2025: sig(S1[pop][k].y2025), y2026: sig(S1[pop][k].y2026) });
  const metrics = {};
  for (const [u, label] of P_UNITS.concat(B_UNITS)) metrics['excess_' + u] = { def: 'excess share of ' + label + ' per horizon (rows in the tables)', unit: 'share', n: M.units[u].n, n_units: M.units[u].players, mean: sig(M.units[u].mean),
    by_horizon: M.units[u].rows.map((r) => ({ horizon: r.horizon, value: sig(r.share), ci: r.ci.map(sig), obs_var: sig(r.obs_var), exp_var: sig(r.exp_var), n: r.n_chunks, chunk_size: sig(r.chunk_size) })),
    engine: { n: E.units[u].n, n_units: E.units[u].players, mean: sig(E.units[u].mean), by_horizon: E.units[u].rows.map((r) => ({ horizon: r.horizon, value: sig(r.share), ci: r.ci.map(sig), n: r.n_chunks, chunk_size: sig(r.chunk_size) })) } };
  metrics.walk_test = { def: 'within pitcher: change in runs saved per 9 (other half) per point of change in BB % (one half), change in X2 Stuff held; corrected = raw / the change\'s split-half r', unit: 'runs per 9 per point', pop: 'pit_pairs',
    pooled: Object.fromEntries(Object.keys(W.pooled.est).map((k) => [k, est(W.pooled, k, W.pooled.n)])), y2025: Object.fromEntries(['bb', 'bb_corr', 'z', 'z_corr'].map((k) => [k, est(W['2024-25'], k, W['2024-25'].n)])),
    y2026: Object.fromEntries(['bb', 'bb_corr', 'z', 'z_corr'].map((k) => [k, est(W['2025-26'], k, W['2025-26'].n)])), pairs: W.pooled.pairs, mechanical_per_point: { value: sig(X.walk.mech_per_point), n: X.walk.n_walks }, engine: null };
  metrics.timing_short = { def: 'within-batter change in whiff % per swing and squared-up % per contact per inch of |timing error|, by band (fast = FF SI FC 95+ mph); season: per SD of the batter\'s timing SD (odd dates) on even-date rates, bat speed held', unit: 'points per inch; points per SD', pop: 'tim25',
    within: Object.fromEntries(Object.keys(tm.within.est).map((k) => [k, est(tm.within, k, tm.within.n)])), between: Object.fromEntries(Object.keys(tm.between.est).map((k) => [k, est(tm.between, k, tm.between.n)])),
    engine: { within: Object.fromEntries(Object.keys(te.within.est).map((k) => [k, est(te.within, k, te.within.n)])), between: Object.fromEntries(Object.keys(te.between.est).map((k) => [k, est(te.between, k, te.between.n)])) } };
  metrics.selection = { def: 'X4\'s ladder (runs per SD of the proxy, pooled 2024->25 and 2025->26) on X4\'s populations and on everyone with 100+ PA or batters faced', unit: 'runs per 600 PA (batters) or per 9 innings (pitchers) per SD',
    x4: Object.fromEntries(['timing', 'command', 'walks', 'raw_power', 'velocity'].map((k) => [k, selRow('x4', k)])), all100: Object.fromEntries(['timing', 'command', 'walks', 'raw_power', 'velocity'].map((k) => [k, selRow('100', k)])),
    reliability: { x4: { timing: S1.x4.rel_timing.map((r) => ({ season: r.season, sb: sig(r.sb), n: r.n })), walks: S1.x4.rel_walks.map((r) => ({ season: r.season, sb: sig(r.sb), n: r.n })) },
      all100: { timing: S1['100'].rel_timing.map((r) => ({ season: r.season, sb: sig(r.sb), n: r.n })), walks: S1['100'].rel_walks.map((r) => ({ season: r.season, sb: sig(r.sb), n: r.n })) } }, engine: null };
  metrics.runs_check = { def: 'runs a team-game from the rebuilt runs (MLB) against Baseball-Reference\'s 2025 line (4.45, bref_bat.html in the cache); the engine\'s rebuild (without delta_run_exp) against its exact scores', unit: 'runs',
    mlb: { value: sig(M.rgame), n: M.runs.games }, bref_2025: 4.45, negative_transitions: M.neg_transitions, half_kinds: M.halfKinds, engine: { value: sig(E.rgame), n: E.runs.games, rebuild_exact_share: sig(E.rebuild.exact_share), rebuild_runs_ratio: sig(E.rebuild.runs_ratio), n_halves: E.rebuild.n } };
  const obj = { schema: 'b3-audit/1', packet: 'H1', title: 'The variance ladder', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run H1 --cache=CACHE --engine=ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb', 'engine 2027-2028 (seed 7)'], manifest: cache.manifestHash(o.cache), engine_manifest: o.engine && fs.existsSync(path.join(o.engine, 'manifest.json')) ? cache.manifestHash(o.engine) : null, seed: H.SEED, draws: H.DRAWS, reps: H.REPS, shuffles: H.SHUF },
    populations: [{ id: 'pit25', unit: 'pitcher-season', filter: '2025, 250+ batters faced', n: M.units.pit_csw.players }, { id: 'bat25', unit: 'batter-season', filter: '2025, 250+ PA', n: M.units.bat_k.players },
      { id: 'pit27', unit: 'pitcher-season (engine)', filter: '2027 (seed 7), 250+ batters faced', n: E.units.pit_csw.players }, { id: 'bat27', unit: 'batter-season (engine)', filter: '2027, 250+ PA', n: E.units.bat_k.players },
      { id: 'pit_pairs', unit: 'pitcher', filter: '250+ batters faced in both seasons of a pair (2024->25, 2025->26), X2 Stuff in both', n: W.pooled.n }, { id: 'tim25', unit: 'batter', filter: '2025, swings with a contact depth; season rows: 50+ odd-date contacts, 30+ swings and 20+ contacts per band on even dates', n: tm.between.n }],
    metrics, relations: [], tables: [P_UNITS, B_UNITS].flat().map(([u, l]) => shareTable(u, l)).concat([runsT, timT(tm, 'MLB 2025'), timT(te, 'engine 2027')]),
    targets: [{ id: 'L3.half_inning.runs', layer: 3, rating: 'none (validation)', kind: 'table', stat: 'runs per half-inning P(0), P(1), P(2), P(3+), variance, MLB 2025', p: { '0': sig(M.runs.p0), '1': sig(M.runs.p1), '2': sig(M.runs.p2), '3': sig(M.runs.p3plus) }, var: sig(M.runs.var), n: M.runs.n },
      { id: 'L3.excess.game', layer: 3, rating: 'Condition (Phase 3)', kind: 'ladder', stat: 'excess share at the game horizon, MLB 2025: CSW %, whiff %, xwOBA against; batters xwOBA, K %', p: { csw: sig(row(M, 'pit_csw', 'game').share), whiff: sig(row(M, 'pit_whiff', 'game').share), xwoba: sig(row(M, 'pit_xwoba', 'game').share), bat_xwoba: sig(row(M, 'bat_xwoba', 'game').share), bat_k: sig(row(M, 'bat_k', 'game').share) }, n: row(M, 'pit_csw', 'game').n_chunks }],
    gates: G, notes: [] };
  const brief = require('./H1text').text(o, raw, G, obj, { sig, f1, f2, f3, f4, pm, ci, row, P_UNITS, B_UNITS, binLab });
  return report.write('H1', obj, brief);
}

if (require.main === module) {
  const dir = process.argv[2], raw = JSON.parse(fs.readFileSync(path.join(dir, 'H1-raw.json'), 'utf8'));
  build({ cache: dir, engine: process.argv[4] || null, commit: process.argv[3] || 'unknown', argv: [], t0: Date.now() }, raw, require('./report'));
}
module.exports = { build, gates };
