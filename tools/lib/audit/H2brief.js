// H2's gates (the rules are H2.js's PRE, fixed before the run), the JSON and the brief.
// build(o, data, report) writes both; node tools/lib/audit/H2brief.js CACHE rebuilds them from CACHE/H2-raw.json without rerunning.
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('./cache');

const fin = Number.isFinite;
const f = (x, d) => (fin(x) ? (+x.toFixed(d === undefined ? 3 : d)) : 'n/a'), sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const ci = (c, d) => (c ? '[' + f(c[0], d) + ', ' + f(c[1], d) + ']' : '');
const MN = { pit_fb_speed: 'starters: fastball speed (mph)', pit_zone: 'starters: zone %', pit_whiff: 'starters: whiff per swing (%)', hit_bat_speed: 'hitters: bat speed (mph)', hit_xwoba: 'hitters: xwOBA', hit_ev: 'hitters: exit speed on balls in play (mph)' };
const IN = { speed: 'fastball speed', zone: 'zone %', whiff: 'whiff per swing', ev: 'exit speed', rv: 'run value (MLB only)' };

function gates(D) {
  const { PRE, mlb } = D, E = D.engYears || [], G = [], eng = (fn) => { const v = E.map((y) => fn(D.eng[y])).filter(fin); return v.length ? mean(v) : null; };
  const lag1 = (y, id) => mlb[y].acf[id] && mlb[y].acf[id].lags[0];
  // G-COND
  { const a = YRS(D).map((y) => lag1(y, 'pit_fb_speed')), pr = YRS(D).map((y) => mlb[y].pred.rv), nA = YRS(D).map((y) => mlb[y].acf.pit_fb_speed.n_units);
    const partA = a.every((l) => l && l.excess > 0 && l.p < 0.01), partB = pr[0].ci[0] > 0 && pr[1].b > 0, floor = nA.every((n) => n >= 150) && pr.every((p) => p.n >= 150);
    G.push({ id: 'G-COND', question: 'Is there a game-day state: does the starters\' fastball speed carry across starts beyond the shuffle null, and does the day\'s early speed predict the day\'s later results?', rule: PRE.cond,
      value: sig(a[0].excess), ci: a[0].ci.map(sig), n: a[0].pairs, season: 2025, verdict: !floor ? 'inconclusive' : partA && partB ? 'pass' : 'fail', replicated: partA && partB ? true : false,
      consequence: 'pass: a hidden zero-mean Condition (decay and size from the AR fit below) feeds the day\'s fastball speed and results; fail: no Condition layer on these evidence',
      detail: { lag1_2025: { excess: sig(a[0].excess), p: a[0].p, n_units: nA[0] }, lag1_2026: { excess: sig(a[1].excess), p: a[1].p, n_units: nA[1] }, predicts_rv_2025: { b: sig(pr[0].b), ci: pr[0].ci.map(sig), n: pr[0].n }, predicts_rv_2026: { b: sig(pr[1].b), ci: pr[1].ci.map(sig), n: pr[1].n } } });
  }
  // G-FORM
  { const rows = ['pit_fb_speed', 'hit_bat_speed'].map((id) => { const fs_ = YRS(D).map((y) => mlb[y].acf[id].fit), n = YRS(D).map((y) => mlb[y].acf[id].n_units);
      const ok = fs_.every((x) => x.dbic >= 10 && x.sd_ratio >= 0.25), floor = n.every((x) => x >= 150); return { id, fs_, n, ok, floor }; });
    const pass = rows.filter((r) => r.ok && r.floor), lead = pass[0] || rows[0];
    G.push({ id: 'G-FORM', question: 'Is there a form wave: do two decay rates beat one in the game-to-game autocorrelation?', rule: PRE.form, value: sig(lead.fs_[0].dbic), ci: [sig(lead.fs_[0].dbic), sig(lead.fs_[0].dbic)], n: lead.n[0], season: 2025,
      verdict: pass.length ? 'pass' : rows.every((r) => r.floor) ? 'fail' : 'inconclusive', replicated: pass.length ? true : false,
      consequence: 'pass: a separate slow Form with its own decay; fail: the month is Condition plus luck (one decay)', detail: rows.map((r) => ({ measure: r.id, dbic_2025: sig(r.fs_[0].dbic), dbic_2026: sig(r.fs_[1].dbic), sd_ratio_2025: sig(r.fs_[0].sd_ratio), sd_ratio_2026: sig(r.fs_[1].sd_ratio), n_units_2025: r.n[0], n_units_2026: r.n[1], meets: r.ok })) });
  }
  // G-HZN-adj
  { const ms = PRE.primary.inn_set.filter((id) => YRS(D).every((y) => mlb[y].adj[id])).map((id) => {
      const a = YRS(D).map((y) => mlb[y].adj[id]), e = eng((s) => s.adj[id] && s.adj[id].diff), ex = a.map((x) => (e === null ? NaN : x.diff - e));
      return { id, a, e, ex, ok: a.every((x) => x.p < 0.01) && e !== null && ex.every((x) => x >= 0.02), floor: a.every((x) => x.n_units >= PRE.inn.min_units) }; });
    const pass = ms.filter((m) => m.ok && m.floor), lead = pass[0] || ms[0];
    G.push({ id: 'G-HZN-adj', question: 'Do adjacent innings of a start share more than non-adjacent innings of the same start, beyond the engine?', rule: PRE.hzn, value: sig(lead.a[0].diff), ci: lead.a[0].diff_ci.map(sig), n: lead.a[0].n_pairs_adj, season: 2025,
      verdict: pass.length ? 'pass' : ms.every((m) => m.floor) ? 'fail' : 'inconclusive', replicated: pass.length ? true : false, consequence: 'pass: inning momentum needs a mechanism beyond the day\'s state; fail: short streaks are the day\'s state plus fatigue and the order (other layers own them)',
      detail: ms.map((m) => ({ measure: m.id, diff_2025: sig(m.a[0].diff), diff_2026: sig(m.a[1].diff), p_2025: m.a[0].p, p_2026: m.a[1].p, engine_diff: m.e === null ? null : sig(m.e), mlb_minus_engine_2025: sig(m.ex[0]), mlb_minus_engine_2026: sig(m.ex[1]), n_units_2025: m.a[0].n_units, meets: m.ok })) });
  }
  return G;
}
const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
const YRS = (D) => require('./H2').YRS;

function lagRows(A, lags) { return lags.filter((k) => A.lags[k - 1]).map((k) => `${k}: ${f(A.lags[k - 1].excess, 3)} (p ${f(A.lags[k - 1].p, 3)})`).join('; '); }

function build(o, D, report) {
  const G = gates(D), { mlb } = D, E = D.engYears || [], H2 = require('./H2'), Y = H2.YRS, ey = E.length ? E[0] : null;
  const pops = [], metrics = {}, targets = [];
  for (const y of Y) {
    pops.push({ id: 'pit' + y, unit: 'starter-season', filter: y + ', 15+ starts of 45+ pitches', n: mlb[y].pit_units }, { id: 'hit' + y, unit: 'batter-season', filter: y + ', 60+ games with the measure', n: mlb[y].bat_units });
    for (const id of Object.keys(mlb[y].acf)) { const A = mlb[y].acf[id]; metrics[id + '_' + y] = { def: MN[id] + ': game-level residual autocorrelation (excess over the shuffle null)', unit: 'correlation', pop: id.startsWith('pit') ? 'pit' + y : 'hit' + y, n: A.n_games, n_units: A.n_units, sd_total: sig(A.sd_total),
      lags: A.lags.map((l) => ({ lag: l.lag, rho: sig(l.rho), null_mean: sig(l.null_mean), excess: sig(l.excess), se: sig(l.se), p_shuffle: l.p, pairs: l.pairs })), month: { excess_share: sig(A.month.excess_share), p_shuffle: A.month.p }, fit: { one: A.fit.m1, two: A.fit.m2, dbic: sig(A.fit.dbic), sd_ratio: sig(A.fit.sd_ratio) }, ar: A.ar,
      cov: mlb[y].cov[id], engine: E.length ? E.map((e) => D.eng[e].acf[id] ? { year: e, n: D.eng[e].acf[id].n_games, lag1_excess: sig(D.eng[e].acf[id].lags[0].excess), lag1_p: D.eng[e].acf[id].lags[0].p, ar: D.eng[e].acf[id].ar } : null).filter((x) => x) : null }; }
  }
  const A25 = mlb[2025].acf.pit_fb_speed, H25 = mlb[2025].acf.hit_bat_speed;
  targets.push({ id: 'L3.condition.pit_fb_speed', layer: 3, rating: 'Condition (merged hidden state)', kind: 'slope', stat: 'AR(1)-plus-noise fit to the starters\' fastball-speed residual ACF, 2025: decay factor per start, state SD mph, innovation SD mph', value: sig(A25.ar.phi), ci: A25.ar.phi_ci.map(sig), n: A25.n_units, p: { state_sd: sig(A25.ar.state_sd), innovation_sd: sig(A25.ar.innovation_sd) } });
  targets.push({ id: 'L3.condition.hit_bat_speed', layer: 3, rating: 'Condition (merged hidden state)', kind: 'slope', stat: 'AR(1)-plus-noise fit to the hitters\' bat-speed residual ACF, 2025: decay factor per game, state SD mph, innovation SD mph', value: sig(H25.ar.phi), ci: H25.ar.phi_ci.map(sig), n: H25.n_units, p: { state_sd: sig(H25.ar.state_sd), innovation_sd: sig(H25.ar.innovation_sd) } });
  for (const y of Y) for (const id of Object.keys(mlb[y].adj)) { const a = mlb[y].adj[id]; metrics['adj_' + id + '_' + y] = { def: 'adjacent innings against non-adjacent innings of the same start, and against other starts: ' + IN[id], unit: 'correlation', pop: 'pit' + y, n: a.n_pairs_adj, n_units: a.n_units,
    rho_adjacent: sig(a.rho_adj), rho_nonadjacent: sig(a.rho_nonadj), rho_other_games: sig(a.rho_cross), adjacency_excess: sig(a.diff), adjacency_ci: a.diff_ci.map(sig), day_state_share: sig(a.state), day_state_ci: a.state_ci.map(sig), null_mean: sig(a.null_mean), p_shuffle: a.p,
    engine: E.map((e) => D.eng[e].adj[id] ? { year: e, adjacency_excess: sig(D.eng[e].adj[id].diff), p_shuffle: D.eng[e].adj[id].p, n: D.eng[e].adj[id].n_pairs_adj } : null).filter((x) => x) }; }
  for (const y of Y) metrics['predict_' + y] = { def: 'the first-30-pitch fastball-speed residual (mph) against the later pitches\' results, per mph (run value in runs per 100 pitches, pitcher\'s view; whiff, zone, K minus BB in points)', unit: 'per mph', pop: 'pit' + y, n: mlb[y].pred.rv.n_games, n_units: mlb[y].pred.rv.n,
    results: Object.fromEntries(Object.keys(mlb[y].pred).map((k) => [k, { b: sig(mlb[y].pred[k].b), ci: mlb[y].pred[k].ci.map(sig), n: mlb[y].pred[k].n }])) };

  // ---- the brief ----
  const gv = (id) => G.find((g) => g.id === id), a = (y, id) => mlb[y].acf[id], L = [], fm = (m) => `${f(m.a, 3)}·${f(m.phi, 2)}^k`;
  const eA = (id) => (E.length && D.eng[ey].acf[id] ? D.eng[ey].acf[id] : null);
  L.push(`# H2 · Condition and Form`, `Packet H2 · built ${new Date().toISOString().slice(0, 10)} · commit ${o.commit} · manifest ${cache.manifestHash(o.cache).slice(0, 18)}… · seed ${D.seed} · runtime ${D.runtime} s`, '');
  const d = gv('G-COND').detail, fo = gv('G-FORM').detail, hz = gv('G-HZN-adj').detail;
  L.push(`**Answer.** **G-COND ${gv('G-COND').verdict}**: starters' fastball speed residual, lag 1: excess ${f(d.lag1_2025.excess)} in 2025 (shuffle p ${f(d.lag1_2025.p)}, n ${a(2025, 'pit_fb_speed').n_units} starter-seasons) and ${f(d.lag1_2026.excess)} in 2026 (p ${f(d.lag1_2026.p)}); the first 30 pitches' speed residual predicts the later run value by ${f(d.predicts_rv_2025.b, 2)} ${ci(d.predicts_rv_2025.ci, 2)} runs per 100 pitches per mph (2025, n ${d.predicts_rv_2025.n}), ${f(d.predicts_rv_2026.b, 2)} in 2026. **G-FORM ${gv('G-FORM').verdict}**: two decays against one, ΔBIC ${fo.map((x) => x.measure + ' ' + f(x.dbic_2025, 1) + ' / ' + f(x.dbic_2026, 1)).join('; ')} (needs 10 in both, with the slow part's SD ≥ 25% of the fast part's). **G-HZN-adj ${gv('G-HZN-adj').verdict}**: adjacency excess ${hz.map((x) => x.measure + ' ' + f(x.diff_2025) + ' / ' + f(x.diff_2026) + ' (p ' + f(x.p_2025, 3) + ' / ' + f(x.p_2026, 3) + ')').join('; ')} against the engine's ${hz.map((x) => x.measure + ' ' + f(x.engine_diff)).join('; ')}.`, '');
  L.push('| Gate | Rule (short) | 2025 | 2026 | Verdict |', '|---|---|---|---|---|');
  L.push(`| G-COND | lag-1 excess > 0, shuffle p < 0.01 both seasons, and the early-speed residual predicts later run value (95% interval above 0 in 2025, same sign 2026) | lag 1 ${f(d.lag1_2025.excess)} (p ${f(d.lag1_2025.p)}, n ${d.lag1_2025.n_units}); predicts ${f(d.predicts_rv_2025.b, 2)} ${ci(d.predicts_rv_2025.ci, 2)} (n ${d.predicts_rv_2025.n}) | lag 1 ${f(d.lag1_2026.excess)} (p ${f(d.lag1_2026.p)}, n ${d.lag1_2026.n_units}); predicts ${f(d.predicts_rv_2026.b, 2)} (n ${d.predicts_rv_2026.n}) | ${gv('G-COND').verdict} |`);
  L.push(`| G-FORM | ΔBIC ≥ 10 (two decays vs one) in both seasons, slow SD ≥ 25% of fast SD | ${fo.map((x) => x.measure + ': ΔBIC ' + f(x.dbic_2025, 1) + ', SD ratio ' + f(x.sd_ratio_2025, 2) + ' (n ' + x.n_units_2025 + ')').join('; ')} | ${fo.map((x) => x.measure + ': ΔBIC ' + f(x.dbic_2026, 1) + ', SD ratio ' + f(x.sd_ratio_2026, 2) + ' (n ' + x.n_units_2026 + ')').join('; ')} | ${gv('G-FORM').verdict} |`);
  L.push(`| G-HZN-adj | adjacent minus non-adjacent innings, shuffle p < 0.01 both seasons, and ≥ 0.02 above the engine's | ${hz.map((x) => x.measure + ' ' + f(x.diff_2025) + ' (p ' + f(x.p_2025, 3) + ', n ' + x.n_units_2025 + ')').join('; ')} | ${hz.map((x) => x.measure + ' ' + f(x.diff_2026) + ' (p ' + f(x.p_2026, 3) + ')').join('; ')} | ${gv('G-HZN-adj').verdict} |`, '');
  L.push('**Autocorrelation of the game-level residuals** (excess over the shuffle null, lags in starts or games; 2025; units = starter-seasons or batter-seasons, games in parentheses).', '', '| Measure | n units (games) | lags (excess, shuffle p) | month share of variance (p) | 1 decay | 2 decays | ΔBIC |', '|---|---|---|---|---|---|---|');
  for (const id of Object.keys(mlb[2025].acf)) { const A = a(2025, id); L.push(`| ${MN[id]} | ${A.n_units} (${A.n_games}) | ${lagRows(A, [1, 2, 3, 5, 10, 20])} | ${f(A.month.excess_share, 4)} (${f(A.month.p, 3)}) | ${fm(A.fit.m1)} | ${A.fit.m2.chi2 < Infinity ? f(A.fit.m2.a_fast, 3) + '·' + f(A.fit.m2.phi_fast, 2) + '^k + ' + f(A.fit.m2.a_slow, 3) + '·' + f(A.fit.m2.phi_slow, 2) + '^k' : 'none'} | ${f(A.fit.dbic, 1)} |`); }
  L.push('', '2026 and the engine (lag-1 excess, shuffle p):', '', '| Measure | MLB 2025 | MLB 2026 | Engine ' + (E.join(' / ')) + ' |', '|---|---|---|---|');
  for (const id of Object.keys(mlb[2025].acf)) { const q = (A) => (A ? `${f(A.lags[0].excess)} (${f(A.lags[0].p, 3)}, n ${A.n_units})` : '—'); L.push(`| ${MN[id]} | ${q(a(2025, id))} | ${q(a(2026, id))} | ${E.map((e) => q(D.eng[e].acf[id])).join(' / ')} |`); }
  L.push('', '**Condition as an AR(1)-plus-noise state** (2025, one decay, bootstrap 95% intervals; state SD and innovation SD in the measure\'s own units).', '', '| Measure | decay per game φ | half-life (games) | state share of variance | state SD | innovation SD | game noise SD | n units |', '|---|---|---|---|---|---|---|---|');
  for (const id of Object.keys(mlb[2025].acf)) { const A = a(2025, id), r = A.ar; L.push(`| ${MN[id]} | ${f(r.phi, 2)} ${ci(r.phi_ci, 2)} | ${f(r.half_life_games, 1)} | ${f(r.state_share, 3)} ${ci(r.state_share_ci, 3)} | ${f(r.state_sd, 3)} ${ci(r.state_sd_ci, 3)} | ${f(r.innovation_sd, 3)} | ${f(r.noise_sd, 2)} | ${A.n_units} |`); }
  L.push('', '**Rest days and pitch count** (pooled within the player-season, 2025; per rest day (capped) and, for starters, per 10 pitches of the start; bootstrap 95% intervals).', '', '| Measure | per rest day | per 10 pitches in the start | n units |', '|---|---|---|---|');
  for (const id of Object.keys(mlb[2025].cov)) { const c = mlb[2025].cov[id]; L.push(`| ${MN[id]} | ${f(c.rest_per_day.b, 4)} ${ci(c.rest_per_day.ci, 4)} | ${c.pc_per_10 ? f(c.pc_per_10.b, 4) + ' ' + ci(c.pc_per_10.ci, 4) : '—'} | ${c.n_units} |`); }
  L.push('', '**The day\'s state predicts the day\'s results** (first-30-pitch fastball speed residual → later pitches; per mph; run value in runs per 100 pitches, pitcher\'s view; whiff, zone and K−BB in points; n pitcher-seasons).', '', '| Result | 2025 | 2026 |', '|---|---|---|');
  for (const k of Object.keys(mlb[2025].pred)) { const q = (y) => `${f(mlb[y].pred[k].b, 3)} ${ci(mlb[y].pred[k].ci, 3)} (n ${mlb[y].pred[k].n})`; L.push(`| ${k} | ${q(2025)} | ${q(2026)} |`); }
  L.push('', '**Adjacent innings** (starts; residual against the pitcher-season mean of the same inning number; 2025 and 2026 correlations, engine in the last column; "day\'s state" = non-adjacent innings of one start minus innings of different starts).', '', '| Measure | adjacent | non-adjacent | other starts | adjacency excess [95%] (shuffle p) | day\'s state [95%] | engine excess | n units |', '|---|---|---|---|---|---|---|---|');
  for (const y of Y) for (const id of Object.keys(mlb[y].adj)) { const x = mlb[y].adj[id]; L.push(`| ${IN[id]} ${y} | ${f(x.rho_adj)} | ${f(x.rho_nonadj)} | ${f(x.rho_cross)} | ${f(x.diff)} ${ci(x.diff_ci)} (${f(x.p, 3)}) | ${f(x.state)} ${ci(x.state_ci)} | ${E.map((e) => (D.eng[e].adj[id] ? f(D.eng[e].adj[id].diff) : '—')).join(' / ') || '—'} | ${x.n_units} |`); }
  const e1 = eA('pit_fb_speed');
  L.push('', '| Key number | MLB | Engine now | Note |', '|---|---|---|---|', `| starters\' fastball speed, lag-1 excess | ${f(d.lag1_2025.excess)} (2025) / ${f(d.lag1_2026.excess)} (2026) | ${e1 ? f(e1.lags[0].excess) : '—'} | the engine has no state, so it sits at its demeaning bias |`,
    `| starters\' fastball speed, state SD / innovation SD (mph) | ${f(A25.ar.state_sd, 3)} / ${f(A25.ar.innovation_sd, 3)} (φ ${f(A25.ar.phi, 2)}) | ${e1 ? f(e1.ar.state_sd, 3) + ' / ' + f(e1.ar.innovation_sd, 3) : '—'} | the size and decay Phase 3 would use |`,
    `| hitters\' bat speed, state SD / innovation SD (mph) | ${f(H25.ar.state_sd, 3)} / ${f(H25.ar.innovation_sd, 3)} (φ ${f(H25.ar.phi, 2)}) | ${eA('hit_bat_speed') ? f(eA('hit_bat_speed').ar.state_sd, 3) + ' / ' + f(eA('hit_bat_speed').ar.innovation_sd, 3) : '—'} | |`, '');
  require('./H2text').notes(L, { G, D, f, ci, a, E, mlb });
  const obj = { schema: 'b3-audit/1', packet: 'H2', title: 'Condition and Form', built: new Date().toISOString().slice(0, 10), code: { commit: o.commit, command: 'node tools/audit.js run H2 --cache=CACHE --engine=ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: cache.manifestHash(o.cache), engine_manifest: o.engine ? cache.manifestHash(o.engine) : null, seed: D.seed, shuffles: D.shuf, bootstrap: D.boot }, populations: pops, metrics, relations: [], tables: [], targets, gates: G,
    notes: ['Residuals are against the player-season mean, rest days and (starters) the start\'s pitch count; every excess is observed minus the shuffle-null mean (games shuffled within the player-season, 200 shuffles).', 'No names, IDs or per-player rows are stored; every estimate is pooled over players.'] };
  const w = report.write('H2', obj, L.join('\n')); console.log('  -> ' + w.json + ', ' + w.brief);
  return w;
}

if (require.main === module) { const dir = process.argv[2], raw = JSON.parse(fs.readFileSync(path.join(dir, 'H2-raw.json'), 'utf8')); build({ cache: dir, engine: process.argv[4], commit: process.argv[3] || 'unknown' }, raw, require('./report')); }
module.exports = { build, gates };
