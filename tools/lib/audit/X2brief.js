// Packet X2, part 3: the gates, tools/lib/audit/out/X2.json and docs/overhaul/briefs/X2.md (plan 8.1 and 8.2).
'use strict';
const report = require('./report');

const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const f3 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(3));
const ci = (c) => (c ? `[${f2(c[0])}, ${f2(c[1])}]` : '');
const rr = (b) => (b ? `${f2(b.r)} ${ci(b.ci)} (n ${b.n})` : '—');

function write(A) {
  const { o, M, Fm, man, fit, metrics: Mt, C, roleC, dis, D1, D2, actHalf, types, GATES, n } = A, ms = Date.now() - o.t0;
  const sl = C[2025].stuff_loc, hs = Mt.stuff.rel.half[2025], hl = Mt.loc.rel.half[2025], ys = Mt.stuff.rel.y2y, yl = Mt.loc.rel.y2y;
  const ns = [sl.n, hs.n, hl.n, ...ys.map((x) => x.n), ...yl.map((x) => x.n)];
  const ortho = (b) => (b.ci[0] >= -0.30 && b.ci[1] <= 0.30 ? 'pass' : b.ci[0] > 0.30 || b.ci[1] < -0.30 ? 'fail' : 'inconclusive');
  const rep = (d) => (d.value >= 0.10 && d.ci[0] > 0 ? 'pass' : d.ci[1] < 0.10 ? 'fail' : 'inconclusive');
  const e25 = fit['2025 even dates'], sane = ['stuff', 'loc', 'pit'].every((m) => e25[m].r2 > 0);
  const gates = [
    { id: 'X2-sane', question: 'Does each model beat its target\'s mean out of sample?', rule: GATES.sane, value: Math.min(e25.stuff.r2, e25.loc.r2, e25.pit.r2), n: e25.stuff.n, season: 2025,
      verdict: sane ? 'pass' : 'fail', replicated: ['2024 even dates', '2026 even dates'].every((k) => ['stuff', 'loc', 'pit'].every((m) => fit[k][m].r2 > 0)), consequence: 'fail: STOP (stop rule 7)' },
    { id: 'G-STUFF', question: 'MLB\'s r(Stuff, Location) and each one\'s reliability, as targets for the engine (no pass/fail on the values)', rule: GATES.stuff,
      value: sl.r, ci: sl.ci, n: sl.n, n_min: Math.min(...ns), season: 2025, verdict: ns.every((x) => x >= 150) ? 'pass' : 'inconclusive', replicated: null,
      consequence: 'the targets below are what Phase 2\'s R2.5 engine check reproduces: r(Stuff, Location), Stuff\'s and Location\'s split-half and year-to-year r' },
    { id: 'G-STUFF-ortho', question: 'Are Stuff and Location nearly orthogonal (Part 3)?', rule: GATES.ortho, value: sl.r, ci: sl.ci, n: sl.n, season: 2025,
      verdict: ortho(sl), replicated: ortho(C[2026].stuff_loc) === ortho(sl), consequence: 'pass: Part 3\'s orthogonality stands as a target; otherwise the target is MLB\'s measured r, not 0.12-0.14' },
    { id: 'G-STUFF-rep', question: 'Does Stuff repeat much more strongly than Location (Part 3)?', rule: GATES.rep, value: D1.value, ci: D1.ci, n: D1.n, season: 2025,
      verdict: rep(D1), replicated: rep(D2) === rep(D1), replicate: D2, consequence: 'pass: the engine must make Stuff the steadier of the two; otherwise the target is the measured gap' }];
  const pops = [
    ...[2024, 2025, 2026].map((y) => ({ id: 'pit' + String(y).slice(2), unit: 'pitcher-season', filter: y + ', 250+ batters faced', n: n[y] })),
    { id: 'fit', unit: 'pitches', filter: '2024-26 odd dates, scorable', n: Fm.nFit }, { id: 'all', unit: 'pitches', filter: '2024-26, scorable (of ' + A.rows + ')', n: A.scorable }];
  const targets = [
    { id: 'X2.r_stuff_location', layer: 2, rating: 'Stuff and Location (engine check R2.5)', kind: 'correlation', stat: 'r(Stuff, Location) per pitcher-season, 2025', value: sl.r, ci: sl.ci, n: sl.n },
    ...['stuff', 'loc', 'pit'].flatMap((m) => [
      { id: `X2.${m}.half`, layer: 2, rating: 'Stuff and Location (engine check R2.5)', kind: 'reliability', stat: `${m} split-half (Spearman-Brown), 2025`, value: Mt[m].rel.half[2025].r, ci: Mt[m].rel.half[2025].ci, n: Mt[m].rel.half[2025].n },
      ...Mt[m].rel.y2y.map((x) => ({ id: `X2.${m}.y2y.${x.from}`, layer: 2, rating: 'Stuff and Location (engine check R2.5)', kind: 'reliability', stat: `${m} year to year ${x.from} -> ${x.to}`, value: x.r, ci: x.ci, n: x.n })),
      { id: `X2.${m}.ladder`, layer: 1, rating: m, kind: 'ladder', stat: `${m}, runs per 100 pitches, 2025`, p: Mt[m].dist.p, n: Mt[m].dist.n }]),
    ...Object.entries(types).flatMap(([t, T]) => ['speed', 'ivb', 'hb', 'ext', 'd_speed'].map((b) => ({ id: `X2.slope.${t}.${b}`, layer: 1, rating: b === 'speed' || b === 'ext' || b === 'd_speed' ? 'velocity' : 'movement',
      kind: 'slope', stat: `Stuff of a ${t}, runs per 100 pitches per ${T.slopes[b].per}, holding the other nine physics terms fixed`, per: T.slopes[b].per, value: T.slopes[b].runs100, n: T.slope_pitches })))];
  const obj = { schema: 'b3-audit/1', packet: 'X2', title: 'The offline pitch model (Stuff, Location, Pitching)', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run X2 --cache=CACHE' }, inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: man, seed: 20261212, model: 'tools/lib/audit/out/X2-model.json' },
    populations: pops, metrics: Object.assign({}, Mt, { fit: { def: 'out-of-sample R2 per pitch: stuff against its count-neutral target, loc and pit against xrv; count = the count\'s mean alone; *_raw against raw -delta_run_exp', sets: fit } }),
    relations: [2024, 2025, 2026].flatMap((y) => Object.entries(C[y]).map(([k, b]) => ({ id: `${k}.${y}`, y: k.split('_')[1], x: [k.split('_')[0]], method: 'pearson, pitcher-seasons, bootstrap 95%', r: b.r, ci: b.ci, n: b.n })))
      .concat([{ id: 'stuff_loc.2025.disattenuated', method: 'r / sqrt(SB stuff x SB location)', r: dis, n: sl.n }, { id: 'stuff_loc.2025.sp', method: 'pearson, starters', r: roleC.sp.r, ci: roleC.sp.ci, n: roleC.sp.n },
        { id: 'stuff_loc.2025.rp', method: 'pearson, relievers', r: roleC.rp.r, ci: roleC.rp.ci, n: roleC.rp.n }, { id: 'act.half_predicts_half', method: 'actual in one half against the other (pooled both ways)', r: actHalf.r, ci: actHalf.ci, n: actHalf.n }]),
    tables: [{ id: 'types', cell: 'Stuff of the type per pitcher-season (100+ of the type), runs per 100 pitches of it; slopes per unit', rows: types }],
    targets, gates, notes: ['No FanGraphs benchmark: FanGraphs refused the runners (A2, A4), so Stuff+ / Location+ / Pitching+ could not be fetched.',
      `Location shrinkage K ${Fm.K} (CV errors ${Fm.kErr.join(', ')} for K ${[10, 30, 100, 300, 1000].join(', ')}); Location scale ${Fm.lsd}; ${Fm.inplay} balls in play denoised in the fit set.`] };

  const row = (m) => { const x = Mt[m], d = x.dist.p, h = x.rel.half, y = x.rel.y2y, p = x.predicts;
    return `| ${m === 'act' ? 'Actual' : m === 'loc' ? 'Location' : m === 'pit' ? 'Pitching' : 'Stuff'} | ${f2(d[5])} / ${f2(d[50])} / ${f2(d[95])} (SD ${f2(x.dist.sd)}) | ${rr(h[2025])} | ${f2(h[2024].r)} / ${f2(h[2026].r)} | ${y.map(rr).join('; ')} | ${p ? `${f2(p.half.r)} ${ci(p.half.ci)}; ${p.next.map((q) => f2(q.r)).join(' / ')}` : `${f2(actHalf.r)}; ${y.map((q) => f2(q.r)).join(' / ')}`} |`; };
  const fr = (k) => `| ${k} | ${f3(fit[k].stuff.r2)} | ${f3(fit[k].loc.r2)} | ${f3(fit[k].pit.r2)} | ${f3(fit[k].count.r2)} | ${f3(fit[k].loc_raw.r2)} / ${f3(fit[k].pit_raw.r2)} | ${fit[k].stuff.n} |`;
  const tr = (t) => { const T = types[t], s = T.slopes; return `| ${t} | ${T.n} | ${f2(T.p[5])} / ${f2(T.p[50])} / ${f2(T.p[95])} | ${T.half ? rr(T.half) : '—'} | ${T.y2y.map((q) => `${f2(q.r)} (${q.n})`).join(' / ')} | ${f2(s.speed.runs100)} | ${f2(s.d_speed.runs100)} | ${f2(s.ivb.runs100)} | ${f2(s.hb.runs100)} | ${f2(s.ext.runs100)} | ${f2(s.arm.runs100)} | ${f2(s.spin.runs100)} |`; };
  const gl = (g) => `| ${g.id} | ${g.rule} | ${g.id === 'X2-sane' ? f3(g.value) : f2(g.value)}${g.ci ? ' ' + ci(g.ci) : ''} (n ${g.n}${g.n_min ? '; smallest n ' + g.n_min : ''}) | ${g.id === 'G-STUFF-ortho' ? `${f2(C[2026].stuff_loc.r)} ${ci(C[2026].stuff_loc.ci)} (n ${C[2026].stuff_loc.n})` : g.id === 'G-STUFF-rep' ? `${f2(D2.value)} ${ci(D2.ci)} (n ${D2.n})` : g.id === 'X2-sane' ? `2026 even dates (Stuff, Location, Pitching): ${['stuff', 'loc', 'pit'].map((m) => f3(fit['2026 even dates'][m].r2)).join(', ')}` : '—'} | ${g.verdict}${g.replicated === null ? '' : g.replicated ? ' (replicated)' : ' (not replicated)'} |`;
  const brief = `# X2 · The offline pitch model (Stuff, Location, Pitching)
Packet X2 · built ${obj.built} · commit ${o.commit} · manifest ${man.slice(0, 19)}… · seed 20261212 · runtime ${Math.round(ms / 1000)} s · model \`tools/lib/audit/out/X2-model.json\` (${Math.round(require('fs').statSync(require('path').join(report.OUT, 'X2-model.json')).size / 1024)} KB)

**Answer.** ${sane ? 'All three models beat their targets\' means out of sample (2025 even dates, ' + e25.stuff.n + ' pitches), so the model stands.' : '**STOP: a model does not beat its target\'s mean out of sample.**'} Per pitcher-season (2025, n ${sl.n}), **r(Stuff, Location) = ${f2(sl.r)} ${ci(sl.ci)}** (disattenuated ${f2(dis)}); G-STUFF-ortho **${gates[2].verdict}**. Stuff's split-half is ${f2(hs.r)} and Location's ${f2(hl.r)}; year to year ${ys.map((x) => f2(x.r)).join(' / ')} against ${yl.map((x) => f2(x.r)).join(' / ')} (2024→25 / 2025→26), so the gap is ${f2(D1.value)} ${ci(D1.ci)} and G-STUFF-rep **${gates[3].verdict}**${gates[3].replicated ? ' (replicated in 2025→26)' : ' (2025→26: ' + rep(D2) + ')'}. G-STUFF (targets recorded) **${gates[1].verdict}**. Part 3 expected r ≈ 0.12–0.14; MLB's is near zero and slightly negative in all three seasons. Stuff predicts a pitcher's actual run value in the other half of the games better than the actual itself does (${f2(Mt.stuff.predicts.half.r)} against ${f2(actHalf.r)}) and next season's too (${Mt.stuff.predicts.next.map((q) => f2(q.r)).join(' / ')} against ${Mt.act.rel.y2y.map((q) => f2(q.r)).join(' / ')}); **Location is a stable skill (split-half ${f2(hl.r)}) but predicts almost none of the actual run value** (other half ${f2(Mt.loc.predicts.half.r)}, next season ${Mt.loc.predicts.next.map((q) => f2(q.r)).join(' / ')}), and Pitching predicts no better than Stuff (${f2(Mt.pit.predicts.half.r)}). No FanGraphs benchmark: FanGraphs refused the runners (A2, A4).

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
${gates.map(gl).join('\n')}

**Out-of-sample fit per pitch** (R²; Stuff against its count-neutral target; Location and Pitching against xrv, the run value with balls in play denoised; "count" = the count's mean alone; raw = against raw −delta_run_exp). One pitch's run value is mostly noise, so these are small by nature; the per-pitcher tables are the test.

| Set | Stuff | Location | Pitching | Count only | Location / Pitching, raw | n pitches |
|---|---|---|---|---|---|---|
${['2025 even dates', '2024 even dates', '2026 even dates', 'fit (odd dates, 2024-26)'].map(fr).join('\n')}

Stuff by type, 2025 even dates: ${Object.keys(types).map((t) => `${t} ${f3(fit['2025 even ' + t].stuff.r2)}`).join(', ')}.

**Per pitcher-season** (runs per 100 pitches, the pitcher's view, + = better for the pitcher; 250+ batters faced: n ${n[2024]} / ${n[2025]} / ${n[2026]} in 2024 / 25 / 26; split-half = games alternated by date, Spearman–Brown; "predicts" = r with the actual run value in the other half of the games (pooled both ways), then with next season's actual).

| Measure | p5 / p50 / p95, 2025 | Split-half 2025 | Split-half 2024 / 2026 | Year to year 24→25; 25→26 | Predicts actual: other half; next season 24→25 / 25→26 |
|---|---|---|---|---|---|
${['stuff', 'loc', 'pit', 'act'].map(row).join('\n')}

| r per pitcher-season | 2024 | 2025 | 2026 |
|---|---|---|---|
${Object.keys(C[2025]).map((k) => `| ${k.replace('_', ' · ').replace('loc', 'Location').replace('stuff', 'Stuff').replace('pit', 'Pitching').replace('act', 'Actual')} | ${[2024, 2025, 2026].map((y) => rr(C[y][k])).join(' | ')} |`).join('\n')}

Starters against relievers (2025): r(Stuff, Location) ${rr(roleC.sp)} against ${rr(roleC.rp)}; Stuff p50 ${f2(Mt.stuff.sp.p[50])} (SD ${f2(Mt.stuff.sp.sd)}, n ${Mt.stuff.sp.n}) against ${f2(Mt.stuff.rp.p[50])} (SD ${f2(Mt.stuff.rp.sd)}, n ${Mt.stuff.rp.n}); Location p50 ${f2(Mt.loc.sp.p[50])} against ${f2(Mt.loc.rp.p[50])}.

**Stuff by pitch type** (pitcher-seasons with 100+ of the type in 2025; runs per 100 of that type; split-half needs 30+ in each half; slopes = Stuff per 100 pitches of the type per unit, holding the other nine physics terms fixed: speed per mph, gap per mph from the primary fastball (+ = faster than it), ride and arm-side run per inch, extension per foot, arm angle per 10°, spin per 100 rpm; n ${Object.values(types).map((T) => T.slope_pitches).join(' / ')} pitches in type order).

| Type | n | p5 / p50 / p95 | Split-half | y2y 24→25 / 25→26 (n) | Speed | Gap | Ride | Run | Ext | Arm | Spin |
|---|---|---|---|---|---|---|---|---|---|---|---|
${Object.keys(types).map(tr).join('\n')}

| Key number | MLB | Engine now | Note |
|---|---|---|---|
| r(Stuff, Location), 2025 | ${rr(sl)} | — | the engine's cache has no break, spin, extension, arm angle or run value (A5), so it can't be scored yet: Phase 2's R2.5 scores it with this model |
| Stuff split-half / y2y | ${f2(hs.r)} / ${ys.map((x) => f2(x.r)).join(', ')} | — | |
| Location split-half / y2y | ${f2(hl.r)} / ${yl.map((x) => f2(x.r)).join(', ')} | — | |

**What it changes in Phase 2.**
- R2.5's engine check: score the engine's pitches with \`require('tools/lib/audit/X2').score(model, pitch)\` once the engine logs speed, break, extension, release height, arm angle and spin, and match r(Stuff, Location) ${f2(sl.r)}, the split-halves ${f2(hs.r)} / ${f2(hl.r)} and the year-to-year r above (targets \`X2.*\` in the JSON).
- P5, P6 and X1 read \`X2-model.json\` for expected run value from physics (Stuff), location and count (Location), and both (Pitching).
- Stuff's per-unit slopes by type are Layer 1 checks for Velocity, Extension and Movement's sub-ratings (how much a mph or an inch of ride is worth per 100 pitches of the type, in MLB).

**Claude's defaults** (each decided without the owner; listed for the architect and owner to keep or change).
- The target: rv = −delta_run_exp; a ball in play's value replaced by the fit set's mean for its exit speed × launch angle cell (3 mph × 3°, shrunk 20 pitches toward the launch-angle bin) plus its count's in-play offset ("xrv"), so batted-ball luck doesn't swamp the fit. Location and Pitching fit xrv (count-aware).
- Stuff's target is count-neutral: each pitch at its outcome class's league value (ball ${f3(M.outcome_values[0].runs)}, called strike ${f3(M.outcome_values[1].runs)}, whiff ${f3(M.outcome_values[2].runs)}, foul ${f3(M.outcome_values[3].runs)}, hit by pitch ${f3(M.outcome_values[4].runs)}), a ball in play at its exit speed × launch angle value; centered on the fit set's mean. A first fit on raw rv chose the largest penalty in every group (Stuff flat), and this is the usual Stuff+ approach.
- Fit set: the odd dates (day of the month) of 2024–26 pooled, not 2025's alone: with 2025's alone, 6 of 16 Stuff groups shrank to a constant. Checked on each season's even dates. This and the two choices above were made on pitch-level cross-validation only, before any per-pitcher number was computed; the model was pushed (commit 06925d3) and the gate rules committed (d5456af) before the per-pitcher run.
- Groups: 8 types (KC, SV, CS fold into CU; FO, SC into FS; FA, EP, KN, PO and untyped pitches are not scored) × platoon (same or opposite hand). Arm-side break and arm angle make the hands mirror images.
- Stuff's terms: speed, ride, arm-side run, extension, release height, arm angle, spin, and the speed, ride and run gaps from the pitcher's primary fastball that game (the most-thrown of FF and SI, else FC); standardized per group, clamped at ±5 SD, missing values at the group's mean; linear, squares and pairwise products (66 coefficients). Pitching adds the location polynomial, Location's value and their products (99). Two ridge penalties (linear terms; the rest), each from 10 to 10⁶, chosen by two-fold cross-validation inside the fit set (folds by game_pk parity).
- Location: batter-relative x (0.25 ft bins) by zone-relative height (1/6 of the zone) with an open bin at each end (14 × 14), × count × pitch class (fastball, breaking, off-speed) × platoon; four levels each shrunk toward the one above (location; location × count; × class; × platoon), K = ${Fm.K} pitches by cross-validation. Pitching stacks it, with out-of-fold Location values in its fit.
- Units: runs per 100 pitches (no "+" scale), so Phase 2 compares runs directly. Pitcher-seasons and starters as P1 (250+ batters faced; games started ≥ half of appearances); halves alternate games by date.
- The gate rules G-STUFF, G-STUFF-ortho and G-STUFF-rep (the packet gives G-STUFF no threshold; the check needs a verdict): fixed in code before the per-pitcher run.
- Slopes: central differences on every other 2025 even-date pitch. The model file uses the b3-audit/1 shell (its tables nested so no array passes 100) so \`node tools/audit.js check\` reads it like the others.

**Caveats.**
- One pitch's run value is mostly noise (R² ≈ ${f3(e25.stuff.r2)} for Stuff per pitch); the per-pitcher reliabilities are the meaningful test, and they rest on ${sl.n} pitcher-seasons.
- Per-pitcher values score every pitch, including the odd-date pitches the model was fitted on (group-level coefficients and shrunk cells, so a pitcher's own luck barely enters); "predicts next season" uses next season's actual, whose odd dates were in the fit set too.
- Stuff includes each type's own intercept, so arsenal mix counts as Stuff (as in public Stuff+). Location is count-aware, so it also reflects the counts a pitcher reaches.
- delta_run_exp carries the base-out state; Location and Pitching inherit that noise (Stuff's target doesn't).
- Several groups still chose large penalties (Stuff's chosen penalties: ${M.groups.map((g) => g.type + (g.platoon === 'same' ? 's' : 'o') + ' ' + g.stuff.lambda.linear + '/' + g.stuff.lambda.other).join(', ')}), so physics differences inside those types are weakly resolved per pitch.
- No FanGraphs benchmark (refused from the runners, A2 and A4): the model is checked only against its own out-of-sample fit and the actual run value.
- Why Location barely predicts run value is not settled here: it is count-aware (credit for strikes in the counts a pitcher reaches) and scores every location at the league's average outcome there, so a pitcher's zone-living may be offset by contact damage that Stuff, not Location, decides. P4 and X1 can look further; the target for the engine is the reliability and the near-zero r with Stuff, not predictive power.
- Size: X2.js, X2analyse.js and X2brief.js are about 480 lines, past the packets' "about 300": the logic is about 330 (the model, its scorer and the per-pitcher statistics), the rest is this brief's text and the JSON's labels.
- The slopes hold the other nine terms fixed: a faster secondary pitch with its gap fixed means the fastball got faster too; read "speed" with "gap".

**Reproduce.** Download the cache (runbook, "Getting the cache"), then \`node tools/audit.js run X2 --cache=$CACHE\` (about ${Math.round(ms / 1000)} s); \`X2_MODEL_ONLY=1\` stops after writing the model.`;
  const w = report.write('X2', obj, brief);
  console.log('  wrote ' + w.json + ' and ' + w.brief);
  return w;
}

module.exports = { write };
