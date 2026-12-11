// Packet B4's output: the JSON (b3-audit/1) and the brief. Called by B4.js with the results; nothing here measures anything.
'use strict';
const cache = require('./cache');
const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const f1 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(1));
const f3 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(3));
const ci2 = (c) => (c ? `${f2(c[0])}–${f2(c[1])}` : '—');
const MAPS = [['zone_swing', 'zone swing %', 'Aggressiveness'], ['fp_swing', 'first-pitch swing %', 'Aggressiveness'], ['agg_index', 'Aggressiveness index (mean z of the two)', 'Aggressiveness'],
  ['attack_angle', 'attack angle, deg', 'Swing Path'], ['la', 'mean launch angle, deg', 'Swing Path'], ['pull', 'pull %', 'Swing Path']];
const DEF = { zone_swing: ['swings per in-zone pitch (heart + shadowIn), bunts out', '%'], fp_swing: ['swings per first pitch (0-0 count), bunts out', '%'],
  agg_index: ['mean of z(zone swing %) and z(first-pitch swing %) within season', 'z'], attack_angle: ['mean attack angle, competitive swings', 'deg'],
  la: ['mean launch angle, balls in play', 'deg'], pull: ['pull share (spray 15+ deg to the pull side), balls in play', '%'] };

function write(o, R) {
  const { V, M, E, L, A, Y, W, SEED, REPS, ms } = R;
  const n25 = M.zone_swing.n, nAll = M.zone_swing.pooled.n, en = E ? E.maps.zone_swing : null;
  const gates = [Y.gate, A.gate, W.gate];
  const sw = (t) => ({ rows: { label: 'mean launch angle quintile (0 = lowest)', keys: ['Q1', 'Q2', 'Q3', 'Q4', 'Q5'] }, cols: { label: t.col, keys: ['low', 'middle', 'high'] } });
  const swTable = (id, label, set, col) => ({ id, cell: label, ...sw({ col }), values: set.cells.map((r) => r.map((c) => c.runs600)), woba_con: set.cells.map((r) => r.map((c) => c.woba_con)),
    pa: set.cells.map((r) => r.map((c) => c.pa)), mean_la: set.cells.map((r) => r.map((c) => c.la)), n: set.n });
  const layTable = (y) => { const s = Y.seasons[y], g = (f) => [0, 1, 2].map((i) => [0, 1, 2].map((j) => f(s.cells[3 * i + j])));
    return { id: 'lay_' + y, cell: 'lift = chase on off-speed pitches off the plate / log5 expectation, ' + y + ' (n = pitches per cell)', rows: { label: 'Discipline: fastball chase tercile (0 = lowest chase)', keys: ['D1', 'D2', 'D3'] },
      cols: { label: 'Vision: off-speed minus fastball chase tercile (0 = smallest gap, the best reader)', keys: ['V1', 'V2', 'V3'] }, values: g((c) => c.lift), ci_low: g((c) => c.ci[0]), ci_high: g((c) => c.ci[1]),
      rate: g((c) => c.rate), expected: g((c) => c.expected), batters: g((c) => c.batters), n: g((c) => c.n) }; };
  const metrics = {};
  for (const [k] of MAPS) metrics[k] = Object.assign({ def: DEF[k][0], unit: DEF[k][1], rating: MAPS.find((m) => m[0] === k)[2] }, M[k], { engine: E && E.maps[k] && E.maps[k].n ? E.maps[k] : null });
  const pops = [{ id: 'bat25', unit: 'batter-season', filter: '2025, 250+ PA or 300+ competitive swings', n: n25 },
    { id: 'bat_all', unit: 'batter-season', filter: '2024, 2025, 2026 pooled, same filter', n: nAll },
    { id: 'sw', unit: 'batter-season', filter: '2024-26 pooled, same filter, with mean launch angle, bat speed, 30+ balls in play and 100+ PA (544 distinct hitters)', n: W.n },
    { id: 'lay', unit: 'batter-season', filter: 'each of 2024, 2025, 2026, same filter, 20+ fastball and off-speed pitches off the plate in each of the three thirds used', n: Y.seasons['2025'].n }];
  if (E) pops.push({ id: 'eng25', unit: 'batter-season', filter: 'engine, its first season (seed 7), same filter', n: en.n }, { id: 'eng_all', unit: 'batter-season', filter: 'engine seasons 1 and 2 (seeds 7, 8), same filter', n: en.pooled.n });
  const targets = [];
  for (const [k, , rating] of MAPS) if (M[k].tiers25) targets.push({ id: 'L1.' + rating.toLowerCase().replace(/ /g, '_') + '.' + k + '.tiers', layer: 1, rating, kind: 'tiers', stat: DEF[k][0] + ', ' + DEF[k][1] + ': the 10th / 30th / 70th / 90th percentiles',
    pop: 'bat_all', n: M[k].pooled.n, p: M[k].pooled.tiers });
  targets.push({ id: 'L2.discipline_x_vision.vision_odds_ratio', layer: 2, rating: 'Recognition', kind: 'ratio', stat: 'odds ratio of chasing an off-speed pitch off the plate, gap tercile V3 over V1, within each Discipline tercile (2025; 2024 and 2026 in the JSON)',
    pop: 'lay', n: Y.seasons['2025'].vor.reduce((t, v) => t + v.n, 0), value: Y.seasons['2025'].vor.map((v) => v.odds_ratio), ci: Y.seasons['2025'].vor.map((v) => v.ci) });
  targets.push({ id: 'L1.aggressiveness.zone_swing_chase_r', layer: 1, rating: 'Aggressiveness', kind: 'slope', stat: 'corr(zone swing %, chase %), batter-seasons (the lean\'s target; engine in the metric)', pop: 'bat25', n: A.per[1].n, value: A.per[1].zone_swing_chase.r, ci: A.per[1].zone_swing_chase.ci });
  const obj = { schema: 'b3-audit/1', packet: 'B4', title: 'Decisions and tendencies', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run B4 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: SEED, reps: REPS },
    populations: pops, metrics,
    relations: [
      { id: 'attack_links', method: 'Pearson r with a 95% bootstrap interval (disattenuated by the split-half reliabilities where both exist); OLS slope; partial r', rows: L },
      { id: 'agg_links', method: 'Pearson r, zone swing % with chase % and with swing/take run value (per 100 pitches); partial r given chase; the engine\'s r beside', rows: A.per, engine: A.eng },
      { id: 'lay_vision_odds_ratio', method: 'odds ratio V3/V1 of the observed off-speed chase within each Discipline tercile; ior = row D3 over row D1 (1 = the same Vision effect at every Discipline)', rows: Object.keys(Y.seasons).map((y) => ({ season: +y, vor: Y.seasons[y].vor, ior: Y.seasons[y].ior })) },
      { id: 'swing_path_slopes', method: 'OLS slope of runs per 600 PA on launch angle in SDs, within tercile groups, 2024-26 pooled; bootstrap over hitters; the adjusted rows control for zone contact, chase, zone swing and the group\'s own bat speed or sprint speed; wOBA on contact (x1000) beside, descriptive',
        rows: W.slopes, adjusted: W.slopes_adjusted, woba_con: W.slopes_woba_con, by_season: W.singles, claims: W.claims, cuts: W.cuts },
    ],
    tables: [layTable('2024'), layTable('2025'), layTable('2026'),
      swTable('sw_bat_pooled', 'runs per 600 PA (values), wOBA on contact, PA and mean launch angle by launch-angle quintile and bat-speed tercile, 2024-26 pooled (n = batter-seasons)', W.tables.bat, 'bat speed tercile (Raw Power\'s proxy)'),
      swTable('sw_sprint_pooled', 'same by launch-angle quintile and sprint-speed tercile, 2024-26 pooled', W.tables.sprint, 'sprint speed tercile (Speed\'s)'),
      swTable('sw_bat_2025', 'same, 2025 alone', W.tables.bat25, 'bat speed tercile'), swTable('sw_sprint_2025', 'same, 2025 alone', W.tables.sprint25, 'sprint speed tercile'),
      swTable('sw_bat_2026', 'same, 2026 alone', W.tables.bat26, 'bat speed tercile'), swTable('sw_sprint_2026', 'same, 2026 alone', W.tables.sprint26, 'sprint speed tercile')],
    targets, gates,
    notes: ['Every r, slope and lift carries n: batter-seasons unless the population says otherwise; the G-LAY cells count off-speed pitches off the plate (n) and distinct hitters (batters).',
      'The engine\'s seasons are new leagues, so it has no year-to-year; its split-half and tiers are in each metric\'s engine field. The engine cache has no run values or bat tracking, so the Swing Path value tables are MLB only.',
      'The G-LAY cells use three disjoint thirds of each hitter\'s games (Discipline, Vision and the outcome), rotated three ways and pooled.',
      'Sprint speed joins the lb leaderboards by numeric ID; nothing per player is kept.'] };

  const g = (id) => gates.find((x) => x.id === id), c0 = Y.seasons['2025'].cells[0], c0b = Y.seasons['2026'].cells[0], c0a = Y.seasons['2024'].cells[0];
  const a25 = A.per.find((p) => p.season === 2025), a26 = A.per.find((p) => p.season === 2026), a24 = A.per.find((p) => p.season === 2024);
  const U = W.slopes, Wc = W.slopes_woba_con;
  const tierRow = ([k, label]) => { const m = M[k], e = E && E.maps[k] && E.maps[k].n ? E.maps[k] : null, t = (x) => [10, 30, 70, 90].map((p) => f1(x[p])).join(' / ');
    return `| ${label} | ${t(m.tiers25)} | ${t(m.pooled.tiers)} | ${f2(m.rel.half && m.rel.half.r)} (${ci2(m.rel.half && m.rel.half.ci)}) | ${m.rel.y2y.map((x) => f2(x.r)).join(' / ')} | ${e ? t(e.tiers25) : '—'} |`; };
  const cell = (c) => `${f2(c.lift)} (${ci2(c.ci)}) n ${c.n}`;
  const swGrid = (t, cols) => ['Q1 (lowest LA)', 'Q2', 'Q3', 'Q4', 'Q5 (highest LA)'].map((q, i) => `| ${q} | ${t.cells[i].map((c) => `${c.woba_con.toFixed(3)} · ${f1(c.runs600)} · ${c.n}`).join(' | ')} |`).join('\n');
  const brief = `# B4 · Decisions and tendencies
Packet B4 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${SEED} · runtime ${Math.round(ms / 1000)} s (plus about 50 s for \`run tables\` on each cache)

**Answer.** **G-AGG ${g('G-AGG').verdict}**: MLB's chase and zone swing go together at r ${f2(a25.zone_swing_chase.r)} (${ci2(a25.zone_swing_chase.ci)}; 2024 ${f2(a24.zone_swing_chase.r)}, 2026 ${f2(a26.zone_swing_chase.r)}; n ${a25.n} batter-seasons), the engine's at ${f2(A.eng.r)} (${ci2(A.eng.ci)}; n ${A.eng.n}), so low Discipline should lean Aggressive (a positive \`aggLean\`), by a gap of about ${f2(a25.zone_swing_chase.r - A.eng.r)} in r; the intervals are close (MLB's lower end ${f2(a25.zone_swing_chase.ci[0])} against the engine's upper ${f2(A.eng.ci[1])}). **G-LAY ${g('G-LAY').verdict} by the letter, but weakly**: only the corner cell of the best-disciplined, best-reading hitters chases less than log5 expects (lift ${f2(c0.lift)}, ${ci2(c0.ci)}, n ${c0.n} pitches; 2024 ${f2(c0a.lift)}, 2026 ${f2(c0b.lift)}, its interval holds 1); the other eight cells sit within 4% of 1 and Vision's effect on the odds of chasing is the same at every Discipline (V3 over V1 ${Y.seasons['2025'].vor.map((v) => f2(v.odds_ratio)).join(' / ')}; ratio of ratios ${f2(Y.seasons['2025'].ior.value)}, ${ci2(Y.seasons['2025'].ior.ci)}), so a plain log5 combination of Discipline and Vision is about right. **Swing Path's value (the owner's question): MLB does not support the stated pattern** (B4-SWPATH ${g('B4-SWPATH').verdict}, by the rule fixed before the run): a higher mean launch angle pays about ${f1(U[1].b)} / ${f1(U[4].b)} runs per 600 PA per SD in the middle bat-speed / sprint tercile (intervals above 0), so it is not value-neutral at average power and speed, and the runs show no sign that Lift pays more with power (high minus low bat speed ${f1(U[6].b)}, ${ci2(U[6].ci)}) or Ground-ball with speed (fast minus slow ${f1(U[7].b)}, ${ci2(U[7].ci)}); on wOBA on contact the same contrasts lean the owner's way (+${f1(Wc[6].b)} and ${f1(Wc[7].b)} points per SD) but within noise (${ci2(Wc[6].ci)}; ${ci2(Wc[7].ci)}).

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-LAY | ${g('G-LAY').rule} | corner D1×V1 lift ${f2(c0.lift)} (${ci2(c0.ci)}), n ${c0.n} pitches | ${f2(c0b.lift)} (${ci2(c0b.ci)}), n ${c0b.n} | ${g('G-LAY').verdict} |
| G-AGG | ${g('G-AGG').rule} | r ${f2(a25.zone_swing_chase.r)} (${ci2(a25.zone_swing_chase.ci)}), n ${a25.n}; engine ${f2(A.eng.r)} (${ci2(A.eng.ci)}), n ${A.eng.n} | r ${f2(a26.zone_swing_chase.r)} (${ci2(a26.zone_swing_chase.ci)}), n ${a26.n} | ${g('G-AGG').verdict} |
| B4-SWPATH (not a ledger gate) | ${g('B4-SWPATH').rule} | contrasts by season (high minus low bat speed; fast minus slow sprint): 2025 ${f1(W.singles[1].high_minus_low_bat_speed)}; ${f1(W.singles[1].fast_minus_slow_sprint)} (n ${W.singles[1].n}) | 2026 ${f1(W.singles[2].high_minus_low_bat_speed)}; ${f1(W.singles[2].fast_minus_slow_sprint)} (n ${W.singles[2].n}) | ${g('B4-SWPATH').verdict} (C1 ${W.claims[0].verdict}, C2 ${W.claims[1].verdict}, C3 ${W.claims[2].verdict}) |

**G-LAY: the 3 × 3** (2025; lift = off-speed chase off the plate ÷ log5 of the row and column rates and the league's ${f2(Y.seasons['2025'].league)}; n = pitches; Discipline rows low to high fastball chase, Vision columns smallest to largest off-speed-minus-fastball gap; hitters in cells ${Y.seasons['2025'].cells.map((c) => c.batters).join(' / ')} of ${Y.seasons['2025'].n} batter-seasons, counted over three rotations)

| | V1 (best reader) | V2 | V3 |
|---|---|---|---|
${[0, 1, 2].map((i) => `| D${i + 1}${i === 0 ? ' (most disciplined)' : i === 2 ? ' (least)' : ''} | ${[0, 1, 2].map((j) => cell(Y.seasons['2025'].cells[3 * i + j])).join(' | ')} |`).join('\n')}

Observed chase by cell (2025): ${[0, 1, 2].map((i) => [0, 1, 2].map((j) => f3(Y.seasons['2025'].cells[3 * i + j].rate)).join(' / ')).join('; ')}. Vision's odds ratio (V3 over V1) by Discipline row, 2024 / 2025 / 2026: ${[0, 1, 2].map((i) => ['2024', '2025', '2026'].map((y) => f2(Y.seasons[y].vor[i].odds_ratio)).join(' / ')).join('; ')}.

**G-AGG** (batter-seasons, 95% intervals in the JSON): corr(zone swing, chase) ${a24.zone_swing_chase.r} / ${a25.zone_swing_chase.r} / ${a26.zone_swing_chase.r} for 2024 / 25 / 26 (n ${a24.n} / ${a25.n} / ${a26.n}); each point of chase goes with ${f2(a25.zone_swing_per_chase.b)} points of zone swing (se ${f2(a25.zone_swing_per_chase.se)}). corr(zone swing, swing/take run value) ${f2(a24.zone_swing_swing_take.r)} / ${f2(a25.zone_swing_swing_take.r)} / ${f2(a26.zone_swing_swing_take.r)} (partial given chase ${f2(a24.partial_zs_st_given_chase.r)} / ${f2(a25.partial_zs_st_given_chase.r)} / ${f2(a26.partial_zs_st_given_chase.r)}); corr(chase, swing/take) ${f2(a24.chase_swing_take.r)} / ${f2(a25.chase_swing_take.r)} / ${f2(a26.chase_swing_take.r)}. So swinging more at strikes carries no consistent cost by itself (the link is about 0 in 2024, small and negative in 2025 and 2026) and chasing costs; Aggressiveness is about value-neutral on its own, as \`DESIGN.md\` 10 says. The engine's zone swing and first-pitch swing go together at ${f2(E.maps.zone_swing_x_fp_swing.r)} (MLB ${f2(M.zone_swing_x_fp_swing.r)}, ${ci2(M.zone_swing_x_fp_swing.ci)}): the engine's first-pitch swing is almost the same trait as zone swing.

**The percentile maps** (the five UI tiers at the 10th / 30th / 70th / 90th percentiles; MLB 2025 batter-seasons n ${n25}, and the 2024–26 pool n ${nAll}; reliability SB = split-half within 2025, Spearman–Brown, with its 95% interval; y2y 2024→25 / 2025→26 on hitters qualified in both, n ${M.zone_swing.rel.y2y.map((x) => x.n).join(' / ')}; engine = its first season, n ${en.n})

| Measure | 2025 cuts (10 / 30 / 70 / 90) | 2024–26 cuts | SB (interval) | y2y | Engine cuts |
|---|---|---|---|---|---|
${MAPS.map(tierRow).join('\n')}

All six are stable skills by the plan's rule (SB ≥ 0.40, year to year ≥ 0.30; every lower end above 0.15), so the tendencies' own spectra can be mapped to these cuts. The two Aggressiveness measures go together at r ${f2(M.zone_swing_x_fp_swing.r)} (n ${M.zone_swing_x_fp_swing.n}); the index is the better single number (SB ${f2(M.agg_index.rel.half.r)}).

**Attack angle's links** (batter-seasons, 2024 / 2025 / 2026, n ${L.map((x) => x.n).join(' / ')}): attack angle × launch angle r ${L.map((x) => f2(x.aa_la.r)).join(' / ')} (disattenuated ${L.map((x) => f2(x.aa_la.dis)).join(' / ')}); each degree of attack angle goes with ${L.map((x) => f2(x.la_per_aa.b)).join(' / ')} degrees of launch angle; attack angle × pull % ${L.map((x) => f2(x.aa_pull.r)).join(' / ')}; launch angle × pull % ${L.map((x) => f2(x.la_pull.r)).join(' / ')} (Session 11's 0.59, in \`DESIGN.md\` 10, was on 225 hitters; 2025's interval is ${ci2(L[1].la_pull.ci)}); attack direction × pull % ${L.map((x) => f2(x.attack_dir_pull.r)).join(' / ')}; attack angle × pull % given launch angle (partial) ${L.map((x) => f2(x.partial_aa_pull_given_la.r)).join(' / ')}, launch angle × pull % given attack angle ${L.map((x) => f2(x.partial_la_pull_given_aa.r)).join(' / ')}.

**Swing Path's value** (cells: wOBA on contact · runs per 600 PA · n batter-seasons; launch-angle quintiles and terciles within each season, then 2024–26 pooled, n ${W.n} batter-seasons, ${W.hitters} hitters; 2025 and 2026 alone in the JSON; cuts for 2025: quintile edges ${W.cuts['2025'].la_quintiles.join(' / ')}°, bat speed ${W.cuts['2025'].bat_speed_terciles.join(' / ')} mph, sprint ${W.cuts['2025'].sprint_terciles.join(' / ')} ft/s)

| Bat speed → | low | middle | high |
|---|---|---|---|
${swGrid(W.tables.bat)}

| Sprint speed → | slow | middle | fast |
|---|---|---|---|
${swGrid(W.tables.sprint)}

Slopes (runs per 600 PA per SD of launch angle, ${W.cuts['2025'].la_sd}° in 2025; bootstrap over hitters; n batter-seasons in the group): bat speed low / middle / high ${U.slice(0, 3).map((s) => `${f1(s.b)} (${ci2(s.ci)}; n ${s.n})`).join(' / ')}; sprint slow / middle / fast ${U.slice(3, 6).map((s) => `${f1(s.b)} (${ci2(s.ci)}; n ${s.n})`).join(' / ')}. Adjusted for zone contact, chase, zone swing and bat or sprint speed: ${W.slopes_adjusted.slice(0, 6).map((s) => f1(s.b)).join(' / ')}; contrasts ${f1(W.slopes_adjusted[6].b)} (${ci2(W.slopes_adjusted[6].ci)}) and ${f1(W.slopes_adjusted[7].b)} (${ci2(W.slopes_adjusted[7].ci)}). On wOBA on contact (points per SD): ${Wc.slice(0, 6).map((s) => f1(s.b)).join(' / ')}; contrasts ${f1(Wc[6].b)} (${ci2(Wc[6].ci)}) and ${f1(Wc[7].b)} (${ci2(Wc[7].ci)}). By season the two run contrasts are ${W.singles.map((s) => `${s.season}: ${f1(s.high_minus_low_bat_speed)} / ${f1(s.fast_minus_slow_sprint)}`).join('; ')}.

**What it changes in Phase 2.**
- **\`aggLean\` goes positive** (G-AGG): low Discipline leans Aggressive; target corr(zone swing, chase) ${f2(a25.zone_swing_chase.r)} (${ci2(a25.zone_swing_chase.ci)}) against the engine's ${f2(A.eng.r)} and ${f2(a25.zone_swing_per_chase.b)} points of zone swing per point of chase. Session 33 stopped at 0 because the walk spread passed MLB's; the target here is the correlation, to be met with Discipline's chase noise and the lean together (X1/R2 sweep). Aggressiveness itself stays value-neutral (zone swing × swing/take ${f2(a25.zone_swing_swing_take.r)}).
- **\`layOff\` stays a plain function of Recognition**, combined with Discipline in log5 form (G-LAY's pass rests on one corner at lift ${f2(c0.lift)}; the ratio of Vision's odds ratios across Discipline is ${f2(Y.seasons['2025'].ior.value)}). Target: Vision's V3-over-V1 odds ratio ${Y.seasons['2025'].vor.map((v) => f2(v.odds_ratio)).join(' / ')} in each Discipline row; if the engine's layOff table reproduces that, no interaction term is needed.
- **Percentile cuts** for the tendencies' UI tiers (targets \`L1.aggressiveness.*.tiers\`, \`L1.swing_path.*.tiers\`), above.
- **Swing path's payoffs need the owner's call, not a silent change**: the MLB pattern is a main effect (higher launch angle worth about ${f1(U[1].b)} runs per 600 PA per SD with the other ratings uncontrolled) and no clear interaction. The engine's own Session 11 test (runs 4.73 / 4.89 / 4.84 by Ground-ball / Level / Lift, about neutral) is a different question (ratings held fixed); Part 2's R2.2 should decide whether \`DESIGN.md\` 10's "about value-neutral alone, pays with Raw Power and Speed" stays as a design choice (it is the owner's) with these numbers beside it.

**Claude's defaults (B4).**
- **G-LAY's design:** Discipline (fastball chase), Vision (gap) and the outcome come from three disjoint thirds of each hitter's games (alternating by date), rotated three ways and pooled, because the gap contains the fastball chase and a shared sample would tilt the corner cells by noise alone. Cells are terciles recomputed in each bootstrap resample (hitters, 1,000 draws, seed ${SEED}). Expected = log5 of the cell's row rate, column rate and the league's, in the outcome third.
- **G-LAY's rule on the four corner cells** (the places an interaction shows), fixed before the run: 2025 interval excludes 1, |lift − 1| ≥ 0.05, 2026 on the same side, 1,000+ pitches in the cell; inconclusive if only the pitch floor fails. Four corners is a mild multiple comparison: one of four at an interval's edge is the weak evidence the Answer says.
- **G-AGG's rule**, fixed before the run: MLB's r with its interval's lower end above 0.30 and above the engine's upper end, in 2025 and 2026; the sign is the sign of MLB r minus the engine's r. The engine's r pools its two seasons (n ${A.eng.n}); Discipline is measured by chase %.
- **The percentile tiers** at the 10th / 30th / 70th / 90th percentiles (the packet's default), reported for 2025 and for the 2024–26 pool; first-pitch swing % is swings over 0-0 pitches (bunts out; 40+ for a season, 20+ for a half); the index is the mean of the two within-season z-scores.
- **Swing Path's value:** launch-angle quintiles (balls in play, 30+) × terciles of mean bat speed (competitive swings) and of the lb sprint speed, each classified within its season; runs per 600 PA = 600 × the sum of \`delta_run_exp\` over every pitch of the hitter's season ÷ PA (100+ PA); wOBA on contact = the mean of \`woba_value\` on balls in play, bunts out. The rule (fixed first, in runs per 600 PA per SD of launch angle; 2 is the plan's "material" bar): neutral if the middle groups' |slope| < 2; Lift-with-power if (high − low bat speed) ≥ 2 with the interval above 0; Ground-ball-with-speed if (fast − slow sprint) ≤ −2 with the interval below 0; pass needs all three and the contrasts' signs in 2025 and 2026 alone; groups of 150+. The wOBA-on-contact slopes and the adjusted slopes were added after seeing the runs, as description only.
- The sprint join: the lb \`sprint_YYYY.csv\` by numeric ID (every qualified hitter had one: ${W.withSprint} of ${W.n}).
- Seed ${SEED}, ${REPS} resamples; every bootstrap is over hitters (the swing-path one keeps a hitter's seasons together).

**Caveats.**
- Cross-sectional MLB slopes mix the swing path with what goes with it (the hitters who elevate also hit the ball harder, or whiff more); the adjusted slopes control for contact, chase, zone swing and bat or sprint speed and barely move, but they are not the engine's "everything else held fixed". Runs per PA also carry baserunning that the pitch rows attribute to the batter and the hitter's whole game, not the swing path alone.
- G-LAY's one passing corner has an interval whose upper end is ${f3(c0.ci[1])} and a 2026 interval that holds 1; treat the pass as "no sign that log5 is wrong, and a hint that the best readers who are also disciplined chase a little less". The ratio of Vision's odds ratios is the cleaner interaction test and does not reject 1.
- G-AGG's intervals nearly touch (the engine's r has an upper end of ${f2(A.eng.ci[1])}); the sign is secure, the size is ±0.05 or so. The engine has no year-to-year (each season is a new league), so it is compared on its pooled seasons.
- The engine cache has no run values, bat tracking or sprint speed, so the Swing Path value tables, attack angle and the pull link are MLB only; the engine's first-pitch swing comes from its pitch log's count.
- Sprint speed is rounded to 0.1 ft/s, so tercile edges tie (26.8 / 28.0 in 2025) and the groups are not exactly equal.
- Sizes: \`B4.js\` about 270 lines and \`B4brief.js\` about 110 (mostly this brief's text), past the packets' 300 lines by the brief's prose, as B1.

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache"; then verify the hashes there
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run tables --cache=$ECACHE
node tools/audit.js run B4 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
  const w = require('./report').write('B4', obj, brief);
  console.log('wrote', w.json, w.brief);
  return w;
}
module.exports = { write };
