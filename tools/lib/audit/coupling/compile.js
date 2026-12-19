'use strict';
/* coupling/compile.js: builds coupling.json from the sweeps already run (T2, state.md 334).
 *
 * METHOD (written before the data below was entered):
 *  1. The data is hand-compiled from the numbers the reports in state.md print
 *     (section named in each block) and the tables beside them in
 *     each packet's out/ folder. No sweep is re-run, no cache is read.
 *  2. A block = one sweep on one head: `sweep(id, report, head, {seeds, checksum, note})`.
 *     A point = `pt(sw, lever, from, to, vals, opts)`: vals is { number: [before, after] }
 *     (the sweep's base point, then the point with the lever changed). The row's delta is
 *     computed here (after - before); per_unit = delta / (to - from) only when from and
 *     to are numbers (one numeric key moved alone), else null.
 *  3. Levers are registered once (label, kind, owner's-choice flag, unit); a lever's
 *     entries come from every sweep that moved it, so two sweeps that disagree both stay.
 *  4. STALE: a row is stale when `git diff --quiet <head> HEAD -- js` fails (js/ differs
 *     from this checkout), or the head isn't in the repo and its engine checksum differs
 *     from the current one (405e6d40). Stale rows are kept and marked.
 *  5. Gated numbers are registered with their gate or target and where it comes from.
 *  6. Run: node tools/lib/audit/coupling/compile.js   (rewrites coupling.json)
 *     then: node tools/lib/audit/coupling/render.js   (rewrites coupling.md)
 *  Packets append their own rows with append.js; this file is the starting set (T2's compile).
 */
const fs = require('fs');
const path = require('path');
const cp = require('child_process');
const { validateRow } = require('./schema');
const ROOT = path.resolve(__dirname, '../../../..');
const CURRENT_CHECKSUM = '405e6d40';

const m = (...a) => { const v = a.flat(); return +(v.reduce((s, x) => s + x, 0) / v.length).toFixed(4); };

// ---------- gated numbers ----------
const N = {};
const num = (id, label, unit, gate, source) => { N[id] = { label, unit, gate, source }; };
num('runs', 'runs a team-game', 'runs', '4.3-4.6 each seed (DESIGN 7; widened per packet by the noise check)', 'DESIGN 7');
num('hr', 'home runs a team-game', 'HR', '1.07-1.21 (drift against the before in k4e on)', 'DESIGN 7');
num('avg', 'batting average', 'AVG', 'MLB .243-.245', 'DESIGN 7');
num('k_pct', 'strikeout %', '%', '22.0-23.0 (j3b rule; MLB 22.15-22.58)', 'state 302, 248');
num('bb_pct', 'walk %', '%', 'the before +-0.38 (k4 rule)', 'state 287');
num('zone_pct', 'league zone % (the engine zone; its table reads MLB attack zone)', '%', 'the before 49.45 +-0.3', 'state 287, 315');
num('zone_ea', 'zone %, even or ahead counts', '%', 'MLB 2024 attack zone 46.92 (box 44.56)', 'state 310, 315');
num('zone_behind', 'zone %, behind counts', '%', 'MLB 2024 attack zone 57.28 (box 54.83)', 'state 310, 315');
num('chase_pct', 'chase %', '%', 'the before +-2.24', 'state 287');
for (const [t, v] of [['FF', 21.8], ['SI', 13.6], ['FC', 22.8], ['SL', 32.7], ['CU', 31.6], ['CH', 31.0], ['FS', 34.4]])
  num('whiff.' + t, 'whiffs a swing, ' + t, '%', 'MLB ' + v + ' +-1.0 (+-2.05 widened in 316)', 'state 302, 248');
num('gidp', 'GIDP a team-game', 'DP', '0.62-0.70 (MLB 0.657)', 'state 247, 302');
num('popups', 'pop-ups a team-game (50 deg+)', 'n', '2.66 +-0.4', 'state 265');
num('fb95', '95+ mph fly balls a team-game', 'n', '2.45 +-0.4', 'state 265');
num('softfly', 'soft fly balls a team-game (25-50 deg, <95 mph)', 'n', 'MLB 3.62', 'state 265');
num('liners', 'liners (10-25 deg) a team-game', 'n', 'MLB 5.62', 'state 265');
num('grounders', 'grounders a team-game', 'n', 'MLB 11.09', 'state 265');
num('mean_la', 'mean launch angle', 'deg', '13.4 +-0.7', 'state 265');
num('doubles', 'doubles a team-game', 'n', '1.54-1.69 (j3b2 target 1.61)', 'state 302, 316');
num('triples', 'triples a team-game', 'n', '0.11-0.17', 'state 302, 316');
num('ld_2b', 'liner doubles a team-game', 'n', 'MLB 1.031', 'state 247');
num('opp_fb_hr', "opposite-field fly balls' HR %", '%', '5.0 +-2.5', 'state 265');
num('opp_fb_100', "opposite fly balls' 100+ mph share", '%', 'MLB 8.0 (7.96)', 'state 265, 316');
num('opp_fb_share', 'opposite share of fly balls', '%', 'MLB 35.1', 'state 265');
num('lift_slope_bip', "Lift's balls-in-play slope (runs / 600 PA / SD of LA)", 'runs', 'MLB [-1.11, +0.90] (j3b)', 'state 302');
num('lift_slope_all', "Lift's whole slope", 'runs', 'MLB +1.94', 'state 292');
num('lift_worth', "Lift's paired worth (runs a 600 PA per MLB SD of LA)", 'runs', 'MLB 3.79 [1.86, 5.81] (B4-SWPATH)', 'state 271');
num('lift_hardfb_part', "Lift's worth: hard fly balls part", 'runs', 'no gate', 'state 271');
num('lift_k_part', "Lift's worth: strikeouts part", 'runs', 'no gate', 'state 271');
num('low_slope', "low-power tercile's slope", 'runs', 'MLB +2.34', 'state 292');
num('mid_slope', "middle tercile's slope", 'runs', 'MLB +2.48', 'state 292');
num('high_slope', "high tercile's slope", 'runs', 'MLB +1.78', 'state 292');
num('bloop_hit', "low tercile's bloops hit rate", 'rate', 'MLB .669 +-.03', 'state 292, 316');
num('weakfb_hit', "low tercile's weak fly balls hit rate", 'rate', 'MLB .323', 'state 292');
num('matched_share', 'H3 matched share (tunnel pairs)', '%', 'MLB 19.9 +-1.5 (18.4-21.4)', 'state 287');
num('gap_x', 'pair gap SD, x', 'in', 'MLB 5.63 +-3 %', 'state 287');
num('gap_z', 'pair gap SD, z', 'in', 'MLB 5.97 +-3 %', 'state 287');
num('between_x', "gap's between-pitcher part, x", 'in', 'MLB 2.058 +-10 %', 'state 315');
num('between_z', "gap's between-pitcher part, z", 'in', 'MLB 2.067 +-10 %', 'state 315');
num('link_rx', 'release-to-plate link r, x', 'r', 'MLB +0.22 +-0.04', 'state 287');
num('link_rz', 'release-to-plate link r, z', 'r', 'MLB +0.19 +-0.04', 'state 287');
num('spread_behind', "behind-count plate-spot spread (engine / MLB)", 'ratio', 'MLB 8.90 in (1.00)', 'state 315');
num('spread_00', "0-0 plate-spot spread (engine / MLB)", 'ratio', 'MLB 9.42 in (1.00)', 'state 315');
num('spread_even', "even-count plate-spot spread (engine / MLB)", 'ratio', 'MLB 9.47 in (1.00)', 'state 315');
num('spread_ahead', "ahead-count plate-spot spread (engine / MLB)", 'ratio', 'MLB 9.96 in (1.00)', 'state 315');
num('type_gap_even', "type gap at even counts", 'in', 'MLB 16.59', 'state 326');
num('type_gap_00', "type gap at 0-0", 'in', 'MLB 8.24', 'state 326');
num('type_gap_ahead', "type gap when ahead", 'in', 'MLB 11.77', 'state 326');
num('type_gap_behind', "type gap when behind", 'in', 'MLB 7.77', 'state 326');
num('roe', 'reached on error a team-game', 'n', '0.20-0.24 (r2)', 'state 300');
num('adv_errors', 'advance-only errors a team-game', 'n', '0.11-0.19', 'state 300');
num('total_errors', 'total errors a team-game', 'n', '0.41-0.46 (MLB 0.42-0.45)', 'state 300');
num('earned_share', 'earned share of runs', 'share', '.905-.925', 'state 300');
num('unearned_pg', 'unearned runs a team-game', 'runs', 'MLB 0.369', 'state 314');
num('wp', 'wild pitches a team-game', 'n', '0.27-0.32 (B-Ref 0.294)', 'state 304');
num('pb', 'passed balls a team-game', 'n', '0.03-0.07', 'state 304');
num('bk_poe', 'balks + pickoff errors a team-game', 'n', '0.05-0.09', 'state 304');
num('re_gap', 'run-ledger RE gap (engine - MLB runs)', 'runs', '|gap| small; ledger parts <= 0.05 each', 'state 271, 292');
num('ledger.count6', "ledger: the six groups' count part", 'runs', 'part <= 0.05', 'state 271');
num('ledger.roll.GB.rate', 'ledger: roll.GB rate', 'runs', 'part <= 0.05', 'state 300');
num('ledger.group.hardGB.conv', 'ledger: hard grounders conversion', 'runs', 'part <= 0.05', 'state 300');
num('ledger.group.softGB.conv', 'ledger: soft grounders conversion', 'runs', 'part <= 0.05', 'state 300');
num('ledger.largest_other', 'ledger: largest part other than K and BB', 'runs', '<= 0.05 (k4 rule)', 'state 287');
num('ledger.class.K', 'ledger: class.K rate', 'runs', 'on or off the list per packet', 'state 302');
num('ledger.class.FB_out', 'ledger: class.FB_out rate', 'runs', 'part <= 0.05', 'state 302');
num('ledger.class.FB_HR', 'ledger: class.FB_HR rate', 'runs', 'drift guard 0.05 cap', 'state 316');
num('ledger.class.LD_2B', 'ledger: class.LD_2B rate', 'runs', 'part <= 0.05', 'state 302');
num('ledger.class.GB_1B', 'ledger: class.GB_1B rate', 'runs', 'part <= 0.05', 'state 302');
num('ledger.class.GB_out', 'ledger: class.GB_out rate', 'runs', 'part <= 0.05', 'state 316');
num('ledger.gb_part', 'ledger: grounders part (GB)', 'runs', 'part <= 0.05', 'state 248');
num('ledger.ld_part', 'ledger: liners part (LD)', 'runs', 'part <= 0.05', 'state 248');
num('ledger.k_part', 'ledger: strikeouts part', 'runs', 'part <= 0.05', 'state 248');
num('ledger.total_gap', 'ledger: total gap', 'runs', 'small', 'state 302');
num('hanger.SL', 'hanger row, slider (runs per 100 pitches)', 'runs/100', 'MLB 0.33 [-0.35, 1.01]', 'state 248');
num('hanger.FS', 'hanger row, splitter', 'runs/100', 'MLB -0.21 [-2.20, 1.61]', 'state 248');
num('hanger.all', 'hanger row, all types', 'runs/100', 'MLB 1.23 [0.95, 1.50]', 'state 248');
num('center_tappers', 'center tappers (<70 mph) hits per ball', 'rate', 'MLB .089 +-.03', 'state 247');
num('opp_tappers', 'opposite tappers hits per ball', 'rate', 'MLB .234', 'state 247');
num('pull_tappers', 'pulled tappers hits per ball', 'rate', 'MLB .133', 'state 247');
num('soft_gb_gap', "soft grounders' in-park hits gap", 'rate', 'within +-.003', 'state 247');
num('gb_share', 'ground-ball share of balls in play', '%', 'target 43.8', 'state 218');
num('edge_fb', "fly balls' edge", 'mph', 'target 7.2', 'state 218');
num('gb_1b', 'grounder singles a team-game (GB 1B)', 'n', 'MLB', 'state 247');
num('time_s', 'season time, seed 1', 's', 'the before +3 %', 'state 301');

// ---------- levers (registered on first use) ----------
const L = {};
const lever = (id, label, kind, unit, o = {}) => { L[id] = Object.assign({ label, kind, unit, owner_choice: false, entries: [] }, o); };
// kind: tune (an existing tune.js key), new_key (a key a packet built, off or in a patch), tweak (B3_TWEAK only), emulated, combo

// ---------- head status ----------
const HEADS = {};
function headInfo(h, checksum) {
  if (HEADS[h]) return HEADS[h];
  let inRepo = true, same = null;
  try { cp.execSync('git cat-file -e ' + h, { cwd: ROOT, stdio: 'ignore' }); } catch (e) { inRepo = false; }
  if (inRepo) {
    try { cp.execSync('git diff --quiet ' + h + ' HEAD -- js', { cwd: ROOT, stdio: 'ignore' }); same = true; } catch (e) { same = false; }
  }
  const stale = inRepo ? !same : checksum !== CURRENT_CHECKSUM;
  HEADS[h] = { in_repo: inRepo, js_identical_to_current: inRepo ? same : null, checksum: checksum || null, stale,
    reason: inRepo ? (same ? 'js/ identical to the head this map was built on' : 'js/ differs from the head this map was built on') : 'head not in the repo; ' + (checksum === CURRENT_CHECKSUM ? 'checksum matches' : 'engine checksum ' + checksum + ' differs from ' + CURRENT_CHECKSUM) };
  return HEADS[h];
}

const ROWS = [];
function sweep(id, report, head, o = {}) { const hi = headInfo(head, o.checksum); return Object.assign({ id, report: String(report), head, stale: hi.stale }, o); }
function pt(sw, leverId, from, to, vals, o = {}) {
  for (const [n, v] of Object.entries(vals)) {
    if (!N[n]) throw new Error('unknown number ' + n);
    const [b, a] = Array.isArray(v) ? v : [null, v];
    const row = { lever: leverId, number: n, sweep: sw.id, report: sw.report, head: sw.head, stale: sw.stale,
      seeds: o.seeds || sw.seeds || null, point: o.point || null, base: o.base || sw.base || null,
      from: typeof from === 'number' ? from : null, to: typeof to === 'number' ? to : null,
      step: (typeof from === 'number' && typeof to === 'number') ? null : (o.step || String(from) + ' -> ' + String(to)),
      before: b, after: a, delta: (b != null && a != null) ? +(a - b).toFixed(5) : null, per_unit: null,
      approx: !!o.approx, source: o.source || sw.source || null, note: o.note || null };
    if (row.delta != null && row.from != null && row.to != null && row.to !== row.from && !o.noPerUnit) row.per_unit = +(row.delta / (row.to - row.from)).toFixed(5);
    if (!L[leverId]) throw new Error('unknown lever ' + leverId);
    L[leverId].entries.push(row); ROWS.push(row);
  }
}
// delta-only rows (the report printed a change, not the two values)
function dl(sw, leverId, from, to, deltas, o = {}) {
  for (const [n, d] of Object.entries(deltas)) {
    const row = { lever: leverId, number: n, sweep: sw.id, report: sw.report, head: sw.head, stale: sw.stale,
      seeds: o.seeds || sw.seeds || null, point: o.point || null, base: o.base || sw.base || null,
      from: typeof from === 'number' ? from : null, to: typeof to === 'number' ? to : null,
      step: (typeof from === 'number' && typeof to === 'number') ? null : (o.step || String(from) + ' -> ' + String(to)),
      before: null, after: null, delta: d, per_unit: null, approx: !!o.approx, source: o.source || sw.source || null, note: o.note || null };
    if (typeof from === 'number' && typeof to === 'number' && to !== from) row.per_unit = +(d / (to - from)).toFixed(5);
    L[leverId].entries.push(row); ROWS.push(row);
  }
}

// =====================================================================
// R2.3d1 (state 218): launch shift x PIT.soft grid. Head 47c16b4 + f4; checksum 4f67f4c7. (old)
// =====================================================================
lever('SWING.launchShare', 'launch shift share (0 = 180\'s old settings, 1 = refit launch knobs on the new flight; straight line per knob)', 'tweak', 'share 0-1', { note: 'd2 shipped 0.5 (state 220)' });
lever('PIT.soft', 'PIT.soft (0.89 -> 1 cools every contact band about 2 mph); retired by d2/d3 attempts, still 0.89', 'tune', 'soft');
{
  const d1 = sweep('d1', 218, '47c16b4', { checksum: '4f67f4c7', seeds: '1-3', base: 'share 0, soft 0.89', source: 'tools/lib/audit/d1/grid.json' });
  const g = [ // share, runs, hr, avg, k, gb, edge   at soft 0.89
    [0, 4.55, 1.12, .252, 24.3, 47.3, 2.6], [0.25, 4.54, 1.16, .249, 24.7, 46.7, 3.5], [0.5, 4.53, 1.23, .245, 24.9, 46.2, 4.0],
    [0.75, 4.50, 1.30, .240, 25.2, 45.3, 4.3], [1, 4.52, 1.38, .235, 25.6, 45.0, 4.6]];
  for (const r of g.slice(1)) pt(d1, 'SWING.launchShare', 0, r[0], { runs: [4.55, r[1]], hr: [1.12, r[2]], avg: [.252, r[3]], k_pct: [24.3, r[4]], gb_share: [47.3, r[5]], edge_fb: [2.6, r[6]] }, { point: 'soft 0.89' });
  const g1 = [[0, 4.21, .99, .245, 24.3, 47.1, 3.1], [0.5, 4.20, 1.10, .237, 24.9, 46.0, 4.3], [1, 4.24, 1.24, .230, 25.5, 45.0, 5.3]];
  for (const r of g1.slice(1)) pt(d1, 'SWING.launchShare', 0, r[0], { runs: [4.21, r[1]], hr: [.99, r[2]], avg: [.245, r[3]], k_pct: [24.3, r[4]], gb_share: [47.1, r[5]], edge_fb: [3.1, r[6]] }, { point: 'soft 1' });
  pt(d1, 'PIT.soft', 0.89, 1, { runs: [4.55, 4.21], hr: [1.12, .99], avg: [.252, .245], gb_share: [47.3, 47.1], edge_fb: [2.6, 3.1] }, { point: 'share 0', note: 'the report: soft 1 cools every band about 2 mph; pop-ups fall to 79 (target 82); runs drop 0.3' });
  pt(d1, 'PIT.soft', 0.89, 1, { runs: [4.53, 4.20], hr: [1.23, 1.10] }, { point: 'share 0.5' });
  pt(d1, 'PIT.soft', 0.89, 1, { runs: [4.52, 4.24], hr: [1.38, 1.24] }, { point: 'share 1' });
  pt(d1, 'SWING.launchShare', 0, 1, { lift_worth: [1.94, 0.06] }, { point: 'soft 0.89, seed 2; B4-SWPATH C1 bat', approx: true, note: "report 218: Lift's worth 1.94 at share 0 (seed 2; 0.61 on seed 1) and 0.02/0.06 at share 1 on both seeds; one seed shown" });
}

// =====================================================================
// R2.3n1 (state 247): the fielding levers. Head 223b557; checksum 893d326b. (stale)
// =====================================================================
lever('BALL.grassOn', "the floor of an air ball's first bounce (10 deg+, landing 150 ft+); 0.72 = off. j3b/j3b2 later ship 0.6 then 1.0", 'new_key', 'bounce speed fraction');
lever('BALL.mishitBox', 'center-tapper cut: widens the mishit box (f5)', 'tweak', 'box');
lever('BALL.onRun', 'on-the-run throw cost (with onRunCap; f4)', 'tweak', 'cost');
lever('BALL.pivot', 'double-play pivot time (s)', 'tune', 's');
lever('BALL.leadMargin', "defense's 'sure out' margin for the lead runner (s; literal 0.12 before n1)", 'new_key', 's');
lever('BALL.batterBox', "batter's time to first (fitted to Savant)", 'tune', 'box');
lever('BALL.ldLean', "a runner checked against a throw back on a caught liner (ft)", 'new_key', 'ft');
{
  const n1 = sweep('n1', 247, '223b557', { checksum: '893d326b', seeds: '1-3 (seasons), replay of 357k balls', source: 'tools/lib/audit/r23n1/out/' });
  n1.base = 'base (grassOn off = 0.72)';
  const ga = { 0.65: [-0.027, 4.9, 16.2, 55.4], 0.60: [-0.045, 3.6, 14.0, 53.7], 0.55: [-0.059, 2.9, 12.0, 51.4], 0.50: [-0.072, 2.6, 10.3, 48.9] };
  for (const [g, v] of Object.entries(ga)) dl(n1, 'BALL.grassOn', 0.72, +g, { runs: v[0] }, { point: 'replay (bases-empty balls, scaled to a team-game)', note: 'doubles share by band 7.7/19.5/58.4 -> ' + v[1] + ' / ' + v[2] + ' / ' + v[3] + ' % [real 9.6 / 14.9 / 56.9]' });
  dl(n1, 'BALL.grassOn', 0.72, 0.60, { runs: -0.076 }, { point: 'seasons, seed 1', note: 'noise +-0.05-0.09 on the difference' });
  pt(n1, 'BALL.grassOn', 0.72, 0.60, { ld_2b: [1.131, 1.001] }, { point: 'seasons', note: 'liner doubles 1.131 -> 1.001 [MLB 1.031]; liners conversion +0.196 -> +0.172' });
  pt(n1, 'BALL.mishitBox', 'off', 1.0, { center_tappers: [.290, .214], opp_tappers: [.188, .077], pull_tappers: [.145, .060], soft_gb_gap: [.0001, -.0077] });
  pt(n1, 'BALL.mishitBox', 'off', 1.4, { center_tappers: [.290, .186], opp_tappers: [.188, .054], pull_tappers: [.145, .042], soft_gb_gap: [.0001, -.0097] });
  dl(n1, 'BALL.mishitBox', 'off', 1.4, { runs: -0.123, gb_1b: -0.22 }, { point: 'seasons', note: 'soft grounders conversion +0.114 -> -0.041; sides collapse (232)' });
  pt(n1, 'BALL.onRun', 'off', '0.27 cap 2', { center_tappers: [.290, .152], opp_tappers: [.188, .151], pull_tappers: [.145, .078], soft_gb_gap: [.0001, -.0067] });
  dl(n1, 'BALL.onRun', 'off', '0.27 cap 2', { runs: -0.006, gb_1b: -0.19, gidp: -0.207 }, { point: 'seasons', note: 'the capped cost slows the DP feed too: the race lever and the double plays are tied' });
  pt(n1, 'BALL.onRun', 'off', '0.225 cap 2', { center_tappers: [.290, .095], opp_tappers: [.188, .116], pull_tappers: [.145, .049], soft_gb_gap: [.0001, -.0114] });
  // pivot: double plays on the same balls (MLB 8,939)
  pt(n1, 'BALL.pivot', 0.45, 0.65, { gidp: [0.839, 0.658] }, { point: 'seasons', note: 'DP on the same 61,952 balls 10,868 -> 8,485 [real 8,939]; relay success .85 -> .69 [.61]' });
  dl(n1, 'BALL.pivot', 0.45, 0.65, { runs: 0.060 }, { point: 'seasons (replay +0.101)', note: 'GB out +0.23 a team-game' });
  dl(n1, 'BALL.pivot', 0.45, 0.55, { runs: 0.046 }, { point: 'replay' });
  dl(n1, 'BALL.pivot', 0.45, 0.75, { runs: 0.156 }, { point: 'replay', note: 'DP 7,125; relay success .59' });
  dl(n1, 'BALL.leadMargin', 0.12, 0, { runs: -0.018 }, { point: 'seasons (noise); replay +0.034', note: 'DP 10,868 -> 10,782 alone; with pivot 0.65 the lead-runner share .51-.52 [.55]' });
  dl(n1, 'BALL.batterBox', 0.5, 0.6, { runs: -0.073 }, { point: 'replay; box 0.6', approx: true, note: 'the report prints 0.6 / 0.7 as DP 11,466 / 11,950 and runs -0.073 / -0.146; the base box value is not printed here, so per_unit is not computed', noPerUnit: true });
  dl(n1, 'BALL.ldLean', 'off', -8, { runs: -0.02 }, { point: 'replay', note: 'liner double-ups 136 -> 628 at -10 ft [real 673]; seasons -0.075 at -8 (mostly noise)' });
}

// =====================================================================
// R2.3s1 (state 248): sinker and hook levers, each alone. Head b9956b6 (not in repo); checksum 893d326b. (stale)
// =====================================================================
{
  const s1 = sweep('s1', 248, 'b9956b6', { checksum: '893d326b', seeds: '1-2 whiffs/league, 1-3 hangers, 1 ledger x 3 seasons', base: 'base: SI whiffs 22.5, K 25.06, runs 4.414, hangers SL 1.91 / FS 1.96 / all 1.56', source: 'tools/lib/audit/r23s1/out/ (sweeptab, hangtab, ledgertab)' });
  const sl = (id, label, kind, unit, o) => lever(id, label, kind, unit, o);
  sl('TYPE.SI.surprise', "SI's surprise (an unread batter expects the FF's ride)", 'tune', 'to 0');
  sl('TYPE.SI.bite', "SI's bite", 'tune', 'to 0');
  sl('TYPE.SI.moveSd', "SI's move spread", 'tune', 'to 0');
  sl('SI.chaseTerm', "SI's share of the chase term", 'emulated', 'to 0');
  sl('SWING.vaa.types.SI', "SI's vertical approach angle term", 'tune', 'to 0');
  sl('SI.allFive', "SI's five terms all to 0 (surprise, bite, moveSd, chase, vaa)", 'combo', 'to 0');
  sl('SWING.chase.FF_SI_FC', 'chase term to 0 on FF / SI / FC', 'emulated', 'to 0');
  sl('MOVE.hook.sc', "the throw scatter's weight inside the movement hook (per type)", 'emulated', 'fraction of 1');
  sl('TYPE.SL.moveSd', "SL's move spread", 'tune', 'to 0');
  sl('TYPE.FS.moveSd', "FS's move spread", 'tune', 'to 0');
  sl('MOVE.bridge.type.SL', "the bridge, SL's part", 'tune', 'x0.5');
  sl('MOVE.bridge.type.FS', "the bridge, FS's part", 'tune', 'x0.5');
  sl('PITCH.moveSurprise', 'move surprise', 'tune', 'x0.75');
  sl('PITCH.moveHide', 'move hide', 'tune', 'x1.25');
  sl('SWING.chaseMove', 'chase by movement', 'tune', 'off');
  sl('TYPE.reachAll', "per-type contact reach, every type fitted to MLB's whiffs (FF 1.041, SI 1.295, FC 1.083, SL 1.025, CU 1.053, CH 1.033, FS 0.963)", 'emulated', 'radius factor per type');
  const K0 = 25.06, R0 = 4.414;
  const d = (lv, from, to, o) => dl(s1, lv, from, to, o.d, { point: o.p, note: o.n });
  d('TYPE.SI.surprise', 'base', 0, { d: { 'whiff.SI': -1.5, k_pct: -0.34, runs: 0.069, 'ledger.largest_other': 0.040 }, p: 'seeds 1-2 whiffs; ledger one seed' });
  d('TYPE.SI.bite', 'base', 0, { d: { 'whiff.SI': -0.0, k_pct: -0.03, runs: 0.018 } });
  d('TYPE.SI.moveSd', 'base', 0, { d: { 'whiff.SI': -0.3, k_pct: -0.17, runs: 0.003 } });
  d('SI.chaseTerm', 'base', 0, { d: { 'whiff.SI': -1.6, k_pct: -0.27, runs: 0.062 }, n: 'out of the zone -5.9' });
  d('SWING.vaa.types.SI', 'base', 0, { d: { 'whiff.SI': -0.6, k_pct: -0.09, runs: 0.015 } });
  d('SI.allFive', 'base', 0, { d: { 'whiff.SI': -3.8, k_pct: -0.70, runs: 0.068, 'ledger.k_part': 0.045, 'ledger.ld_part': 0.051 }, n: 'closes 3.8 of the 8.4 point SI gap' });
  d('SWING.chase.FF_SI_FC', 'base', 0, { d: { 'whiff.SI': -1.7, 'whiff.FF': -1.5, 'whiff.FC': -1.7, 'whiff.FS': -0.8, k_pct: -0.88, runs: 0.080, 'ledger.k_part': 0.067 } });
  d('MOVE.hook.sc', 1, 0, { d: { 'whiff.SL': -0.2, 'whiff.FS': -0.0, k_pct: -0.13, runs: -0.041, 'hanger.SL': -1.79, 'hanger.FS': -2.02, 'hanger.all': -0.50, 'ledger.largest_other': -0.037 }, p: 'sc out of SL and FS hooks (emulated)', n: 'lands both hanger rows on MLB (0.12, -0.06) with K and runs flat' });
  d('MOVE.hook.sc', 1, 0.5, { d: { 'whiff.SL': -0.2, k_pct: -0.01, runs: -0.060, 'hanger.SL': -0.97, 'hanger.FS': 0.12, 'hanger.all': -0.19 }, p: 'SL hook only' });
  d('MOVE.hook.sc', 1, 0.5, { d: { 'whiff.FS': -0.7, k_pct: -0.00, runs: -0.007, 'hanger.SL': -0.13, 'hanger.FS': -0.48, 'hanger.all': 0.07 }, p: 'FS hook only' });
  d('TYPE.SL.moveSd', 'base', 0, { d: { 'whiff.SL': 1.5, 'whiff.CH': -0.7, k_pct: 0.15, runs: -0.012, 'hanger.SL': -0.64, 'hanger.FS': 0.50, 'hanger.all': -0.14 } });
  d('TYPE.FS.moveSd', 'base', 0, { d: { 'whiff.FS': 1.9, 'whiff.CU': 0.7, k_pct: 0.20, runs: -0.073, 'hanger.SL': -0.11, 'hanger.FS': -0.31, 'hanger.all': 0.09 } });
  d('MOVE.bridge.type.SL', 'base', 0.5, { d: { 'whiff.SL': -0.0, k_pct: -0.01, runs: -0.000, 'hanger.SL': -0.69, 'hanger.FS': 0.35, 'hanger.all': -0.05 } });
  d('MOVE.bridge.type.FS', 'base', 0.5, { d: { 'whiff.FS': -0.1, k_pct: -0.02, runs: -0.022, 'hanger.SL': -0.14, 'hanger.FS': -0.46, 'hanger.all': -0.06 } });
  d('PITCH.moveSurprise', 'base', 0.75, { d: { 'whiff.FS': -1.4, 'whiff.SL': -0.6, 'whiff.FC': -0.7, k_pct: -0.32, runs: 0.018, 'hanger.SL': -0.25, 'hanger.FS': 0.13, 'hanger.all': -0.11 } });
  d('PITCH.moveHide', 'base', 1.25, { d: { 'whiff.FS': -0.8, 'whiff.SL': -0.5, k_pct: -0.14, runs: -0.022, 'hanger.SL': -0.56, 'hanger.FS': -0.19, 'hanger.all': -0.23 } });
  d('SWING.chaseMove', 'on', 'off', { d: { 'whiff.FC': -0.4, 'whiff.FS': -0.3, k_pct: -0.01, runs: -0.038, 'hanger.SL': -0.24, 'hanger.FS': -0.16, 'hanger.all': -0.02 } });
  pt(s1, 'TYPE.reachAll', 'base', 'every type at MLB, radius mode', { k_pct: [25.06, 22.47], runs: [4.414, 4.576], hr: [1.18, 1.23], bb_pct: [8.67, 8.49], avg: [.242, .248] }, { note: 'whiffs SI 22.5 -> 13.6, FF 23.3 -> 22.0, FC 26.1 -> 22.6, SL 33.7 -> 32.8; ledger +0.115 (K +0.25, FB +0.06, PU -0.17)' });
  pt(s1, 'TYPE.reachAll', 'base', 'every type at MLB, foul mode', { k_pct: [25.06, 23.92], runs: [4.414, 4.601], bb_pct: [8.67, 8.96], avg: [.242, .247] }, { note: 'ledger +0.166' });
  pt(s1, 'TYPE.reachAll', 'base', 'SI alone at MLB, radius mode', { k_pct: [25.06, 23.54], runs: [4.414, 4.532], avg: [.242, .245] }, { note: 'ledger +0.085' });
  // the base hangers/whiffs for reference rows (before = base, after = MLB) are not rows: they are not lever moves.
}

// =====================================================================
// R2.3j3a (state 259): the depth link built and fitted. Head d6e1b22; stale.
// =====================================================================
lever('SWING.offLoss', 'offLoss (the off-center exit-speed loss; the runs hold in d-series)', 'tune', 'offLoss');
lever('SWING.collision', 'collision (the squared-up exit-speed lever)', 'tune', 'collision');
lever('SWING.depthLink', 'the depth link set (depthMap + depthPull + depthLoss, lateLoss 0) fitted to MLB fly-ball depth fifths (A)', 'combo', 'on / off');
lever('PITCH.devRead', "reads multiply the unread share by 1 + devRead x the throw's scatter in inches (Gate 1)", 'new_key', 'devRead', {});
lever('SWING.sprayLA', 'launch angle by spray (sprayLA)', 'tune', 'sprayLA');
lever('SWING.attack', "attack (the plane's LA offset)", 'tune', 'deg');
{
  const j3a = sweep('j3a', 259, 'd6e1b22', { checksum: null, seeds: '1-3', base: 'base (engine at d6e1b22)', source: 'tools/lib/audit/r23j3a/out/' });
  pt(j3a, 'SWING.depthLink', 'off', 'A: depthMap+depthPull+depthLoss (lateLoss 0)', { runs: [4.444, 3.153], hr: [1.178, 0.663], mean_la: [14.54, 16.25], opp_fb_hr: [17.8, 7.4], opp_fb_100: [20.5, 7.7], opp_fb_share: [43.3, 40.6], lift_slope_all: [0.3, -1.7], k_pct: [24.9, 25.7] }, { note: 'K +0.8 (the report); "depthLoss softens every ball, not only fly balls" (A: -1.29 runs from the ledger). opp 100+ after, opp share after as printed' });
  pt(j3a, 'PITCH.devRead', 0, 0.35, { runs: [3.153, 2.767], hr: [0.663, 0.608], mean_la: [16.25, 15.80], opp_fb_hr: [7.4, 7.3], lift_slope_all: [-1.7, -0.2] }, { point: 'B vs A', note: 'whiff slope per inch -0.38 -> +0.33 at 0 / 0.35 (target +0.35); K 29.1 at F; devRead raises the unread share (K +3 pts, SL whiffs 33 -> 40); runs -0.39 (B)' });
  pt(j3a, 'SWING.sprayLA', 'at B (about 1.475 fit)', 0.67, { runs: [2.767, 2.570], hr: [0.608, 0.484], mean_la: [15.80, 13.62], opp_fb_share: [40.4, 35.3], opp_fb_hr: [7.3, 5.9], opp_fb_100: [7.3, 5.5] }, { point: 'F = B + sprayLA 0.67 + attack 10.7 (two levers together)', note: 'sprayLA and attack moved together; mean LA falls 2.2' });
  dl(j3a, 'SWING.offLoss', 0.34, 0.14, { runs: 0.415, hr: 0.17 }, { point: 'hold probe at F (straight line)', note: 'runs 2.570 -> 2.985, 2.1 runs a unit; reaching 4.40 needs offLoss about -0.54, out of reach; opposite 100+ 9.0 %, HR 0.65' });
  dl(j3a, 'SWING.collision', 0.2277, 0.30, { runs: 2.84, hr: 1.436 }, { point: 'hold probe at F', note: 'runs 5.41, HR 1.92 at 0.30; 4.40 needs about 0.274 with HR about 1.41 (past 1.21); opposite HR rate 27 %' });
}
// the two probes above were registered before their levers: re-run order safe because lever() calls precede use at the end.

// =====================================================================
// R2.3j3c (state 265): the batted-ball mix. Head d77f59e; stale.
// =====================================================================
lever('SWING.launchCurveUnder', 'launchCurveUnder: the curve that turns under-contact into pop-ups (BAT.launchCurveUnder in the doc; 0.6082 at G+s2, then 0.166 in C2/C3)', 'tune', 'curve');
lever('SWING.offUnder', "offUnder: exit speed lost on under-contact (exit speed only, never launch angle)", 'tune', 'offUnder');
lever('SWING.heightLA', 'heightLA: launch angle by pitch height', 'tune', 'deg');
lever('SWING.depthLA', 'depthLA: launch angle added by contact depth (six knots at MLB depth-fifth edges)', 'new_key', 'on / off');
lever('POINT.G', 'point G: depthMap, depthPull, depthLoss, sprayLA 0.66, lateLoss 0, attack 10.35, devRead 0.21, PIT.deception deleted', 'combo', 'on / off');
lever('POINT.s2', 's2: TYPE[t].reach + grassOn 0.60 / grassFrom 150 / pivot 0.65 (emulated in j3c)', 'combo', 'on / off');
lever('POINT.C1', 'C1 = G + s2 + launchCurveUnder 0.166 (R2.3d1 re-fit) with depthLA off', 'combo', 'on / off');
lever('POINT.C2', 'C2 = C1 + depthLA (-21.36/-3.77/8.69/9.87/4.38/-2.46 deg)', 'combo', 'on / off');
lever('POINT.C3', 'C3 = C2 + offUnder 1.00 (mix closed, no hold)', 'combo', 'on / off');
{
  const j3c = sweep('j3c', 265, 'd77f59e', { checksum: '405e6d40', seeds: '1-3 (Lift worth seeds 1-2)', base: 'S = G + s2', source: 'tools/lib/audit/r23j3c/out/pts/*.txt, out/lift/' });
  const S = { popups: 3.72, fb95: 1.97, softfly: 2.74, liners: 4.98, grounders: 12.54, 'ledger.count6': -0.67, runs: 4.099, hr: 0.996, k_pct: 22.2, mean_la: 13.76, opp_fb_share: 35.3, opp_fb_hr: 12.6, opp_fb_100: 13.9, lift_slope_all: 0.8, lift_worth: -0.49 };
  const row = (a) => ({ popups: a[0], fb95: a[1], softfly: a[2], liners: a[3], grounders: a[4], 'ledger.count6': a[5], runs: a[6], hr: a[7], k_pct: a[8], mean_la: a[9], opp_fb_share: a[10], opp_fb_hr: a[11], opp_fb_100: a[12], lift_slope_all: a[13], lift_worth: a[14] });
  const mk = (a, b) => { const o = {}; const ra = row(a); for (const k of Object.keys(ra)) if (ra[k] != null && b[k] != null) o[k] = [b[k], ra[k]]; return o; };
  const P = (lv, from, to, a, b, o) => pt(j3c, lv, from, to, mk(a, b || S), o);
  // [popups, fb95, softfly, liners, grounders, count6, runs, hr, k, la, oppshare, opphr, opp100, liftslope, liftworth]
  P('SWING.launchCurveUnder', 0.6082, 0.30, [2.64, 1.99, 3.40, 5.34, 12.79, -0.37, 4.378, 1.039, 22.4, 11.32, 35.5, 10.8, 11.7, 0.3, -1.27]);
  P('SWING.launchCurveUnder', 0.6082, 0.90, [4.35, 1.94, 2.37, 4.69, 12.44, -0.87, 3.914, 0.982, 22.4, 15.30, 34.9, 14, 15.5, 0.9, 0.16]);
  P('SWING.offUnder', 0.7922, 0.60, [3.62, 2.22, 2.54, 4.99, 12.60, -0.51, 4.304, 1.134, 22.5, 13.46, 35.3, 15, 16.9, 0.7, -0.41]);
  P('SWING.offUnder', 0.7922, 1.00, [3.80, 1.75, 2.92, 4.91, 12.51, -0.82, 3.939, 0.922, 22.3, 13.95, 35.3, 11.2, 11.6, -0.3, -0.04]);
  P('SWING.heightLA', 10, 0, [3.83, 2.02, 2.76, 5.20, 12.13, -0.60, 4.195, 1.053, 22.4, 15.08, 35.2, 12.6, 13.8, 1.1, 0.92]);
  P('SWING.heightLA', 10, 20, [3.78, 1.99, 2.74, 4.52, 12.84, -0.81, 3.931, 0.972, 22.4, 12.41, 35.1, 12.6, 14.6, -1.6, -1.81], null, { note: 'Lift worth seed 1 only' });
  P('SWING.depthLA', 'off', 'six knots at MLB edges', [3.71, 2.04, 2.59, 4.70, 12.85, -0.73, 4.072, 1.006, 22.4, 13.07, 30.8, 10.8, 12.7, 0.4, -0.98], null, { note: 'lands MLB LA by depth; costs 4.5 pts of opposite share and about 0.5 of Lift worth; mix totals barely move' });
  // base engine to G, s2 (what the packet's start points did)
  const base = { popups: 2.70, fb95: 2.35, softfly: 2.63, liners: 5.78, grounders: 11.43, 'ledger.count6': 0.08, runs: 4.444, hr: 1.162, k_pct: 24.9, mean_la: 14.47, opp_fb_share: 43.4, opp_fb_hr: 17.4, opp_fb_100: 20.7, lift_slope_all: 0.2 };
  P('POINT.G', 'off', 'on', [3.08, 1.84, 2.89, 4.96, 11.88, -0.55, 3.901, 0.956, 24.8, 13.57, 35.3, 11.5, 12.7, 1.1, null], base);
  P('POINT.s2', 'off', 'on', [3.32, 2.41, 2.54, 5.73, 12.13, -0.08, 4.580, 1.211, 22.5, 14.69, 43.4, 19.5, 22.8, 0.4, null], base);
  // the combos from S
  P('POINT.C1', 'S', 'C1', [3.05, 2.39, 3.29, 5.26, 12.12, -0.32, 4.471, 1.186, 22.4, 13.26, 29.9, 10.3, 11.8, -0.4, null]);
  P('POINT.C2', 'S', 'C2', [2.65, 2.57, 3.72, 5.54, 11.79, -0.11, 4.669, 1.278, 22.2, 13.29, 29.4, 9.7, 11.3, -1.1, -2.81]);
  P('POINT.C3', 'S', 'C3', [2.68, 2.31, 3.98, 5.53, 11.70, -0.26, 4.490, 1.176, 22.4, 13.48, 29.3, 8.7, 9.9, -0.9, -3.32]);
  pt(j3c, 'SWING.offUnder', 0.7922, 1.00, { runs: [4.669, 4.490], hr: [1.278, 1.176], fb95: [2.57, 2.31], opp_fb_hr: [9.7, 8.7], opp_fb_100: [11.3, 9.9] }, { point: 'C2 -> C3 (the one-lever step that closed runs and HR with no hold)', note: 'a second reading of offUnder 1.00, on C2 instead of S', seeds: '1-3' });
}

// =====================================================================
// R2.3j3d (state 271; branch claude/r23j3d-lift): each candidate alone from C3. Head 5c43068; stale.
// =====================================================================
lever('SWING.pathDepthLA', "pathDepthLA: Swing Path scales Lift's LA by contact depth (tweak only)", 'tweak', 'dLA by depth');
lever('SWING.pathDepth', "pathDepth: Lift moves contact out front (inches a SD; tweak only)", 'tweak', 'in a SD');
lever('SWING.depthLoss', 'depthLoss: exit-speed multiplier by contact depth (to MLB EV by fifth in E1)', 'tune', 'table');
lever('SWING.pathPull', "pathPull: Lift's pull (OWNER'S CHOICE: 'Lift pulls more'; size 3.88 is the bridge's default)", 'tune', 'deg a SD', { owner_choice: true });
lever('SWING.pathSd', "pathSd: Lift's extra misses (OWNER'S CHOICE: 'misses a little more')", 'tune', 'SD', { owner_choice: true });
lever('POINT.K1', 'K1 = X3 (pathPull halved) + M3 (pathDepth 0.5) + E1 (depthLoss to MLB EV) on C3, no owner-choice change', 'combo', 'on / off');
{
  const j3d = sweep('j3d', 271, '5c43068', { checksum: '405e6d40', seeds: '1-2 (worth), 3 seasons (rest)', base: 'C3', source: 'tools/lib/audit/r23j3d/out/sweep.md (on claude/r23j3d-lift)' });
  const C3 = { lift_worth: -3.32, lift_hardfb_part: -4.55, lift_k_part: -1.51, runs: 4.490, hr: 1.176, mean_la: 13.48, popups: 2.68, fb95: 2.31, 'ledger.count6': -0.263, re_gap: 0.013 };
  const A = (lv, from, to, a, o) => pt(j3d, lv, from, to, { lift_worth: [C3.lift_worth, a[0]], lift_hardfb_part: [C3.lift_hardfb_part, a[1]], lift_k_part: [C3.lift_k_part, a[2]], runs: [C3.runs, a[3]], hr: [C3.hr, a[4]], mean_la: [C3.mean_la, a[5]], popups: [C3.popups, a[6]], fb95: [C3.fb95, a[7]], 'ledger.count6': [C3['ledger.count6'], a[8]], re_gap: [C3.re_gap, a[9]] }, o);
  // [worth, hardFB, K, runs, hr, la, pu, fb95, count6, regap]
  A('SWING.depthLA', 'C3', 'halved', [-1.73, -3.59, -1.42, 4.472, 1.050, 11.66, 2.27, 2.01, -0.261, -0.007], { point: 'D1' });
  A('SWING.depthLA', 'C3', 'deep knots only', [-1.70, -3.04, -1.36, 4.360, 0.934, 10.26, 2.12, 1.81, -0.356, -0.119], { point: 'D2' });
  A('SWING.depthLA', 'C3', 'off', [-1.16, -2.51, -1.34, 4.463, 0.935, 10.02, 1.97, 1.71, -0.322, -0.021], { point: 'L6' });
  A('SWING.launchCurveUnder', 0.166, 0.6082, [-1.74, -4.31, -1.37, 4.054, 1.130, 17.14, 4.33, 2.27, -0.721, -0.442], { point: 'L1' });
  A('SWING.launchCurveUnder', 0.166, 0.30, [-2.07, -4.30, -1.37, 4.304, 1.168, 14.86, 3.36, 2.31, -0.451, -0.185], { point: 'L2' });
  A('SWING.offUnder', 1.00, 0.7922, [-2.81, -4.91, -1.48, 4.669, 1.278, 13.29, 2.65, 2.57, -0.113, 0.192], { point: 'L3' });
  A('SWING.heightLA', 10, 0, [-2.51, -4.45, -1.49, 4.622, 1.285, 14.74, 2.77, 2.47, -0.173, 0.148], { point: 'L4' });
  A('SWING.heightLA', 10, 20, [-4.04, -4.23, -1.46, 4.207, 1.068, 12.13, 2.85, 2.23, -0.471, -0.281], { point: 'L5' });
  A('SWING.pathDepthLA', 'off', "MLB's shape (dLA 1.6 out front / 5.0 deep)", [-3.68, -3.64, -1.50, 4.539, 1.203, 13.45, 2.68, 2.36, -0.245, 0.057], { point: 'M1' });
  A('SWING.pathDepthLA', 'off', "MLB's size (0.9 / 2.6)", [-6.22, -3.37, -2.82, 4.474, 1.177, 13.37, 2.63, 2.31, -0.249, -0.009], { point: 'M2', note: 'the report: refuted j3c\'s "uniform offset by depth" cause (M1 -3.68)' });
  A('SWING.pathDepth', 0, 0.5, [-2.49, -2.60, -1.78, 4.438, 1.165, 13.32, 2.66, 2.31, -0.279, -0.051], { point: 'M3 (MLB size)' });
  A('SWING.pathDepth', 0, 2, [-0.20, 0.77, -1.75, 4.490, 1.178, 13.29, 2.71, 2.30, -0.307, 0.009], { point: 'M4', note: 'four times MLB\'s out-front shift; gains by riding C3\'s hot out-front exit speed: not a real fix' });
  A('SWING.depthLoss', 'C3 table', "MLB EV by fifth (E1)", [-1.19, -4.28, -1.01, 4.757, 1.276, 13.37, 2.68, 2.52, -0.080, 0.280], { point: 'E1' });
  A('SWING.sprayLA', 'C3', 0, [-2.19, -3.95, -1.90, 4.412, 1.120, 13.09, 2.60, 2.16, -0.326, -0.071], { point: 'E2' });
  A('SWING.pathPull', 3.88, 1.94, [-1.85, -4.84, -0.89, 4.512, 1.176, 13.30, 2.67, 2.33, -0.255, 0.026], { point: 'X3 (halved)' });
  A('SWING.pathPull', 3.88, 0, [-0.75, -5.36, 0.04, 4.500, 1.183, 13.37, 2.66, 2.33, -0.255, 0.018], { point: 'X1 (owner\'s choice; context)', note: 'pathPull 3.88 deg a SD adds K +3.98 a 600 PA to Lift\'s side; at 0 it is +0.39' });
  A('SWING.pathSd', 'C3', 0, [-3.18, -4.46, -1.51, 4.532, 1.178, 13.31, 2.66, 2.31, -0.261, 0.048], { point: 'X2 (owner\'s choice; context)', note: "Lift's misses barely matter" });
  A('POINT.K1', 'C3', 'X3 + M3 + E1', [-0.67, -3.52, -1.08, 4.694, 1.263, 13.31, 2.67, 2.47, -0.103, 0.219], { point: 'K1' });
}

// =====================================================================
// R2.3j3f (state 292): fielding / carry / swing levers on the head, low-power tercile. Head 09f8720 (js identical to current).
// =====================================================================
lever('FIELD.ofDepth', 'outfield depth (ft added; LF/RF 282, CF 325 at the head; later BALL.ofDeep)', 'tweak', 'ft');
lever('POS.OF.read', "outfielders' first step (read) on balls under 80 mph at 15-50 deg", 'emulated', 'multiplier');
lever('BALL.lift', 'carry (BALL.lift) on balls in the air under 80 mph at 15-50 deg', 'emulated', 'multiplier');
lever('POINT.OFcarry', 'OF +15 ft + carry x1.15', 'combo', 'on / off');
{
  const f = sweep('j3f', 292, '09f8720', { checksum: '405e6d40', seeds: '1-3 (and 4-6 where marked)', base: 'head 09f8720 seeds 1-3', source: 'tools/lib/audit/r23j3f/out/sweep/table.md' });
  const H = { lift_slope_all: 0.21, low_slope: -0.88, mid_slope: 1.35, high_slope: 1.07, runs: 4.444, hr: 1.162, popups: 2.70, re_gap: -0.05, weakfb_hit: 22.8, bloop_hit: 57.5 };
  const H4 = { lift_slope_all: 0.41, low_slope: -1.47, mid_slope: 0.53, high_slope: 1.71, runs: 4.515, hr: 1.239, popups: 2.76, re_gap: 0.03, weakfb_hit: 22.0, bloop_hit: 56.6 };
  const T = (lv, from, to, a, b, o) => pt(f, lv, from, to, { lift_slope_all: [b.lift_slope_all, a[0]], low_slope: [b.low_slope, a[1]], mid_slope: [b.mid_slope, a[2]], high_slope: [b.high_slope, a[3]], runs: [b.runs, a[4]], hr: [b.hr, a[5]], popups: [b.popups, a[6]], re_gap: [b.re_gap, a[7]], weakfb_hit: [+(b.weakfb_hit / 100).toFixed(4), +(a[8] / 100).toFixed(4)], bloop_hit: [+(b.bloop_hit / 100).toFixed(4), +(a[9] / 100).toFixed(4)] }, o);
  // [slope all, low, mid, high, runs, hr, pu, regap, weakFB hit %, bloop hit %]  (hit % as printed; bloops/weak are percents here)
  T('FIELD.ofDepth', 0, 15, [1.05, -1.11, 2.17, 2.28, 4.412, 1.169, 2.71, -0.09, 30.4, 64.4], H, { seeds: '1-3', note: 'paired replay of the head\'s own balls: low tercile -0.54 -> -0.84 (deeper outfielders also catch more hard fly balls)' });
  T('FIELD.ofDepth', 0, 15, [0.19, -1.15, 0.73, 1.42, 4.502, 1.234, 2.75, 0.01, 31.3, 64.7], H4, { seeds: '4-6' });
  T('FIELD.ofDepth', 0, -15, [1.99, 0.97, 3.29, 1.82, 4.702, 1.181, 2.74, 0.21, 16.2, 50.3], H, { seeds: '1-3', note: 'paired low -0.45; raises the slope only by letting hard fly balls over their heads' });
  T('FIELD.ofDepth', 0, -15, [1.40, -0.30, 1.88, 2.95, 4.857, 1.259, 2.76, 0.38, 16.2, 49.0], H4, { seeds: '4-6' });
  T('POS.OF.read', 1, 1.5, [0.16, -1.62, 2.10, -0.03, 4.401, 1.148, 2.74, -0.09, 25.9, 59.6], H, { seeds: '1-3', note: 'paired low -0.45' });
  T('BALL.lift', 1, 1.15, [0.56, 0.23, 1.05, 0.93, 4.408, 1.158, 2.71, -0.08, 19.7, 54.6], H, { seeds: '1-3', note: "paired low -0.55 (-0.01): the seasons' +1.1 gain is the path, not the lever" });
  T('BALL.lift', 1, 1.15, [0.70, -0.30, 1.92, 1.37, 4.528, 1.246, 2.75, 0.04, 21.9, 56.1], H4, { seeds: '4-6' });
  T('SWING.launchCurveUnder', 0.6082, 0.30, [0.63, -1.46, 0.44, 3.79, 4.638, 1.185, 1.84, 0.15, 23.2, 58.3], H, { seeds: '1-3', note: 'the swing levers move the middle and high terciles more than the low' });
  T('SWING.launchCurveUnder', 0.6082, 0.90, [0.50, -1.36, -0.01, 3.17, 4.167, 1.122, 3.42, -0.32, 23.4, 57.7], H, { seeds: '1-3' });
  T('SWING.heightLA', 10, 0, [0.54, -1.57, 1.69, 1.96, 4.619, 1.229, 2.76, 0.13, 22.6, 57.4], H, { seeds: '1-3' });
  T('SWING.heightLA', 10, 20, [-0.24, -2.48, -0.13, 1.84, 4.081, 1.093, 2.88, -0.42, 22.5, 58.0], H, { seeds: '1-3' });
  T('POINT.OFcarry', 'head', 'OF +15 + carry', [0.78, 0.19, 1.27, 1.35, 4.353, 1.164, 2.73, -0.14, 27.2, 61.6], H, { seeds: '1-3', note: 'paired low -0.91' });
  T('POINT.OFcarry', 'head', 'OF +15 + carry', [1.04, 0.08, 1.74, 1.00, 4.493, 1.229, 2.73, 0.00, 27.8, 62.6], H4, { seeds: '4-6' });
  // K1 as the base
  const K1 = { lift_slope_all: -0.04, low_slope: -0.81, mid_slope: 0.46, high_slope: 0.54, runs: 4.694, hr: 1.263, popups: 2.67, re_gap: 0.22, weakfb_hit: 17.1, bloop_hit: 53.8 };
  T('POINT.OFcarry', 'K1', 'K1 + OF +15 + carry', [-0.15, -1.24, -0.12, 1.81, 4.663, 1.255, 2.69, 0.18, 22.3, 60.4], K1, { seeds: '1-3', base: 'K1' });
}

// =====================================================================
// R2.3j3b (state 302): the build at K1 + depthLoss blend t, outfield 15 ft. Head cbd658e (js identical to current).
// =====================================================================
lever('SWING.depthLossBlend', "depthLoss blended from C3's table (t = 0) to E1's (t = 1)", 'tweak', 't');
lever('POINT.j3bBuild', 'j3b build at t = 0: G + s2 + C3 + K1 parts (pathPull 1.938, pathDepth 0.5) + FIELD.pos LF/RF 297, CF 340 (depthLoss at C3)', 'combo', 'on / off');
{
  const b = sweep('j3b', 302, 'cbd658e', { checksum: '405e6d40', seeds: '1-3 (mean of the three, per-seed in the report)', base: 'the head cbd658e (the before)', source: 'tools/lib/audit/r23j3b/out/table.md' });
  const B = { runs: m(4.366, 4.552, 4.415), hr: m(1.160, 1.184, 1.141), mean_la: m(14.50, 14.43, 14.47), opp_fb_hr: m(17.84, 17.47, 17.12), k_pct: m(24.89, 24.82, 24.98), gidp: m(0.821, 0.838, 0.811), popups: m(2.72, 2.72, 2.67), fb95: m(2.34, 2.37, 2.35), lift_slope_bip: 0.16 };
  const t0 = { runs: m(4.502, 4.461, 4.527), hr: m(1.178, 1.200, 1.113), mean_la: m(13.41, 13.51, 13.25), opp_fb_hr: m(8.42, 8.20, 7.64), k_pct: m(22.42, 22.53, 22.08), gidp: m(0.666, 0.674, 0.662), popups: m(2.71, 2.67, 2.67), fb95: m(2.35, 2.37, 2.27), lift_slope_bip: -0.32 };
  const both = (a) => { const o = {}; for (const k of Object.keys(a)) o[k] = [B[k], a[k]]; return o; };
  pt(b, 'POINT.j3bBuild', 'head', 't = 0 build', Object.assign(both(t0), { doubles: [m(1.60, 1.667, 1.602), m(1.29, 1.33, 1.33)], triples: [m(0.135, 0.146, 0.151), 0.05], 'whiff.SI': [22.1, 13.4], 'whiff.FF': [23.2, 21.8], 'whiff.FC': [26.1, 22.8], 'whiff.SL': [33.5, 32.5], 'whiff.CU': [33.5, 32.2], 'whiff.CH': [32.2, 31.3], 'whiff.FS': [32.7, 34.4], 'ledger.class.FB_out': [0.356, 0.051], 'ledger.class.LD_2B': [0.070, -0.186], 'ledger.class.K': [-0.305, -0.063], 'ledger.class.GB_1B': [0.206, 0.342], 'ledger.total_gap': [-0.049, 0.011] }), { note: 'whiffs by type from s1 values for the before (SI 22.1, FC 26.1, ...) as printed; ledger parts are the before\'s and t=0 rate parts; the build is G+s2+C3+K1 parts+outfield, so this is a combo' });
  const t05 = { runs: m(4.556, 4.556, 4.732), hr: m(1.206, 1.229, 1.197), mean_la: 13.36, opp_fb_hr: 10.45, k_pct: 22.23, gidp: 0.670, popups: 2.70, fb95: 2.42 };
  const t1 = { runs: m(4.679, 4.630, 4.683), hr: m(1.261, 1.257, 1.226), mean_la: 13.31, opp_fb_hr: 12.85, k_pct: 22.41, gidp: 0.667, popups: 2.68, fb95: 2.48 };
  const mk = (a, base) => { const o = {}; for (const k of Object.keys(a)) o[k] = [base[k], a[k]]; return o; };
  pt(b, 'SWING.depthLossBlend', 0, 0.5, mk(t05, t0), { point: 't 0 -> 0.5', note: 'the opposite fly balls\' HR rate rises with t: 8.1 / 10.5 / 12.9 % at 0 / 0.5 / 1 (both tables give the deepest contact about 1.25x EV)' });
  pt(b, 'SWING.depthLossBlend', 0, 1, mk(t1, t0), { point: 't 0 -> 1' });
}

// =====================================================================
// R2.3j3b2 (state 316): three more levers on j3b's closest point. Head 10472aa (js identical).
// =====================================================================
lever('SWING.depthDeep', "depthDeep (new): the exit speed kept at depthLoss's deepest knot (-1.73 in, the opposite-field end); C3's was 1.2439", 'new_key', 'multiplier');
lever('BALL.ofDeep', 'ofDeep (new): feet added along each outfielder\'s angle (FIELD.pos back at 282/325); the bound is 15', 'new_key', 'ft');
lever('POINT.j3b2Fit', 'j3b2 fitted point: depthDeep 0.975, ofDeep 15, grassOn 1.0 (on j3b\'s t = 0 point)', 'combo', 'on / off');
{
  const b2 = sweep('j3b2', 316, '10472aa', { checksum: '405e6d40', seeds: '4-7 for the fit points; 1-3 for the judged point', base: "j3b's closest point (t = 0)", source: 'tools/lib/audit/r23j3b2/out/fit/, out/after/judge.txt' });
  // the three levers together, seeds 1-3 means; the base is j3b's t=0 means (state 302), flagged
  const t0 = { runs: m(4.502, 4.461, 4.527), hr: m(1.178, 1.200, 1.113), mean_la: m(13.41, 13.51, 13.25), opp_fb_hr: m(8.42, 8.20, 7.64), k_pct: m(22.42, 22.53, 22.08), gidp: m(0.666, 0.674, 0.662), popups: m(2.71, 2.67, 2.67), fb95: m(2.35, 2.37, 2.27), doubles: m(1.29, 1.33, 1.33), triples: 0.05, lift_slope_bip: -0.32 };
  const a = { runs: m(4.377, 4.360, 4.422), hr: m(1.103, 1.111, 1.095), mean_la: m(13.29, 13.47, 13.41), opp_fb_hr: m(6.33, 6.05, 6.36), k_pct: m(22.52, 22.40, 22.19), gidp: m(0.622, 0.642, 0.646), popups: m(2.706, 2.706, 2.614), fb95: m(2.237, 2.247, 2.231), doubles: m(1.592, 1.594, 1.612), triples: m(0.064, 0.072, 0.075), lift_slope_bip: -0.36, bloop_hit: m(.636, .651, .633) };
  const o = {}; for (const k of Object.keys(a)) o[k] = [t0[k] !== undefined ? t0[k] : null, a[k]];
  pt(b2, 'POINT.j3b2Fit', "j3b t=0 point", 'depthDeep 0.975 + ofDeep 15 + grassOn 1.0', o, { note: 'the three levers move 4+ numbers at once; the before values are the t = 0 means from 302 (bloops and others beside j3b2\'s own before: head .572/.588/.565). HR also on seeds 4-6: 1.133/1.186/1.161 (the closest point there 1.236)' });
  dl(b2, 'POINT.j3b2Fit', "j3b t=0 point", 'depthDeep 0.975 + ofDeep 15 + grassOn 1.0', { 'ledger.class.FB_HR': -0.074, 'ledger.class.GB_out': -0.084, 'ledger.class.GB_1B': 0.056, 'ledger.class.FB_out': -0.299, 'ledger.class.K': 0.251, 'ledger.total_gap': -0.055 }, { seeds: '1-3 pooled', note: 'rate parts against the before (the head), seeds 1-3 pooled; FB_out and K are on the list and toward MLB; total.gap -0.049 -> -0.104; LD_2B and LD_3B are back inside 0.05 (j3b moved them -0.256 and -0.057)' });
  // fit points (seeds 4-7): (depthDeep, ofDeep, grassOn) -> (opp 100+ %, doubles)
  const fit = [['A', 1.10, 15, 0.80, 8.58, 1.442], ['B', 1.20, 15, 1.00, 9.45, 1.658], ['C', 1.03, 15, 0.97, 8.31, 1.599], ['D', 0.99, 15, 0.99, 8.11, 1.597], ['E', 0.975, 15, 1.0, 7.99, 1.610]];
  for (const r of fit) pt(b2, 'POINT.j3b2Fit', "j3b t=0 point", r[0] + ' (depthDeep ' + r[1] + ', ofDeep ' + r[2] + ', grassOn ' + r[3] + ')', { opp_fb_100: [null, r[4]], doubles: [null, r[5]] }, { seeds: '4-7', note: 'secant fit point; the three levers move together, no single-lever delta' });
  // offset information points: (triples, bloops, doubles) at depthDeep 0.975, grassOn 1.0, seeds 4-7
  const off = [[15, 0.068, .633, 1.610], [7.5, 0.095, .612, 1.649], [0, 0.137, .568, 1.743]];
  for (const r of off.slice(0, 2)) pt(b2, 'BALL.ofDeep', 0, r[0], { triples: [off[2][1], r[1]], bloop_hit: [off[2][2], r[2]], doubles: [off[2][3], r[3]] }, { seeds: '4-7', note: 'information points; before = offset 0. No offset in 0-15 puts both bloops and triples inside their bands' });
}

// =====================================================================
// R2.3k4b (state 287): the pitch scatter levers, each alone on k4's closest point. Head 9158fbd; stale (js differs).
// =====================================================================
lever('CPU.pitch.typeSpot', "k4's type spot (per-type residual offset) with zone scale refit; the 'k4 point' is zone x1.28", 'new_key', 'on / off');
lever('PITCH.relDraw', 'a per-throw release draw (in; 1.1 / 0.7 at k4b\'s first lever, 1.2 / 0.8 in the set)', 'new_key', 'in x / z');
lever('PITCH.relType', 'type release offsets at MLB means (SD x relt; across-pitcher SD scaled)', 'new_key', 'relt');
lever('CPU.pitch.spotSpread', "the type spot's spread across pitchers (spts) at MLB's", 'new_key', 'x of MLB');
lever('PITCH.Command', 'Command scatter x1.2 (pitch-to-pitch)', 'tune', 'x');
lever('MOVE.break', 'break scatter x1.25', 'tune', 'x');
lever('PITCH.driftx', 'per-game aim drift on x (in)', 'new_key', 'in');
lever('PITCH.relc', "the plate follows the release offset (relc: 1 = 1:1)", 'new_key', 'relc');
lever('POINT.k4bSet', "k4b's named set: relt 0.7, relx 1.2, relz 0.8, spts 1, driftx 3.5, relc 1, zone x1.66", 'combo', 'on / off');
lever('CPU.pitch.zoneScale', 'the zone scale (k4 refits it for each set)', 'new_key', 'x');
{
  const k = sweep('k4b', 287, '9158fbd', { checksum: '405e6d40', seeds: 'matched s1/s2 (s1 shown), season s1-3 means', base: "k4's closest point (zone x1.28)", source: 'tools/lib/audit/r23k4b/out/summary.txt' });
  const K4 = { matched_share: 21.89, gap_x: 4.75, gap_z: 5.81, zone_pct: 48.80, chase_pct: 28.96, bb_pct: 8.82, runs: m(4.38, 4.34, 4.44) };
  const mkk = (a, base) => ({ matched_share: [base.matched_share, a[0]], gap_x: [base.gap_x, a[1]], gap_z: [base.gap_z, a[2]], zone_pct: [base.zone_pct, a[3]], chase_pct: [base.chase_pct, a[4]], bb_pct: [base.bb_pct, a[5]], runs: [base.runs, a[6]] });
  // [matched s1, gap x, gap z, zone, chase, bb, runs mean]
  pt(k, 'CPU.pitch.typeSpot', 'none (before)', 'k4 point', { matched_share: [16.58, 21.89], gap_x: [4.99, 4.75], gap_z: [6.27, 5.81], zone_pct: [49.45, 48.80], chase_pct: [28.58, 28.96], bb_pct: [8.90, 8.82], runs: [m(4.37, 4.55, 4.41), m(4.38, 4.34, 4.44)], hr: [1.162, 1.176], k_pct: [24.90, 25.45] }, { base: 'before (no typeSpot)', note: 'the zone scale is x1.28 at the k4 point' });
  pt(k, 'PITCH.relDraw', 0, '1.1 / 0.7 in', mkk([21.64, 4.82, 5.84, 48.81, 28.99, 8.84, m(4.44, 4.32, 4.41)], K4));
  pt(k, 'PITCH.relType', 'off', 'MLB means, SD x1', mkk([20.48, 4.94, 5.91, 48.80, 29.02, 8.77, m(4.50, 4.35, 4.37)], K4), { note: 'type release alone lands the matched share in band with BB and zone where k4 left them (zone still -0.65)' });
  pt(k, 'CPU.pitch.spotSpread', 'off', 'x1 (MLB)', mkk([21.01, 4.88, 6.00, 47.49, 27.95, 10.51, m(4.67, 4.74, 4.77)], K4), { note: 'every plate lever pulls zone % down 1.3-3 pts and BB up 1.6-2.2: the zone scale needs a refit' });
  pt(k, 'PITCH.Command', 1, 1.2, mkk([20.75, 5.14, 5.76, 46.40, 27.98, 11.05, m(4.70, 4.63, 4.76)], K4), { note: 'widens the pitch-to-pitch spread past MLB; ledger LD context +0.046' });
  pt(k, 'MOVE.break', 1, 1.25, mkk([21.82, 4.78, 5.86, 48.72, 29.05, 8.79, m(4.34, 4.36, 4.41)], K4), { note: "break doesn't help the gap" });
  pt(k, 'PITCH.driftx', 0, 3.5, mkk([21.00, 5.09, 5.79, 46.50, 28.09, 11.01, m(4.75, 4.73, 4.71)], K4), { note: 'ledger GB -0.054' });
  pt(k, 'POINT.k4bSet', 'k4 point', 'the named set (zone x1.66)', { matched_share: [21.89, 19.10], gap_x: [4.75, 5.58], gap_z: [5.81, 5.82], zone_pct: [48.80, 49.52], chase_pct: [28.96, 29.73], bb_pct: [8.82, 9.17], runs: [m(4.38, 4.34, 4.44), m(4.39, 4.42, 4.58)], hr: [1.176, 1.151], k_pct: [25.45, 25.17] }, { note: 'passes the k4 rule as written on k4b\'s own tweak; later builds (k4c) read BB 9.29-9.46 at the same set' });
}

// =====================================================================
// R2.3k4c (state 301): the scatter built. Head 23c020c (js identical).
// =====================================================================
lever('POINT.k4cA', "k4c point A: relt 1, relc 1.05, zone x1.71 (built: PITCH.relType/relt/relThrow/relc, CPU.pitch.typeSpot/spotSd/drift/zoneScale)", 'combo', 'on / off');
lever('POINT.k4cB', "k4c point B (k4b's): relt 0.7, relc 1, zone x1.66", 'combo', 'on / off');
{
  const c = sweep('k4c', 301, '23c020c', { checksum: '405e6d40', seeds: 'matched/gap s1 (s2 in note), zone/BB/chase s1-2 or s1-3, runs s1-3', base: 'before (23c020c)', source: 'tools/lib/audit/r23k4c/out/' });
  const BF = { matched_share: 16.58, gap_x: 4.99, gap_z: 6.27, zone_pct: 49.45, bb_pct: 8.90, chase_pct: 28.63, runs: m(4.37, 4.55, 4.41), hr: 1.162, k_pct: 24.90, link_rx: null, link_rz: null };
  const mk = (a) => ({ matched_share: [BF.matched_share, a[0]], gap_x: [BF.gap_x, a[1]], gap_z: [BF.gap_z, a[2]], zone_pct: [BF.zone_pct, a[3]], bb_pct: [BF.bb_pct, a[4]], chase_pct: [BF.chase_pct, a[5]], runs: [BF.runs, a[6]], k_pct: [BF.k_pct, a[7]], link_rx: [null, a[8]], link_rz: [null, a[9]] });
  pt(c, 'POINT.k4cA', 'before', 'A', mk([18.14, 5.80, 5.96, 49.52, 9.46, 29.79, m(4.49, 4.58, 4.50), 25.03, 0.23, 0.18]), { note: 'HR 1.12-1.19 (range). Fails matched s1, gap x s1 (+3.02 %), BB. At relt 1 the between-pitcher release gap is 1.37x MLB (x) / 1.22x (z)' });
  pt(c, 'POINT.k4cB', 'before', 'B', mk([19.09, 5.55, 5.83, 49.50, 9.29, 29.80, m(4.54, 4.54, 4.52), 25.15, 0.18, 0.13]), { note: 'HR 1.12-1.20 (range); fails BB alone, by 0.01 (cap 9.28). seeds BB 9.16 / 9.11 / 9.61' });
  pt(c, 'POINT.k4cB', 'before', 'B (seed 1, run alone)', { time_s: [m(54.9, 55.0, 55.2), m(60.2, 57.8)] }, { note: 'over the +3 % cap (+5 to +10 %); the build with every key off 59.0 s: most of the cost is placeOf\'s id hashes per pitcher and type, not the per-throw draws; k4d fixed it with lazy draws (+2.1 %)' });
  pt(c, 'CPU.pitch.zoneScale', 1.66, 1.70, { matched_share: [19.09, 19.19], gap_x: [5.55, 5.54], gap_z: [5.83, 5.81], zone_pct: [49.50, 49.69], bb_pct: [9.29, 9.27], chase_pct: [29.80, 29.82], runs: [m(4.54, 4.54, 4.52), m(4.53, 4.56, 4.62)], k_pct: [25.15, 24.93] }, { point: 'B at zone x1.70 (information only)', note: 'BB comes inside 0.38 but seed 3 runs go to 4.62: no zone scale in the band passes everything' });
  pt(c, 'PITCH.relType', 1, 0.7, { link_rx: [0.23, 0.18], link_rz: [0.18, 0.13], matched_share: [18.14, 19.09], gap_x: [5.80, 5.55], bb_pct: [9.46, 9.29] }, { point: 'relt 1 -> 0.7 (A -> B; relc 1.05 -> 1 and zone x1.71 -> 1.66 move too)', approx: true, noPerUnit: true });
  pt(c, 'PITCH.relc', 1.0, 1.05, { link_rx: [0.18, 0.23], link_rz: [0.13, 0.18] }, { point: 'B vs A, read as relc; relt and zone also differ', approx: true, noPerUnit: true, note: 'k4c fitted relc on seed 1 at zone x1.66: 1.05 reads +0.23 / +0.17' });
}

// =====================================================================
// R2.3k4d (state 310): zone scale by count group. Head a32c233 (js identical).
// =====================================================================
lever('CPU.pitch.zoneScaleCount', 'zone scale by count group (za = even or ahead, zb = behind; a cell cap of 0.98 on every zone fraction)', 'new_key', 'x');
lever('POINT.k4dClosest', 'k4d closest point: za 1.426, zb at the cap (3), k4c build + lazy offsets + count zone scales', 'combo', 'on / off');
{
  const d = sweep('k4d', 310, 'a32c233', { checksum: '405e6d40', seeds: 'seed 1 (calibration); 1-3 for the closest point', base: 'before (a32c233): zone even/ahead 46.67, behind 57.16, league 49.45', source: 'tools/lib/audit/r23k4d/out/' });
  const Z = { zone_ea: 46.67, zone_behind: 57.16, zone_pct: 49.45 };
  for (const [s, ea, bh, lg] of [[1.5, 45.95, 52.97, 47.86], [1.6, 47.21, 52.89, 48.69], [1.7, 48.39, 53.08, 49.58]])
    pt(d, 'CPU.pitch.zoneScaleCount', 1, s, { zone_ea: [Z.zone_ea, ea], zone_behind: [Z.zone_behind, bh], zone_pct: [Z.zone_pct, lg] }, { point: 'za = zb = ' + s + ', build with the scatter on', note: 'the before is the unchanged head, not the build at 1.0 (k4e: the build at 1/1 reads 36.50 / 42.30); per_unit is therefore against the head, not the build', noPerUnit: true });
  pt(d, 'POINT.k4dClosest', 'before', 'closest', { zone_ea: [46.67, 44.69], zone_behind: [57.16, 53.29], zone_pct: [49.45, 47.16], bb_pct: [8.90, 10.82], chase_pct: [28.63, 28.34], runs: [m(4.37, 4.55, 4.41), m(4.79, 4.78, 4.78)], hr: [1.162, m(1.17, 1.19, 1.11)], k_pct: [24.90, 24.68], matched_share: [m(16.58, 16.80), m(17.44, 17.54)], gap_x: [4.99, 5.90], gap_z: [6.27, 6.17], 'ledger.gb_part': [null, -0.042] }, { note: "the behind group's zone % stops at about 53.2 however far zb goes (cell cap 0.98): MLB 54.83 (box) / 57.28 (attack zone) unreachable. BB: BB % of all PAs 10.82 (10.74 in the table); PAs reaching behind 48.9 -> 51.6 %" });
}

// =====================================================================
// R2.3k4e (state 315): the link rho and the spread by count. Head 10472aa (js identical).
// =====================================================================
lever('PITCH.relc.k4e', 'relc after the offsets are linked across types (rho 0.428 / 0.478 release, 0.342 / 0.416 plate spot)', 'new_key', 'relc');
lever('PITCH.countSd', "Command's scatter by count group (0-0 / even / ahead / behind)", 'new_key', 'x');
lever('CPU.pitch.zoneScaleCount.k4e', 'za / zb zone scales (k4e fit points pA..q4)', 'new_key', 'x');
{
  const e = sweep('k4e', 315, '10472aa', { checksum: '405e6d40', seeds: '1 (fit probes)', base: 'build, levers at 1 (zone 36.50 / 42.30)', source: 'tools/lib/audit/r23k4e/out/fit/, out/runs/' });
  for (const [rc, rx, rz] of [[0.9, .166, .115], [1.05, .187, .132], [1.2, .217, .150], [1.35, .243, .167], [1.5, .265, .182]])
    pt(e, 'PITCH.relc.k4e', 1.35, rc, { link_rx: [.243, rx], link_rz: [.167, rz] }, { point: 'relc grid, every fitted lever at 1', note: 'the same grid read earlier on k4c/k4d (unlinked offsets): 1.05 -> +0.23 / +0.16-0.18; here 1.05 -> +0.187 / +0.132 (z outside +-0.04 once the offsets are linked)' });
  // fit points: [zone ea, zone behind, between x, between z, spread 00/even/ahead/behind]
  const base = { zone_ea: 36.50, zone_behind: 42.30, between_x: 2.83, between_z: 2.78, spread_00: 1.050, spread_even: 1.093, spread_ahead: 1.161, spread_behind: 1.103 };
  const pts = [['pA (za 1.4, zb cap, countSd 1)', 44.06, 52.44, 2.75, 2.74, .889, .975, 1.079, .889], ['pB (1.4 / cap, countSd .95/.92/.86/.90)', 45.38, 54.58, 2.81, 2.73, .868, .947, 1.040, .844], ['pC (1.6 / cap, as pB)', 48.54, 54.27, 2.79, 2.72, .812, .886, 1.002, .842], ['pD (1.3 / 1.6, as pB)', 43.69, 54.85, 2.77, 2.72, .901, .974, 1.058, .846], ['q3 (1.5 / cap, countSd 1.33/1.16/.79/1.15)', 43.11, 49.10, 2.80, 2.70, 1.023, 1.019, 1.007, .976], ['q1 (1.5 / cap, behind 1.25)', 43.06, 46.35, 2.78, 2.72, 1.028, 1.021, 1.004, 1.041], ['q2 (1.7 / cap, as q1)', 45.58, 46.97, 2.76, 2.71, .998, .961, .965, 1.022], ['q4 (1.6 / cap, 1.25/1.10/.80/1.35)', 45.40, 44.20, 2.78, 2.70, .967, .966, .989, 1.091]];
  for (const p of pts) pt(e, 'CPU.pitch.zoneScaleCount.k4e', 'levers at 1', p[0], { zone_ea: [base.zone_ea, p[1]], zone_behind: [base.zone_behind, p[2]], between_x: [base.between_x, p[3]], between_z: [base.between_z, p[4]], spread_00: [base.spread_00, p[5]], spread_even: [base.spread_even, p[6]], spread_ahead: [base.spread_ahead, p[7]], spread_behind: [base.spread_behind, p[8]] }, { note: 'za, zb and countSd move together at each point' });
  pt(e, 'PITCH.countSd', 'off', "q2 vs pA: countSd 1 -> 1.33/1.16/.79/1.25 (with za 1.4 -> 1.7)", { zone_behind: [52.44, 46.97], spread_behind: [.889, 1.022] }, { note: "widening the behind spread back to MLB's pushes the behind pitches out of the box again: behind zone % falls 5.5 points" });
}

// =====================================================================
// R2.3k4f (state 326): count factors on the type gaps. Head 246020a (js identical).
// =====================================================================
lever('CPU.pitch.typeSpotCount', "count factors on k4's residual type spot (per type; MLB's gap in the group / its even-and-ahead gap)", 'new_key', 'on / off');
lever('PITCH.countSd.behind', "the behind-count Command scatter (countSd, behind group)", 'new_key', 'x');
lever('CPU.pitch.spotSdScale', "spotSd (the type spot's across-pitcher spread) scale", 'emulated', 'x');
{
  const f = sweep('k4f', 326, '246020a', { checksum: '405e6d40', seeds: '1 (fit probes)', base: "k4e's q2 (za 1.7, zb cap, countSd 1.33/1.16/.79/1.25)", source: 'tools/lib/audit/r23k4f/out/fit/' });
  const q2 = { zone_ea: 45.58, zone_behind: 46.97, between_x: 2.76, between_z: 2.71, matched_share: 17.37, spread_00: .998, spread_even: .961, spread_ahead: .965, spread_behind: 1.022 };
  pt(f, 'CPU.pitch.typeSpotCount', 'off', 'on (point a, same za/zb/countSd)', { zone_ea: [q2.zone_ea, 47.30], zone_behind: [q2.zone_behind, 50.39], between_x: [q2.between_x, 2.81], between_z: [q2.between_z, 2.73], matched_share: [q2.matched_share, 16.76], spread_00: [q2.spread_00, .993], spread_even: [q2.spread_even, .957], spread_ahead: [q2.spread_ahead, .962], spread_behind: [q2.spread_behind, 1.020] }, { note: 'count factors moved the behind zone % about +4.7 points from k4e\'s q2' });
  const a = { zone_behind: 50.39, spread_behind: 1.020, zone_ea: 47.30, matched_share: 16.76, between_x: 2.81, between_z: 2.73 };
  for (const [cs, zb, sb, ze, ms, bx, bz, nm] of [[1.21, 51.70, .997, 46.97, 16.97, 2.79, 2.69, 'e'], [1.10, 54.77, .940, 47.31, 17.05, 2.79, 2.75, 'g'], [1.00, 57.29, .890, 47.02, 17.42, 2.78, 2.71, 'c']])
    pt(f, 'PITCH.countSd.behind', 1.25, cs, { zone_behind: [a.zone_behind, zb], spread_behind: [a.spread_behind, sb], zone_ea: [a.zone_ea, ze], matched_share: [a.matched_share, ms], between_x: [a.between_x, bx], between_z: [a.between_z, bz] }, { point: 'point ' + nm, note: 'the behind zone % reaches MLB 57.28 only at a behind spread of 0.89x MLB (k4e needed 0.77x)' });
  pt(f, 'CPU.pitch.spotSdScale', 1, 0, { zone_behind: [51.70, 54.28], between_x: [2.79, 2.65], between_z: [2.69, 2.33], zone_ea: [46.97, 48.38] }, { point: 'f vs e (countSd behind 1.21)', note: 'the between part stays 27-29 % over MLB on x even with the spot offsets off: the rest is the release link at relc 1.35' });
  pt(f, 'CPU.pitch.spotSdScale', 1, 0, { zone_behind: [50.39, 52.50], between_x: [2.81, 2.61], between_z: [2.73, 2.36], zone_ea: [47.30, 48.16], matched_share: [16.76, 17.22] }, { point: 'b vs a (countSd behind 1.25)' });
  // the type gaps by count at point e (engine; MLB)
  pt(f, 'CPU.pitch.typeSpotCount', 'k4e q2', 'point e', { type_gap_00: [10.44, 8.31], type_gap_even: [11.58, 10.38], type_gap_ahead: [11.07, 11.72], type_gap_behind: [10.50, 8.09] }, { note: "the count shape reaches MLB at 0-0, ahead and behind (within 0.3 in) but not even counts (10.4 against 16.6): the factor scales k4's residual, so a flat engine gap can't reach it" });
}

// =====================================================================
// R2.3r2 (state 300) and r3 (state 304): the error and wild-pitch levers. Heads 2e9bffa / a32c233 (js identical).
// =====================================================================
lever('ERR.cut', 'ERR.ground 0.032 -> 0.01536, ERR.throw 0.018 -> 0.00864 (x0.48), ERR.fly 0.009 -> 0.00225 (x0.25) (r2)', 'tune', 'x of the old values');
lever('ERR.adv', 'ERR.adv: the chance an outfield hit or a relay moves the runners one more base on an error (r2)', 'new_key', 'chance');
lever('WP.scale', "WP.scale: wild-pitch and passed-ball chance x r1's location grid (r3)", 'new_key', 'x');
lever('WP.bk', 'WP.bk: balk / pickoff-throw error chance per open pitch (r3)', 'new_key', 'chance');
lever('WP.k3', 'WP.k3: dropped third strike chance in the dirt (r3)', 'new_key', 'chance');
lever('POINT.r2r3', 'the combined candidate: r2 (ERR cut + ERR.adv 0.0224) + r3 (WP.scale 1.576, WP.bk 0.00145, WP.k3 0.0451)', 'combo', 'on / off');
{
  const r2 = sweep('r2', 300, '2e9bffa', { checksum: '405e6d40', seeds: '1-3', base: 'the before (2e9bffa)', source: 'tools/lib/audit/r23r2/out/' });
  const B = { roe: m(0.511, 0.497, 0.490), total_errors: m(0.511, 0.497, 0.490), earned_share: m(.913, .914, .911), runs: m(4.366, 4.552, 4.415), hr: m(1.160, 1.184, 1.141), unearned_pg: 0.39, adv_errors: 0 };
  pt(r2, 'ERR.cut', 1, 0.48, { roe: [B.roe, m(0.236, 0.240, 0.224)], total_errors: [B.total_errors, m(0.392, 0.396, 0.386)], earned_share: [B.earned_share, m(.936, .939, .940)], runs: [B.runs, m(4.296, 4.392, 4.346)], hr: [B.hr, m(1.16, 1.22, 1.14)], unearned_pg: [0.39, m(0.276, 0.269, 0.259)], adv_errors: [0, m(0.156, 0.157, 0.162)], 'ledger.roll.GB.rate': [0, -0.113], 'ledger.group.hardGB.conv': [0, -0.064], 'ledger.group.softGB.conv': [0, -0.057] }, { noPerUnit: true, note: 'this row is r2\'s whole candidate (ERR cut + ERR.adv 0.0224 together, ground/throw x0.48, fly x0.25). The ROE cut alone took about 0.12 unearned runs; unearned fell 0.38-0.40 -> 0.27; ledger parts are the pooled seeds 1-3 changes' });
  for (const [adv, a] of [[0.02, 0.135], [0.022, 0.145], [0.03, 0.204]]) pt(r2, 'ERR.adv', 0, adv, { adv_errors: [0, a] }, { note: 'the fit line puts 0.15 at ERR.adv 0.0224; earned share flat .936-.943 across 0.02-0.03', approx: true, noPerUnit: true });
  pt(r2, 'ERR.adv', 0.02, 0.03, { adv_errors: [0.135, 0.204] }, { note: 'earned share does not move (.936-.943 at every point)' });
  const r3 = sweep('r3', 304, 'a32c233', { checksum: 'dff1c446', seeds: '1-3', base: 'the before (a32c233) seasons', source: 'tools/lib/audit/r23r3/out/after/judge.json' });
  // r3 on r2's own candidate: the report's "after" column is r2 + r3
  pt(r3, 'POINT.r2r3', 'before', 'r2 + r3 (fitted values)', { wp: [0, m(0.291, 0.265, 0.302)], pb: [0, m(0.051, 0.058, 0.056)], bk_poe: [0, m(0.072, 0.068, 0.063)], roe: [B.roe, m(0.215, 0.229, 0.219)], adv_errors: [0, m(0.150, 0.146, 0.158)], total_errors: [B.total_errors, m(0.399, 0.408, 0.407)], earned_share: [B.earned_share, m(.940, .941, .934)], runs: [B.runs, m(4.464, 4.391, 4.434)], hr: [B.hr, m(1.182, 1.195, 1.133)], unearned_pg: [0.38, 0.275] }, { note: 'gametest checksum changed 405e6d40 -> dff1c446 (new events). Runs -0.014 against the before: r2\'s cut of runs from errors almost exactly offset by r3\'s new runs. Unearned by source: ROE .132 -> .063, adv .029, PB .014, poe .008, placed runner .079 -> .078, other .171 -> .085' });
  pt(r3, 'WP.scale', 0, 1.576, { wp: [0, m(0.291, 0.265, 0.302)], pb: [0, m(0.051, 0.058, 0.056)] }, { noPerUnit: true, note: 'WP + PB fitted to 0.32 on seeds 1-2 (the line through the origin); PB = 0.15 of them (WP.pbShare); judged WP mean 0.286 against B-Ref 0.294' });
  pt(r3, 'WP.bk', 0, 0.00145, { bk_poe: [0, m(0.072, 0.068, 0.063)] }, { noPerUnit: true, note: 'fitted to 0.07; 0.52 of them balks (WP.bkShare, measured 0.0367 a team-game)' });
  pt(r3, 'WP.k3', 0, 0.0451, { total_errors: [m(0.391, 0.396, 0.386), m(0.399, 0.408, 0.407)] }, { noPerUnit: true, note: 'dropped third strikes (21 in 1000 games); the total errors rise comes with the pickoff errors (the bk lever), so this row only shows what moved with r3 as a whole; scenario counts 426 WP, 94 PB, 49 BK, 49 poe, 21 K3' });
}

// =====================================================================
// noise: sizes the packets measured for the same engine (so a lever delta can be compared with them)
// =====================================================================
const NOISE = [
  { number: 'runs', size: 0.09, basis: 'the base on seeds 4-6 vs 1-3 moves runs +0.090 and single ledger parts up to +-0.04', report: '247', head: '223b557' },
  { number: 'runs', size: 0.04, basis: 'two-seed means of the same engine move about +-0.04 runs, +-0.2 K points, +-0.5 a type\'s whiffs', report: '248', head: 'b9956b6' },
  { number: 'hr', size: 0.1034, basis: "the drift guard's league band (3.5 x SD x sqrt(2/3)); HR on seeds 4-9 reads 1.20-1.26 on the unchanged engine (a level)", report: '315', head: '10472aa' },
  { number: 'bb_pct', size: 0.31, basis: "driftcheck's BB band (0.38 in k4's rule)", report: '301', head: '23c020c' },
  { number: 'lift_slope_all', size: 0.6, basis: "the low tercile's slope moves 0.6 between seed sets of the same engine (head -0.88 at seeds 1-3, -1.47 at 4-6)", report: '292', head: '09f8720' },
  { number: 'lift_worth', size: null, basis: 'paired worth is replayed on 2,000 games per seed; seeds 1 and 2 differ by 0.4-1.0 on the same engine (e.g. C3 -3.72 / -2.92)', report: '271', head: '5c43068' },
  { number: 'total_errors', size: 0.01, basis: 'r3 noise check: x1.15 widening of the bands is the smallest at which 0 of 20 triples of seeds 4-9 fail', report: '304', head: 'a32c233' },
  { number: 'runs', size: null, basis: "j3b2's noise check on 20 triples of seeds 4-9: the smallest common factor with at most 2 failing is x2.05 about each band's centre", report: '316', head: '10472aa' },
  { number: 'matched_share', size: 0.31, basis: 'k4e noise check largest need 0.31 of the band (F = 1.01 in total); k4f F = 1.00 after re-centring on the six sets', report: '326', head: '246020a' }
];

// ---------- finalise ----------
const bad = [];
for (const r of ROWS) { const e = validateRow(r, N, L); if (e.length) bad.push(r.lever + '/' + r.number + ': ' + e.join('; ')); }
if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
const sweeps = {};
for (const r of ROWS) { const s = sweeps[r.sweep] = sweeps[r.sweep] || { report: r.report, head: r.head, rows: 0 }; s.rows++; }
const out = {
  version: 1,
  built_on: { head: cp.execSync('git rev-parse --short HEAD', { cwd: ROOT }).toString().trim(), checksum: CURRENT_CHECKSUM },
  how_to_read: 'levers[id].entries are rows; a row is one gated number moved by one lever change on one head. delta = after - before; per_unit only for one numeric key moved alone. stale = js/ at the row\'s head differs from built_on.head (or the checksum differs when the head is gone). See compile.js and schema.js for the method; append.js adds rows.',
  heads: HEADS, sweeps, gated_numbers: N, levers: L, noise: NOISE,
  not_compiled: [
    { sweep: 'd1 mix/Lift columns (G-SQ worth, held r, G-SOFT, SI pop-up gap) and the holds', why: 'printed per seed and per share in state 218; only runs, HR, AVG, K, GB share, edge and Lift worth are compiled' },
    { sweep: 'r23d4 / d4b (att, lcu, off sweeps on R2.3d4)', why: 'older heads (checksums before 893d326b); state 228-231 print them as fly-ball tables rather than gated-number rows; add with append.js if a packet needs them' },
    { sweep: 'j3e, j3g, r1, r4, k1, k1b, k2, k3, k4m, k2a, p-series ladders', why: 'measuring or plumbing only: no lever moved a gated number (r4 and k4m measure MLB / the engine); k3 removed Craftiness with play unchanged' },
    { sweep: 'j3c per-seed rows and j3d (c) columns beyond the 10 numbers shown', why: 'the reports print more columns (LA by fifth, opposite share by depth fifth); only the gated ones are compiled' },
    { sweep: 'driftcheck rows moved by each build (123-133 values past their bands in j3b / j3b2)', why: 'they are in out/closest/drift-vs-base.txt and out/after/drift-vs-before.txt of each packet; the index in coupling.md names the largest (attack angle -3.7 deg at every tier, exit speed p50 -2.6, max exit speed p95 -1.4)' }
  ]
};
fs.writeFileSync(path.join(__dirname, 'coupling.json'), JSON.stringify(out, null, 1) + '\n');
console.log('coupling.json:', Object.keys(L).length, 'levers,', ROWS.length, 'rows,', Object.keys(N).length, 'gated numbers,', Object.values(HEADS).filter((h) => h.stale).length, 'of', Object.keys(HEADS).length, 'heads stale');
