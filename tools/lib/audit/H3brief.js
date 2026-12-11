// H3's gates, JSON and brief (called by H3.build via H3.run). node tools/lib/audit/H3brief.js CACHE [commit] rebuilds from CACHE/H3-raw.json without rerunning.
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('./cache');

const fin = Number.isFinite;
const sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const pt = (x, d) => (fin(x) ? (x * 1000).toFixed(d === undefined ? 1 : d) : 'n/a');       // wOBA points (0.001)
const pp = (x) => (fin(x) ? (x * 100).toFixed(2) : 'n/a');                                    // percentage points
const ival = (e, f) => f(e.est) + ' [' + f(e.ci[0]) + ', ' + f(e.ci[1]) + ']';
const get = (fit, name) => { if (!fit) return null; const i = fit.names.indexOf(name); return i < 0 ? null : { est: fit.est[i], ci: fit.ci[i], n: fit.n }; };

function gates(data) {
  const { PRE, R, E, eyears } = data, G = [], m25 = R[2025], m26 = R[2026], e1 = E[eyears[0]], e2 = E[eyears[1]];
  const inside = (e, c) => e.est >= c.ci[0] && e.est <= c.ci[1];
  // G-TTO
  { const Q = [['order: the 3rd-or-later dummy (wOBA)', 'tto3'], ['fatigue: the pitch-count effect at 75 pitches (wOBA)', 'fatigue@75']].map(([label, nm]) => {
      const a = get(m25.fits.both_w_all, nm), b = get(m26.fits.both_w_all, nm), x1 = get(e1.fits.both_w_all, nm), x2 = get(e2.fits.both_w_all, nm);
      const half = (a.ci[1] - a.ci[0]) / 2; return { label, nm, a, b, x1, x2, half, in1: inside(x1, a), in2: inside(x2, a), in26: inside(b, { ci: [a.ci[0], a.ci[1]] }), ratio: fin(a.est / x1.est) ? a.est / x1.est : null, precise: half <= PRE.tto.half_width_floor }; });
    const allIn = Q.every((q) => q.in1 && q.in2 && q.in26), pre = Q.every((q) => q.precise);
    G.push({ id: 'G-TTO', question: 'Do the order and the pitch count in the engine (PITCH.familiar and fade) match MLB\'s, in the same model?', rule: PRE.tto.pass, value: sig(Q[0].a.est), ci: Q[0].a.ci, n: Q[0].a.n, season: 2025,
      verdict: !pre ? 'inconclusive' : allIn ? 'pass' : 'fail', replicated: null, consequence: 'pass: keep both curves; fail: refit by the MLB / engine ratio; inconclusive: MLB\'s wOBA intervals are too wide to refit on (the K and xwOBA rows are the finer evidence)',
      detail: Q.map((q) => ({ quantity: q.label, mlb_2025: sig(q.a.est), ci_2025: q.a.ci, mlb_2026: sig(q.b.est), ci_2026: q.b.ci, engine_a: sig(q.x1.est), ci_engine_a: q.x1.ci, engine_b: sig(q.x2.est), ci_engine_b: q.x2.ci, half_width_2025: sig(q.half), engine_a_inside_mlb_2025: q.in1, engine_b_inside: q.in2, mlb_2026_inside: q.in26, ratio_mlb_over_engine: sig(q.ratio), n: q.a.n })) });
  }
  // G-ADAPT
  { const T = PRE.adapt.threshold, s = (R_) => get(R_.fits.meetlin_xw, 'mlin'), a = s(m25), b = s(m26), ra = m25.rookies, rb = m26.rookies, fl = PRE.adapt.floors;
    const floorM = m25.meet_tiers[2] >= fl.meeting_tier3_pa && m26.meet_tiers[2] >= fl.meeting_tier3_pa, floorR = ra.n_rookies >= fl.rookies && rb.n_rookies >= fl.rookies && ra.n_veterans >= fl.rookies;
    const passM = a.est >= T && a.ci[0] > 0 && b.est > 0, passR = ra.gap >= T && ra.ci[0] > 0 && rb.gap > 0, ctl = get(e1.fits.meetlin_w, 'mlin');
    G.push({ id: 'G-ADAPT', question: 'Is in-season opposition adaptation (hitters improving against pitchers they have met, or against first-season pitchers) worth building?', rule: PRE.adapt.rule + '; floors: ' + fl.meeting_tier3_pa + '+ PAs in the 3+ tier and ' + fl.rookies + '+ first-season pitchers a season (a failed floor leaves that clause inconclusive)',
      value: sig(a.est), ci: a.ci, n: a.n, season: 2025, verdict: passM || passR ? 'pass' : floorM ? 'fail' : floorR ? 'fail' : 'inconclusive', replicated: passM || passR ? true : null,
      consequence: 'pass: a bounded League Exposure scalar in Phase 3; fail: no opposition-adaptation layer (the Phase 3 toggle stays unbuilt)',
      detail: [{ clause: 'meeting tiers', slope_xwoba_2025: sig(a.est), ci_2025: a.ci, slope_2026: sig(b.est), ci_2026: b.ci, floor_ok: floorM, n: a.n, tier_pas_2025: m25.meet_tiers },
        { clause: 'rookies minus veterans, second half minus first half', gap_2025: ra.gap, ci_2025: ra.ci, gap_2026: rb.gap, ci_2026: rb.ci, floor_ok: floorR, n_rookies_2025: ra.n_rookies, n_rookies_2026: rb.n_rookies, n_veterans_2025: ra.n_veterans, n: ra.pa_rookies + ra.pa_veterans },
        { clause: 'engine null check (wOBA per meeting tier; the engine has no memory across games)', slope_engine: sig(ctl.est), ci_engine: ctl.ci, n: ctl.n }] });
  }
  return G;
}

function build(o, data, report) {
  const { PRE, R, E, eyears, tune } = data, G = gates(data), g = Object.fromEntries(G.map((x) => [x.id, x]));
  const M = [['MLB 2025', R[2025]], ['MLB 2026', R[2026]], ['engine ' + eyears[0], E[eyears[0]]], ['engine ' + eyears[1], E[eyears[1]]]];
  const fit = (D, id) => D.fits[id];
  const row = (name, id, nm, f) => '| ' + name + ' | ' + M.map(([, D]) => { const e = get(fit(D, id), nm); return e ? ival(e, f) : 'n/a'; }).join(' | ') + ' |';
  const head = '| | ' + M.map((x) => x[0]).join(' | ') + ' |\n|---|' + M.map(() => '---').join('|') + '|';
  const names = [['2nd time vs first', 'tto2'], ['3rd+ time vs first', 'tto3'], ['pitch count: 25', 'fatigue@25'], ['50', 'fatigue@50'], ['75', 'fatigue@75'], ['100', 'fatigue@100']];
  const tab = (id, f) => head + '\n' + names.map(([n, nm]) => row(n, id, nm, f)).join('\n');
  const rows = (id, nm, f) => M.map(([, D]) => { const e = get(fit(D, id), nm); return e ? ival(e, f) : 'n/a'; });
  const gt = g['G-TTO'].detail, ga = g['G-ADAPT'].detail, P = R[2025].pairs, P6 = R[2026].pairs, rk = [R[2025].rookies, R[2026].rookies];
  const rar = (D, id, nm, f) => { const e = get(fit(D, id), nm); return e ? ival(e, f) : 'n/a'; };
  const nIn = (id) => g[id].verdict;
  const pairRows = (PP) => PP.groups.map((x) => '| ' + x.group + ' | ' + x.mean_d_in.toFixed(1) + ' / ' + x.mean_speed_gap.toFixed(1) + ' | ' + x.whiff_pct.toFixed(1) + ' (' + x.swings.toLocaleString('en-US') + ') | ' + x.whiff_lift.toFixed(3) + ' [' + x.whiff_ci[0].toFixed(3) + ', ' + x.whiff_ci[1].toFixed(3) + '] | ' + x.chase_pct.toFixed(1) + ' (' + x.outside.toLocaleString('en-US') + ') | ' + x.chase_lift.toFixed(3) + ' [' + x.chase_ci[0].toFixed(3) + ', ' + x.chase_ci[1].toFixed(3) + '] |').join('\n');
  const f = pt;
  const kM = (id) => get(fit(R[2025], 'both_k_all'), id), kE = (id) => get(fit(E[eyears[0]], 'both_k_all'), id);
  const mk = (label, id, nm, scale) => '| ' + label + ' | ' + rows(id, nm, scale).join(' | ') + ' |';

  const tbl = (id, cell, fx, scale) => { const nm = names.map((x) => x[1]); return { id, cell, rows: { label: names.map((x) => x[0]).join('; '), edges: nm.map((_, i) => i) }, cols: { label: M.map((x) => x[0]).join('; '), edges: [0, 1, 2, 3] },
    values: nm.map((n) => M.map(([, D]) => { const e = get(fit(D, id), n); return e ? [sig(e.est * scale), sig(e.ci[0] * scale), sig(e.ci[1] * scale)] : null; })), n: nm.map(() => M.map(([, D]) => (fit(D, id) ? fit(D, id).n : 0))) }; };
  const tables = [tbl('coef_wOBA_all_points', 'wOBA points (0.001) above the log5 expectation: [estimate, low, high], all pitchers', 0, 1000), tbl('coef_wOBA_SP_points', 'the same, starters only', 0, 1000).constructor === Object ? tbl('coef_wOBA_SP_points', 'the same, starters only', 0, 1000) : null,
    tbl('coef_K_all_points', 'strikeout percentage points above the log5 expectation, all pitchers (value x 100)', 0, 100), tbl('coef_xwOBA_all_points', 'xwOBA points (MLB only)', 0, 1000)].filter(Boolean);
  // the tables above read fits named both_*; rename the ids to their fits
  tables[0].src = 'both_w_all'; tables[1].src = 'both_w_SP'; tables[2].src = 'both_k_all'; tables[3].src = 'both_xw_all';
  [['both_w_all', 0], ['both_w_SP', 1], ['both_k_all', 2], ['both_xw_all', 3]].forEach(([id, i]) => { const sc = i === 2 ? 100 : 1000; const nm = names.map((x) => x[1]);
    tables[i].values = nm.map((n) => M.map(([, D]) => { const e = get(fit(D, id), n); return e ? [sig(e.est * sc), sig(e.ci[0] * sc), sig(e.ci[1] * sc)] : null; })); tables[i].n = nm.map(() => M.map(([, D]) => (fit(D, id) ? fit(D, id).n : 0))); });
  tables.push({ id: 'pairs_2025', cell: 'second pitch after a same-type pitch / a different pitch with a matched / middle / unmatched early path: whiff % of swings, whiff lift, chase %, chase lift, mean tunnel distance (in), mean speed gap (mph)', rows: { label: 'group', edges: [0, 1, 2, 3] }, cols: { label: 'swings, outside pitches, whiff %, whiff lift, chase %, chase lift, d, gap', edges: [0, 1, 2, 3, 4, 5, 6, 7] },
    values: P.groups.map((x) => [x.swings, x.outside, x.whiff_pct, x.whiff_lift, x.chase_pct, x.chase_lift, x.mean_d_in, x.mean_speed_gap]), n: P.groups.map((x) => [x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs]) });
  tables.push({ id: 'pairs_2026', cell: 'the same, 2026 (cut points from 2025)', rows: { label: 'group', edges: [0, 1, 2, 3] }, cols: { label: 'swings, outside pitches, whiff %, whiff lift, chase %, chase lift, d, gap', edges: [0, 1, 2, 3, 4, 5, 6, 7] },
    values: P6.groups.map((x) => [x.swings, x.outside, x.whiff_pct, x.whiff_lift, x.chase_pct, x.chase_lift, x.mean_d_in, x.mean_speed_gap]), n: P6.groups.map((x) => [x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs, x.pairs]) });
  const estObj = (D, id, nm, sc) => { const e = get(fit(D, id), nm); return e ? { value: sig(e.est * sc), ci: e.ci.map((x) => sig(x * sc)), n: e.n } : null; };
  const metrics = {};
  for (const [lab, D] of M) { const k = lab.replace(' ', '_'); metrics['tto3_wOBA_pts_' + k] = estObj(D, 'both_w_all', 'tto3', 1000); metrics['fatigue75_wOBA_pts_' + k] = estObj(D, 'both_w_all', 'fatigue@75', 1000); metrics['tto3_K_pp_' + k] = estObj(D, 'both_k_all', 'tto3', 100); metrics['fatigue75_K_pp_' + k] = estObj(D, 'both_k_all', 'fatigue@75', 100); metrics['meeting_slope_wOBA_pts_' + k] = estObj(D, 'meetlin_w', 'mlin', 1000); }
  for (const y of [2025, 2026]) { metrics['meeting_slope_xwOBA_pts_' + y] = estObj(R[y], 'meetlin_xw', 'mlin', 1000); metrics['rarity_x_3rd_wOBA_pts_' + y] = estObj(R[y], 'rar_w_all', 'rar3', 1000); metrics['rarity_x_2nd_wOBA_pts_' + y] = estObj(R[y], 'rar_w_all', 'rar2', 1000); metrics['rookie_gap_xwOBA_pts_' + y] = { value: sig(R[y].rookies.gap * 1000), ci: R[y].rookies.ci.map((x) => sig(x * 1000)), n: R[y].rookies.pa_rookies + R[y].rookies.pa_veterans }; }
  const pops = [{ id: 'mlb25', unit: 'PAs', filter: '2025 regular-season PAs with an outcome (no sac bunts, intentional walks, catcher interference)', n: R[2025].fits.both_w_all.n }, { id: 'mlb26', unit: 'PAs', filter: '2026, same', n: R[2026].fits.both_w_all.n },
    { id: 'eng_a', unit: 'PAs', filter: 'engine season ' + eyears[0] + ' (seed 7, A5\'s cache)', n: E[eyears[0]].fits.both_w_all.n }, { id: 'eng_b', unit: 'PAs', filter: 'engine season ' + eyears[1], n: E[eyears[1]].fits.both_w_all.n },
    { id: 'pairs25', unit: 'pitch pairs', filter: '2025 consecutive pitches of one PA, 8 pitch types, tunnel path and zone known', n: P.n_pairs }, { id: 'rookies25', unit: 'PAs', filter: '2025 first-season pitchers (n ' + rk[0].n_rookies + ') and veterans (n ' + rk[0].n_veterans + ') with 200+ batters faced', n: rk[0].pa_rookies + rk[0].pa_veterans }];
  const targets = [
    { id: 'L3.order.tto3_wOBA', layer: 3, rating: 'PITCH.familiar', kind: 'slope', stat: 'wOBA points above log5 at the batter\'s 3rd-or-later time through, same model (all pitchers), 2025', value: sig(get(fit(R[2025], 'both_w_all'), 'tto3').est * 1000), ci: get(fit(R[2025], 'both_w_all'), 'tto3').ci.map((x) => sig(x * 1000)), n: R[2025].fits.both_w_all.n },
    { id: 'L3.order.tto3_K', layer: 3, rating: 'PITCH.familiar', kind: 'slope', stat: 'strikeout percentage points at the 3rd-or-later time through, 2025', value: sig(kM('tto3').est * 100), ci: kM('tto3').ci.map((x) => sig(x * 100)), n: kM('tto3').n },
    { id: 'L3.fatigue.75_wOBA', layer: 3, rating: 'PITCH.fade', kind: 'slope', stat: 'wOBA points at 75 pitches (order held), 2025', value: sig(get(fit(R[2025], 'both_w_all'), 'fatigue@75').est * 1000), ci: get(fit(R[2025], 'both_w_all'), 'fatigue@75').ci.map((x) => sig(x * 1000)), n: R[2025].fits.both_w_all.n }];
  void kE; void f; void nIn;
  const gjson = G.map((x) => Object.assign({}, x));
  const obj = { schema: 'b3-audit/1', packet: 'H3', title: 'The order, fatigue and adaptation', built: '2026-12-11', code: { commit: o.commit, command: 'node tools/audit.js run H3 --cache=CACHE --engine=ECACHE' },
    inputs: { sets: ['sc2025', 'sc2026', 'mlbapi', 'engine-cache seasons 2027-2028 (seed 7)'], manifest: cache.manifestHash(o.cache), seed: data.seed, reps: data.reps }, populations: pops, metrics, relations: [], tables, targets, gates: gjson,
    notes: ['Rules were fixed in H3.js (PRE) and committed before the first run. Coefficients are in wOBA (or xwOBA) points of 0.001, or percentage points for K, above the leave-one-PA-out log5 expectation; intervals are 500 cluster-bootstrap reps over games.',
      'The engine has no arm angle, xwOBA or debut dates, so its rarity, xwOBA and rookie cells are empty; it has no memory across games, so its meeting-tier slope is a null check of the method.',
      'Nothing per player is kept: rookies and veterans are counted, not listed.'] };
  const T = require('./H3text');
  return T.write(o, data, G, obj, report, { pt, pp, ival, get, tab, rows, mk, pairRows, gt, ga, rk, P, P6, M, fit, rar });
}

if (require.main === module) {
  const dir = process.argv[2], raw = JSON.parse(fs.readFileSync(path.join(dir, 'H3-raw.json'), 'utf8'));
  build({ cache: dir, commit: process.argv[3] || 'unknown', argv: [], t0: Date.now() }, raw, require('./report'));
}
module.exports = { build, gates };
