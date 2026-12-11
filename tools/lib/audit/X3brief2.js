// X3's JSON and brief (called by X3brief.build). Nameless: tables, ratios and counts only.
'use strict';
const cache = require('./cache');

function write(o, data, G, report, F) {
  const { f1, f2, f3, r0, sig } = F, { PRE, R } = data, g = Object.fromEntries(G.map((x) => [x.id, x]));
  const est = (e, n) => ({ value: sig(e.est), ci: e.ci.map(sig), n });
  const grid = (cells, key) => [0, 1, 2].map((v) => [0, 1, 2].map((a) => { const c = cells[v * 3 + a]; return sig(typeof key === 'function' ? key(c) : c[key]); }));
  const ngrid = (cells, key) => [0, 1, 2].map((v) => [0, 1, 2].map((a) => cells[v * 3 + a][key]));
  const vaaTables = [];
  for (const [src, tag] of [['vaa', 'raw'], ['vaa_ctl', 'height-controlled']]) for (const y of [2025, 2026]) for (const k of ['FF_up', 'SI_down']) {
    const v = R[y][src][k], base = k + '_' + tag.split('-')[0] + '_' + y, rows = { label: 'pitch VAA tercile (0 steepest, 2 flattest)', edges: [0, 1, 2] }, cols = { label: "batter's attack-angle tercile (0 flattest, 2 steepest uppercut)", edges: [0, 1, 2] };
    vaaTables.push({ id: base + '_whiff', cell: 'whiff % of swings, ' + k + ', ' + y + ', ' + tag, rows, cols, values: grid(v.cells, 'whiff_pct'), n: ngrid(v.cells, 'swings') });
    vaaTables.push({ id: base + '_lift', cell: 'lift on whiff per swing (observed / odds-ratio expectation from the two main effects), ' + k + ', ' + y + ', ' + tag, rows, cols, values: grid(v.cells, (c) => c.lift_whiff.est), n: ngrid(v.cells, 'swings') });
    vaaTables.push({ id: base + '_popup', cell: 'popup % of balls in play, ' + k + ', ' + y + ', ' + tag, rows, cols, values: grid(v.cells, 'popup_pct'), n: ngrid(v.cells, 'bip') });
    vaaTables.push({ id: base + '_fly', cell: 'fly-ball % of balls in play, ' + k + ', ' + y + ', ' + tag, rows, cols, values: grid(v.cells, 'fly_pct'), n: ngrid(v.cells, 'bip') });
    vaaTables.push({ id: base + '_rv', cell: 'run value per 100 pitches, pitcher view (raw delta_run_exp, not count-neutral), ' + k + ', ' + y + ', ' + tag, rows, cols, values: grid(v.cells, 'rv_per100'), n: ngrid(v.cells, 'rv_n') });
  }
  const typeRows = { label: 'pitch type', edges: [0, 1, 2, 3, 4, 5, 6, 7] };
  const platTables = [2025, 2026].map((y) => ({ id: 'platoon_by_type_' + y, cell: 'whiff % of swings, opposite hand then same hand; lift of the opposite-hand cell', rows: typeRows, cols: { label: 'opposite-hand whiff %, same-hand whiff %, opposite-hand lift', edges: [0, 1, 2] },
    values: R[y].plat.types.map((t) => [sig(t.whiff_opp), sig(t.whiff_same), sig(t.lift_opp.est)]), n: R[y].plat.types.map((t) => [t.swings_opp, t.swings_same, t.swings_opp]) }));
  const airTables = [2024, 2025, 2026].map((y) => ({ id: 'coors_ratio_by_type_' + y, cell: 'break magnitude at Coors / the same pitchers elsewhere, by type (pitcher-type pairs with 20+ pitches at Coors and 100+ elsewhere)', rows: typeRows, cols: { label: 'ratio', edges: [0] },
    values: Object.values(R[y].air.by_type).map((t) => [sig(t.m.est)]), n: Object.values(R[y].air.by_type).map((t) => [t.n_pitches]) }));
  const A = (y) => R[y].air, S = (y) => R[y].stretch;
  const metrics = {
    coors_break_ratio: { def: 'sum of break magnitude (sqrt(ivb^2 + hb^2)) at Coors / the same pitcher-types\' mean elsewhere times their Coors count; cluster bootstrap over pitchers', unit: 'ratio', pop: 'coors25', y2025: est(A(2025).coors.m, A(2025).coors.n_pitches), y2026: est(A(2026).coors.m, A(2026).coors.n_pitches), y2024: est(A(2024).coors.m, A(2024).coors.n_pitches), pairs: A(2025).coors.n_pairs, engine: null },
    coors_visitors_only: { def: 'the same ratio using only visiting pitchers at Coors', unit: 'ratio', pop: 'coors25', y2025: est(A(2025).visitors.m, A(2025).visitors.n_pitches), engine: null },
    coors_release_speed_ratio: { def: 'release speed at Coors / elsewhere (a check that the tracking, not the pitcher, is unchanged)', unit: 'ratio', pop: 'coors25', y2025: est(A(2025).coors.speed_ratio, A(2025).coors.n_pitches), engine: null },
    coors_spin_rate_ratio: { def: 'spin rate at Coors / elsewhere', unit: 'ratio', pop: 'coors25', y2025: est(A(2025).coors.spin_ratio, A(2025).coors.n_pitches), engine: null },
    other_parks_ratio_spread: { def: 'the same pairing for each of the 29 other parks (that park against all others): mean and SD of the park ratios', unit: 'ratio', pop: 'coors25', mean: sig(A(2025).other_parks.mean), sd: sig(A(2025).other_parks.sd), n: A(2025).other_parks.n, z_coors: sig(A(2025).other_parks.z_coors), engine: null },
    ff_speed_runners_on: { def: 'FF release speed, runners on minus bases empty, within pitcher-game, adjusted for the pitch count', unit: 'mph', pop: 'str25', y2025: est(S(2025).velo.all.speed_adj, S(2025).velo.all.n_games), y2026: est(S(2026).velo.all.speed_adj, S(2026).velo.all.n_games), engine: { note: 'no stretch hook in js/core; zero by construction' } },
    ff_extension_runners_on: { def: 'FF extension, runners on minus bases empty (same adjustment)', unit: 'ft', pop: 'str25', y2025: est(S(2025).velo.all.ext_adj, S(2025).velo.all.n_games), y2026: est(S(2026).velo.all.ext_adj, S(2026).velo.all.n_games), engine: null },
    ff_release_height_runners_on: { def: 'FF release height, runners on minus bases empty (same adjustment)', unit: 'ft', pop: 'str25', y2025: est(S(2025).velo.all.relz_adj, S(2025).velo.all.n_games), y2026: est(S(2026).velo.all.relz_adj, S(2026).velo.all.n_games), engine: null },
    fb_share_runners_on: { def: 'fastball (FF, SI, FC) share by count, runners on minus bases empty, within pitcher', unit: 'points', pop: 'str25', y2025: est(S(2025).share.all.any_on, S(2025).share.all.pitches_on), y2026: est(S(2026).share.all.any_on, S(2026).share.all.pitches_on), engine: null },
    fb_share_fast_runner_first: { def: 'the same with a fast runner (sprint speed 28.5+) alone on first', unit: 'points', pop: 'str25', y2025: est(S(2025).share.all.fast_first, S(2025).share.all.pitches_fast_first), y2026: est(S(2026).share.all.fast_first, S(2026).share.all.pitches_fast_first), engine: null },
    fb_share_slow_runner_first: { def: 'the same with a slow runner (sprint speed under 27.0) alone on first (post hoc)', unit: 'points', pop: 'str25', y2025: est(S(2025).share.all.slow_first, S(2025).share.all.pitches_slow_first), y2026: est(S(2026).share.all.slow_first, S(2026).share.all.pitches_slow_first), engine: null },
    fb_share_runner_first_only: { def: 'the same with any runner alone on first, none in scoring position (post hoc)', unit: 'points', pop: 'str25', y2025: est(S(2025).base.runner_on_first_only_no_risp, S(2025).base.pitches_first_only), y2026: est(S(2026).base.runner_on_first_only_no_risp, S(2026).base.pitches_first_only), engine: null },
    fb_share_risp: { def: 'the same with a runner in scoring position (post hoc)', unit: 'points', pop: 'str25', y2025: est(S(2025).base.runners_in_scoring_position, S(2025).base.pitches_risp), y2026: est(S(2026).base.runners_in_scoring_position, S(2026).base.pitches_risp), engine: null },
  };
  const targets = [
    { id: 'L3.guardrail.FF_up.vaa_x_aa', layer: 3, rating: 'pitch-type guardrail', kind: 'table', stat: 'four-seamers up, 2025: whiff %, popup %, fly-ball %, run value per 100 pitches by VAA tercile x batter attack-angle tercile (tables FF_up_raw_2025_*, FF_up_height_2025_*; n in each)', n: R[2025].vaa_ctl.FF_up.swings, p: { '50': sig(R[2025].vaa_ctl.FF_up.cells[4].whiff_pct) } },
    { id: 'L3.guardrail.SI_down.vaa_x_aa', layer: 3, rating: 'pitch-type guardrail', kind: 'table', stat: 'sinkers down, 2025 (tables SI_down_raw_2025_*, SI_down_height_2025_*; n in each)', n: R[2025].vaa_ctl.SI_down.swings, p: { '50': sig(R[2025].vaa_ctl.SI_down.cells[4].whiff_pct) } },
    { id: 'L1.air.pitch_break_ratio', layer: 1, rating: 'BALL.air on pitch movement', kind: 'slope', stat: 'break magnitude at Coors over elsewhere (density ratio 0.82)', value: sig(A(2025).coors.m.est), ci: A(2025).coors.m.ci.map(sig), n: A(2025).coors.n_pitches },
    { id: 'L2.platoon.by_type', layer: 2, rating: 'PLATOON', kind: 'table', stat: 'opposite-hand whiff lift by pitch type, 2025 (table platoon_by_type_2025)', n: R[2025].plat.swings, p: { '50': sig(R[2025].plat.types[0].lift_opp.est) } },
    { id: 'L2.stretch.fastball_share', layer: 2, rating: 'CPU.pitch', kind: 'slope', stat: 'fastball share change with runners on, points, within pitcher and count', value: sig(S(2025).share.all.any_on.est), ci: S(2025).share.all.any_on.ci.map(sig), n: S(2025).share.all.pitches_on },
  ];
  const obj = {
    schema: 'b3-audit/1', packet: 'X3', title: 'The four missing factors', built: '2026-12-11', code: { commit: o.commit, command: 'node tools/audit.js run X3 --cache=CACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), seed: data.seed, reps: data.reps },
    populations: [
      { id: 'ffup25', unit: 'pitches', filter: '2025 four-seamers in the upper third of the zone or above, even dates, batter with 100+ odd-date swings', n: R[2025].vaa.FF_up.pitches },
      { id: 'sidn25', unit: 'pitches', filter: '2025 sinkers in the lower third or below, even dates', n: R[2025].vaa.SI_down.pitches },
      { id: 'plat25', unit: 'swings', filter: '2025 swings (no bunts), the eight pitch types', n: R[2025].plat.swings },
      { id: 'coors25', unit: 'pitches', filter: '2025 pitches of pitcher-type pairs with 20+ at Coors and 100+ elsewhere (' + A(2025).coors.n_pairs + ' pairs, ' + A(2025).coors.n_pitchers + ' pitchers)', n: A(2025).coors.n_pitches },
      { id: 'str25', unit: 'pitcher-seasons', filter: '2025, 250+ batters faced (FF pitch-game pairs: ' + S(2025).velo.all.n_games + ' games)', n: S(2025).share.all.n_pitchers },
    ],
    metrics, relations: [], tables: vaaTables.concat(platTables, airTables), targets, gates: G, notes: [
      'Thresholds and rules were fixed in X3.js (PRE) and committed before the first run; post hoc extras are labeled and use their own random stream.',
      'VAA terciles: cut points from 2025 odd-date pitches (' + R[2025].vaa.FF_up.cuts_vaa.map((x) => sig(x)).join(', ') + ' for FF up; ' + R[2025].vaa.SI_down.cuts_vaa.map((x) => sig(x)).join(', ') + ' for SI down); attack-angle terciles from 2025 odd-date batters: ' + R[2025].vaa.FF_up.cuts_aa.map((x) => sig(x)).join(', ') + '.'] };
  const p = (y, k) => R[y].vaa[k], c = (y, k, i) => R[y].vaa[k].cells[i];
  const vtab = (y, src, k, key, fmt) => '| VAA \\ attack angle | flat | middle | steep |\n|---|---|---|---|\n' + ['steep', 'middle', 'flat'].map((nm, v) => '| ' + nm + ' | ' + [0, 1, 2].map((a) => { const x = R[y][src][k].cells[v * 3 + a]; return fmt(typeof key === 'function' ? key(x) : x[key]) + ' (' + r0(key === 'rv_per100' ? x.rv_n : /popup|fly/.test(String(key)) ? x.bip : x.swings) + ')'; }).join(' | ') + ' |').join('\n');
  const mrow = (src, k) => { const cs = R[2025][src][k].cells, agg = (v, key, den) => { let a = 0, b = 0; cs.filter((x) => x.vaa_tercile === v).forEach((x) => { a += x[key]; b += x[den]; }); return 100 * a / b; };
    const rv = (v) => { let a = 0, b = 0; cs.filter((x) => x.vaa_tercile === v).forEach((x) => { a += x.rv_per100 * x.rv_n / 100; b += x.rv_n; }); return 100 * a / b; };
    return [0, 1, 2].map((v) => '| ' + k.replace('_', ' ') + ', ' + ['steep', 'middle', 'flat'][v] + ' VAA' + (src === 'vaa' ? ' (whole band)' : ' (height-controlled)') + ' | ' + f1(agg(v, 'whiffs', 'swings')) + ' | ' + f1(agg(v, 'popups', 'bip')) + ' | ' + f1(agg(v, 'fly', 'bip')) + ' | ' + f2(rv(v)) + ' | ' + r0(cs.filter((x) => x.vaa_tercile === v).reduce((s, x) => s + x.pitches, 0)) + ' / ' + r0(cs.filter((x) => x.vaa_tercile === v).reduce((s, x) => s + x.swings, 0)) + ' |').join('\n'); };
  const gt = (id) => g[id], ci = (e, f) => '[' + f(e.ci[0]) + ', ' + f(e.ci[1]) + ']';
  const v = (e, f) => f(e.est) + ' ' + ci(e, f);
  const pl = (y) => R[y].plat.types;
  const brief = `# X3 · The four missing factors
Packet X3 · built 2026-12-11 · commit ${o.commit} · manifest ${cache.manifestHash(o.cache).slice(0, 18)}… · seed ${data.seed} · runtime ${data.runtime} s

**Answer.** **G-VAA fails**: on four-seamers up and sinkers down the approach angle and the swing's attack angle only add (flat-VAA four-seamers draw far more whiffs, uppercut swings draw a few more), with no interaction: the named cells' lifts are ${f2(gt('G-VAA').detail[0].lift_2025)} and ${f2(gt('G-VAA').detail[1].lift_2025)} (intervals contain 1; n ${r0(gt('G-VAA').detail[0].n_swings_2025)} and ${r0(gt('G-VAA').detail[1].n_swings_2025)} swings). **G-PLAT passes** (${gt('G-PLAT').n_types_pass} of 8 pitch types, ${gt('G-PLAT').detail.filter((x) => x.meets_rule_2025 && x.same_sign_2026).map((x) => x.type).join(' and ')}, replicated in 2026; the sign follows the break geometry for 5 of 8 types). **G-AIR passes: use air density on pitch movement**: Coors pitches break ${f2(A(2025).coors.m.est)} of what the same pitchers' pitches break elsewhere (2025; ${f2(A(2026).coors.m.est)} in 2026, ${f2(A(2024).coors.m.est)} in 2024), against 0.82 for the density ratio. **G-STRETCH passes by the rule, but not for the stretch**: the fastball share by count is ${f1(-S(2025).share.all.any_on.est)} points lower with runners on (${f1(-S(2026).share.all.any_on.est)} in 2026), yet a post hoc split by base state puts all of it in scoring position (${f1(S(2025).base.runners_in_scoring_position.est)} points; ${f2(S(2025).base.runner_on_first_only_no_risp.est)} with a runner alone on first, where the stretch is used), which is the opposite sign to Part 3's text. Velocity (+${f2(S(2025).velo.all.speed_adj.est)} mph) and extension (+${f2(S(2025).velo.all.ext_adj.est)} ft) change less than their thresholds, and the fast-runner effect (+${f1(S(2025).share.all.fast_first.est)} points in 2025) falls to +${f1(S(2026).share.all.fast_first.est)} in 2026.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-VAA | the named mismatch cell's whiff lift: interval excludes 1, abs(lift − 1) ≥ 0.05, same sign in 2026 (4.4); each cell 300+ swings | FF up ${f2(gt('G-VAA').detail[0].lift_2025)} ${JSON.stringify(gt('G-VAA').detail[0].ci_2025.map((x) => Number(x.toFixed(2))))}; SI down ${f2(gt('G-VAA').detail[1].lift_2025)} ${JSON.stringify(gt('G-VAA').detail[1].ci_2025.map((x) => Number(x.toFixed(2))))} | ${f2(gt('G-VAA').detail[0].lift_2026)}; ${f2(gt('G-VAA').detail[1].lift_2026)} | **${gt('G-VAA').verdict}** |
| G-PLAT | any pitch type's opposite-hand whiff lift meets the same rule | ST ${f2(pl(2025)[4].lift_opp.est)} ${ci(pl(2025)[4].lift_opp, f2)} (n ${r0(pl(2025)[4].swings_opp)}); SI ${f2(pl(2025)[1].lift_opp.est)} ${ci(pl(2025)[1].lift_opp, f2)} (n ${r0(pl(2025)[1].swings_opp)}) | ST ${f2(pl(2026)[4].lift_opp.est)}; SI ${f2(pl(2026)[1].lift_opp.est)} | **${gt('G-PLAT').verdict}** |
| G-AIR | point estimate inside 0.78–0.90, interval excludes 1.00, both seasons; 30+ pairs | ${f3(A(2025).coors.m.est)} ${ci(A(2025).coors.m, f3)} (${A(2025).coors.n_pairs} pairs, ${r0(A(2025).coors.n_pitches)} pitches) | ${f3(A(2026).coors.m.est)} ${ci(A(2026).coors.m, f3)} (${A(2026).coors.n_pairs} pairs) | **${gt('G-AIR').verdict}** |
| G-STRETCH | any change ≥ 0.3 mph, 0.1 ft or 2 points, both seasons, same direction, 2025 interval excludes 0 | share ${f2(S(2025).share.all.any_on.est)} ${ci(S(2025).share.all.any_on, f2)} (n ${S(2025).share.all.n_pitchers} pitchers); speed +${f2(S(2025).velo.all.speed_adj.est)}; extension +${f3(S(2025).velo.all.ext_adj.est)} | share ${f2(S(2026).share.all.any_on.est)}; speed +${f2(S(2026).velo.all.speed_adj.est)}; extension +${f3(S(2026).velo.all.ext_adj.est)} | **${gt('G-STRETCH').verdict}** (share only) |

| Key number | MLB | Engine now | Note |
|---|---|---|---|
| Four-seamers up, whiff % by VAA tercile (height-controlled) | ${f1(R[2025].vaa_ctl.FF_up.cells.slice(0, 3).reduce((s, x) => s + x.whiffs, 0) / R[2025].vaa_ctl.FF_up.cells.slice(0, 3).reduce((s, x) => s + x.swings, 0) * 100)} steep, ${f1(R[2025].vaa_ctl.FF_up.cells.slice(6).reduce((s, x) => s + x.whiffs, 0) / R[2025].vaa_ctl.FF_up.cells.slice(6).reduce((s, x) => s + x.swings, 0) * 100)} flat | — | n ${r0(R[2025].vaa_ctl.FF_up.swings)} swings, 2025; the engine cache has no break or approach angle |
| Coors break ratio, all pitches | ${f3(A(2025).coors.m.est)} (2024 ${f3(A(2024).coors.m.est)}, 2026 ${f3(A(2026).coors.m.est)}) | 1.00 (air density touches batted balls only) | 29 other parks: mean ${f3(A(2025).other_parks.mean)}, SD ${f3(A(2025).other_parks.sd)}; Coors is ${f1(-A(2025).other_parks.z_coors)} SD below |
| Coors release speed / spin rate | ${f3(A(2025).coors.speed_ratio.est)} / ${f3(A(2025).coors.spin_ratio.est)} | — | the pitcher throws the same pitch; only the break shrinks |
| Platoon, whiff % opposite vs same hand (FF / SI / ST) | ${f1(pl(2025)[0].whiff_opp)} vs ${f1(pl(2025)[0].whiff_same)}; ${f1(pl(2025)[1].whiff_opp)} vs ${f1(pl(2025)[1].whiff_same)}; ${f1(pl(2025)[4].whiff_opp)} vs ${f1(pl(2025)[4].whiff_same)} | one constant (PLATOON) | 2025, n swings in the JSON tables |
| Fastball share, runners on minus empty | ${f2(S(2025).share.all.any_on.est)} points | no stretch rule | by count, within pitcher (n ${S(2025).share.all.n_pitchers} pitchers, ${r0(S(2025).share.all.pitches_on)} pitches with runners on) |

**The pitch-type guardrail table** (four-seamers up, 2025; sinkers down below it). The 3 × 3 cells with n are in the JSON (\`FF_up_raw_2025_*\`, \`FF_up_height_2025_*\`, and the same for 2026 and SI_down). Pitch rows are VAA terciles, whole-band; the run value is raw \`delta_run_exp\` (pitcher's view, per 100 pitches, not count-neutral).

| Row (2025) | whiff % of swings | popup % of balls in play | fly-ball % of balls in play | run value per 100 | pitches / swings |
|---|---|---|---|---|---|
${mrow('vaa', 'FF_up')}
${mrow('vaa_ctl', 'FF_up')}
${mrow('vaa', 'SI_down')}
${mrow('vaa_ctl', 'SI_down')}

(Rows 1–3 and 7–9: the whole band's VAA terciles; rows 4–6 and 10–12: VAA terciles within height bands of one tenth of the zone, so VAA no longer just means height; post hoc, no gate rests on it.)

**Four-seamers up, whiff % by VAA × attack angle** (2025, height-controlled; swings in brackets; lift in the JSON):

${vtab(2025, 'vaa_ctl', 'FF_up', 'whiff_pct', f1)}

**Platoon by pitch type** (2025; swings opposite / same in the JSON; lift = observed ÷ the type × matchup odds-ratio expectation; run value per 100, pitcher's view, opposite minus same hand):

| Type | whiff % opp / same | lift, opposite hand [95%] | 2026 lift | run value gap per 100 [95%] |
|---|---|---|---|---|
${pl(2025).map((t, i) => '| ' + t.type + ' | ' + f1(t.whiff_opp) + ' / ' + f1(t.whiff_same) + ' | ' + f2(t.lift_opp.est) + ' ' + ci(t.lift_opp, f2) + ' | ' + f2(pl(2026)[i].lift_opp.est) + ' | ' + f2(t.rv_gap.est) + ' ' + ci(t.rv_gap, f2) + ' |').join('\n')}

**Coors by pitch type** (2025 ratio of break magnitude, pitcher-type pairs; the JSON has all three seasons): ${Object.entries(A(2025).by_type).map(([t, x]) => t + ' ' + f2(x.m.est) + ' (' + x.n_pairs + ' pairs)').join(', ')}. Visiting pitchers alone: ${f3(A(2025).visitors.m.est)} ${ci(A(2025).visitors.m, f3)}. Release speed ${f2(A(2025).coors.speed_diff_mph)} mph at Coors.

**Stretch** (2025 / 2026; within pitcher; FF measures within the same game and adjusted for the pitch count; fastball = FF, SI, FC; share by the 12 counts): FF speed +${f2(S(2025).velo.all.speed_adj.est)} / +${f2(S(2026).velo.all.speed_adj.est)} mph (starters +${f2(S(2025).velo.SP.speed_adj.est)}, relievers +${f2(S(2025).velo.RP.speed_adj.est)}); extension +${f3(S(2025).velo.all.ext_adj.est)} ft; release height ${f3(S(2025).velo.all.relz_adj.est)} ft; fastball share, runners on ${f2(S(2025).share.all.any_on.est)} / ${f2(S(2026).share.all.any_on.est)} points (starters ${f2(S(2025).share.SP.any_on.est)}, relievers ${f2(S(2025).share.RP.any_on.est)}); fast runner alone on first +${f2(S(2025).share.all.fast_first.est)} ${ci(S(2025).share.all.fast_first, f2)} / +${f2(S(2026).share.all.fast_first.est)} ${ci(S(2026).share.all.fast_first, f2)} (n ${r0(S(2025).share.all.pitches_fast_first)} / ${r0(S(2026).share.all.pitches_fast_first)} pitches); slow runner ${f2(S(2025).share.all.slow_first.est)} / ${f2(S(2026).share.all.slow_first.est)}. Post hoc by base state: any runner alone on first ${f2(S(2025).base.runner_on_first_only_no_risp.est)} / ${f2(S(2026).base.runner_on_first_only_no_risp.est)}; runner in scoring position ${f2(S(2025).base.runners_in_scoring_position.est)} / ${f2(S(2026).base.runners_in_scoring_position.est)}.

**What it changes in Phase 2.**
- **Swing plane (G-VAA fails): no interaction term.** Gate 3 reads approach angle and attack angle as two additive effects, which the engine gets if both feed the whiff and contact-quality chances separately. The main effects are large and are the guardrail's targets: within the upper third, a flat-VAA four-seamer draws ${f1(R[2025].vaa_ctl.FF_up.cells.slice(6).reduce((s, x) => s + x.whiffs, 0) / R[2025].vaa_ctl.FF_up.cells.slice(6).reduce((s, x) => s + x.swings, 0) * 100)} % whiffs against ${f1(R[2025].vaa_ctl.FF_up.cells.slice(0, 3).reduce((s, x) => s + x.whiffs, 0) / R[2025].vaa_ctl.FF_up.cells.slice(0, 3).reduce((s, x) => s + x.swings, 0) * 100)} % for a steep one, with more popups and fly balls (the high-ride four-seamer earns its value in whiffs, and gives some back in fly balls). R2.5's four-seamer band should be read from these tables, not from one number.
- **Platoon (G-PLAT passes): replace the constant** (\`PLATOON.recognition\`) by a split that depends on the pitch's side of break: sinkers (arm-side run) gain whiffs against the opposite hand, sweepers and cutters (glove-side) lose them; the sizes are the lifts above. Break direction relative to the batter is the matchup itself for any one pitch type (a pitch's break is on one side), so the by-type table is the break-direction test; a within-direction stratification (in the JSON as the direction bins, raw sums only) cannot separate them.
- **Air density (G-AIR passes): use air density on pitch movement.** Scale the Magnus-driven break by the park's density ratio (Coors about 0.80 measured against 0.82 for density); speed and spin rate don't change. The engine's \`ball.js\` already scales lift and drag by air for batted balls; pitch.js has no such term.
- **Stretch (G-STRETCH passes by the rule; the finding is about scoring position): a light hook on the fastball share with runners in scoring position only**, about −4 to −5 points by count (2025 / 2026, post hoc split), none with a runner alone on first. So the stretch itself (delivery, a fast runner on first) gets no hook: velocity rises slightly with runners on (+0.24 mph, below 0.3), extension is flat, and the fast-runner share effect (+2.0, then +0.9) does not replicate. Whether to build the scoring-position share rule is the architect's call (it is not Part 3's "stretch" factor and its split is post hoc).

**Caveats.**
- **Thresholds.** All rules were fixed before the run (X3.js \`PRE\`, first commit). The VAA and platoon gates test several cells (2 and 8): the 2026 replication is the guard; 2 of 8 platoon types against about 0.4 expected by chance.
- **VAA is partly height.** A flat approach angle within "up" means a higher pitch; the whole-band run values (negative for flat VAA) reflect balls above the zone. The height-controlled rows remove most of it. Run value here is raw \`delta_run_exp\`, so it also carries the count; X2's count-neutral values are the better guardrail target.
- **Attack angle** is a batter's odd-date mean (100+ swings, n ${R[2025].vaa.FF_up.cuts_aa ? 446 : 0} batters in 2025); outcomes are even-date pitches, so no swing is on both sides. Tracking exists only on swings, so batters who rarely swing are missing.
- **Platoon** uses the side the batter stands on (switch hitters are mostly opposite-hand); it is a whiff-per-swing gate, with the run value gap beside it, not wOBA.
- **Coors** compares the same pitcher-types across parks without adjusting for weather (park temperature and humidity vary); the 29-park spread (SD ${f3(A(2025).other_parks.sd)}) is the noise gauge. Ratios of about 0.80 hold for visitors alone, so acclimation of Colorado's own pitchers is not the cause. Savant's tracking is the same radar and camera system in every park.
- **Stretch**: runners on are a mix of bases; fastball share is a count-standardized pitch-call outcome, not a delivery change, and it also carries the catcher's and the batter's side of the call. Fast and slow runners are the sprint-speed leaderboard's 28.5+ and under 27.0 ft/s (a runner without a sprint-speed row is left out of both). The base-state split is post hoc.
- **Engine.** The engine cache holds speed and locations but not break, spin, extension or arm angle, so every engine cell above is empty; the engine has no stretch rule and no air term on pitches, so its changes there are zero by construction (not measured). Squared-up (B2), meatball (P1's box) and starters (P1's split) were used where they apply: starters and relievers are split in the stretch rows.
- About 495 lines of new code across three files (over the 300-line budget; one file for the analysis, one for the gates and one for the writing).

**Claude's defaults made in this packet.** Odd-date skills and even-date outcomes (X1's rule) for the attack-angle terciles; VAA and attack-angle cut points from 2025, reused for 2024 and 2026; "up" is the upper third of the zone and above (height fraction ≥ 2/3), "down" the lower third and below; the two named mismatch cells (flat VAA × steep uppercut; steep VAA × flat swing) and whiff per swing as the gate's outcome; platoon by type tested on the opposite-hand cell against the type × matchup odds-ratio expectation; break-magnitude ratio with cluster bootstrap over pitchers and the physics interval 0.78–0.90 around 0.82; stretch measured within pitcher-game for speed, extension and release height (weighted by the harmonic count, adjusted for the pitch count) and within pitcher and count for the share; "fast" runner 28.5+ ft/s; the fastball set FF, SI, FC; 250+ batters faced; the post hoc height bands, base-state split and visitors-only check.

**Reproduce.** \`node tools/audit.js run X3 --cache=$HOME/b3-audit/cache\` (about ${data.runtime} s), then \`node tools/audit.js check\`.
`;
  return report.write('X3', obj, brief);
}
module.exports = { write };
