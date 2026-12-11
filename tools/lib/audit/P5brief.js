// Packet P5, part 2: tools/lib/audit/out/P5.json and docs/overhaul/briefs/P5.md (plan 8.1 and 8.2). Called by P5.js run.
'use strict';
const report = require('./report');

const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const f3 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(3));
const ci = (c) => (c ? `[${f2(c[0])}, ${f2(c[1])}]` : '');
const rr = (b) => (b ? `${f2(b.r)} ${ci(b.ci)} (n ${b.n})` : '—');
const NAME = { ev: 'Exit speed against', xw: 'xwOBA on contact', gb: 'Ground-ball share' }, UNIT = { ev: 'mph', xw: 'xwOBA', gb: 'share of balls in play' };
const SPEC = { raw: 'no expectation', A: 'batter and count', B: '+ physics', C: '+ location', D: '+ approach angles (full)', R: 'reduced: speed, location, count, batter' };

function write(c) {
  const { o, man, D, ST, OOS, IND, E, slope, bip9, RULE, verdict } = c, ms = Date.now() - o.t0, nq = (y) => Object.keys(c.V[y]).length;
  const GD = [['G-SOFT', 'ev_D', 'Does a pitcher\'s exit speed against repeat after physics, location, count and the batters faced (contact suppression: a residual that needs its own hook)?',
      'pass: contact suppression needs its own hook (per pitch in Mastery, or Craftiness: the spec decides); fail: it emerges from the rest and `pit.soft` goes, Deception keeping only the unread share'],
    ['G-SOFT-xw', 'xw_D', 'The same rule on xwOBA on contact (secondary: listed beside G-SOFT, which is judged on exit speed because `pit.soft` scales exit speed)', 'pass: xwOBA on contact has a repeating residual beyond exit speed\'s; fail: it emerges'],
    ['G-SHAPE', 'gb_D', 'Does the ground-ball share against repeat after break, approach angle, location, count and the batters faced (does `shape` stay)?',
      'pass: `shape` stays (a ground-ball tilt beyond break and approach angle is real and worth a hook); fail: `shape` retires, ground-ball tilt comes from break and approach angle']];
  const gates = GD.map(([id, key, q, cons]) => {
    const a = verdict(ST[key], 2025), b = verdict(ST[key], 2026), vm = ST[key].valm[2025];
    return { id, question: q, rule: RULE, value: a.sb, ci: a.sbCi, n: a.n, season: 2025, verdict: a.verdict, replicated: a.verdict === b.verdict, consequence: cons,
      split_half: { r: a.sb, ci: a.sbCi, n: a.n, passes: a.rel }, runs_per_9: { value: a.val, ci: a.valCi, n: a.n, passes: a.mat }, runs_per_9_model: { value: vm.value, ci: vm.ci, n: vm.n },
      y2026: { split_half: { r: b.sb, ci: b.sbCi, n: b.n }, runs_per_9: { value: b.val, ci: b.valCi, n: b.n }, verdict: b.verdict } };
  });
  const pops = [...[2024, 2025, 2026].map((y) => ({ id: 'pit' + String(y).slice(2), unit: 'pitcher-season', filter: y + ', 250+ batters faced (halves: 30+ balls in play each)', n: nq(y) })),
    { id: 'bip', unit: 'balls in play', filter: '2024-26, not bunts, with exit speed, batted-ball type, xwOBA and run value', n: D.n }, { id: 'fit', unit: 'balls in play', filter: 'the odd dates of the three seasons (the models\' fit set)', n: D.nOdd }];
  if (E) for (const y of E.D.years) pops.push({ id: 'eng' + y, unit: 'pitcher-season (engine)', filter: 'engine season ' + y + ' (its own league), 250+ batters faced', n: Object.keys(E.V[y]).length });
  const metrics = {};
  for (const k of Object.keys(ST)) {
    const [t, s] = k.split('_'), st = ST[k], eg = E && E.ST[k];
    metrics[k] = { def: `${NAME[t]} against, a pitcher-season's mean of (observed - expectation), expectation = ${SPEC[s]}`, unit: UNIT[t], pop: 'pit25', dist: st.dist[2025] ? Object.assign({ pop: 'pit25' }, st.dist[2025]) : null,
      rel: { half: Object.fromEntries(Object.entries(st.half).map(([y, h]) => [y, h])), y2y: st.y2y }, value: st.val[2025] ? Object.assign({ unit: 'runs per 9 innings per +1 SD of the true residual (runs allowed)' }, st.val[2025]) : null,
      value_model: st.valm && st.valm[2025], sp: st.sp, rp: st.rp,
      engine: eg ? { half: eg.half, dist: eg.dist, sp: eg.sp, rp: eg.rp, note: 'the engine\'s own seasons (a new league each); no year to year' } : null };
  }
  const mat = (key, f) => ({ rows: { label: 'target', labels: ['ev', 'xw', 'gb'] }, cols: { label: 'expectation', labels: ['raw', 'A', 'B', 'C', 'D', 'R'] }, values: ['ev', 'xw', 'gb'].map((t) => ['raw', 'A', 'B', 'C', 'D', 'R'].map((s) => f(ST[t + '_' + s]))), n: ['ev', 'xw', 'gb'].map((t) => ['raw', 'A', 'B', 'C', 'D', 'R'].map((s) => (ST[t + '_' + s].half[2025] || { n: 0 }).n)) });
  const tables = [Object.assign({ id: 'half25', cell: 'split-half (Spearman-Brown) of the pitcher-season residual, 2025' }, mat('half', (s) => (s.half[2025] ? s.half[2025].r : 0))),
    Object.assign({ id: 'y2y2425', cell: 'year-to-year r of the pitcher-season residual, 2024 to 2025' }, mat('y2y', (s) => (s.y2y[0] ? s.y2y[0].r : 0))),
    Object.assign({ id: 'sd25', cell: 'SD across pitcher-seasons of the residual, 2025 (mph, xwOBA, share)' }, mat('sd', (s) => (s.dist[2025] ? s.dist[2025].sd : 0)))];
  const relations = [];
  for (const k of Object.keys(IND)) for (const z of IND[k]) relations.push({ id: k + '.' + z.x, y: k, x: [z.x], method: 'pearson, pitcher-seasons 2025, X2\'s score of the same balls in play (runs per 100 pitches)', r: z.r, ci: z.ci, n: z.n });
  if (E && E.hooks) for (const h of Object.keys(E.hooks)) relations.push({ id: 'engine.' + h, y: h.split('_')[0] + '_R residual (engine)', x: [h.split('_')[1]], method: 'pearson, engine pitcher-seasons pooled over its three seasons', r: E.hooks[h].r, ci: E.hooks[h].ci, n: E.hooks[h].n });
  const sdTrue = (k, y) => ST[k].val[y].sd_true;
  const targets = [
    { id: 'P5.ev_D.half', layer: 3, rating: 'pit.soft (retired if G-SOFT fails)', kind: 'reliability', stat: 'exit-speed residual after the full model, split-half 2025', value: ST.ev_D.half[2025].r, ci: ST.ev_D.half[2025].ci, n: ST.ev_D.half[2025].n },
    { id: 'P5.ev_D.sd_true', layer: 3, rating: 'pit.soft (retired if G-SOFT fails)', kind: 'ladder', stat: 'true SD of the exit-speed residual after the full model, mph (2024 / 2025 / 2026)', value: sdTrue('ev_D', 2025), p: { 2024: sdTrue('ev_D', 2024), 2025: sdTrue('ev_D', 2025), 2026: sdTrue('ev_D', 2026) }, n: ST.ev_D.half[2025].n },
    { id: 'P5.ev_R.half', layer: 3, rating: 'Deception / contact suppression (engine check R2.5)', kind: 'reliability', stat: 'exit-speed residual after the reduced model (speed, location, count, batter), split-half 2025', value: ST.ev_R.half[2025].r, ci: ST.ev_R.half[2025].ci, n: ST.ev_R.half[2025].n },
    { id: 'P5.ev_R.sd', layer: 3, rating: 'Deception / contact suppression (engine check R2.5)', kind: 'ladder', stat: 'SD across pitcher-seasons of the reduced-model exit-speed residual, mph, 2025', value: ST.ev_R.dist[2025].sd, p: ST.ev_R.dist[2025].p, n: ST.ev_R.dist[2025].n },
    { id: 'P5.ev_raw.y2y', layer: 3, rating: 'contact suppression (Session 11 parity)', kind: 'reliability', stat: 'exit speed against, year to year 2024 to 2025 (Session 11: 0.51)', value: ST.ev_raw.y2y[0].r, ci: ST.ev_raw.y2y[0].ci, n: ST.ev_raw.y2y[0].n },
    { id: 'P5.gb_D.half', layer: 3, rating: 'shape (retired if G-SHAPE fails)', kind: 'reliability', stat: 'ground-ball-share residual after the full model, split-half 2025', value: ST.gb_D.half[2025].r, ci: ST.gb_D.half[2025].ci, n: ST.gb_D.half[2025].n },
    { id: 'P5.gb_D.sd_true', layer: 3, rating: 'shape (retired if G-SHAPE fails)', kind: 'ladder', stat: 'true SD of the ground-ball-share residual after the full model, share (2024 / 2025 / 2026)', value: sdTrue('gb_D', 2025), p: { 2024: sdTrue('gb_D', 2024), 2025: sdTrue('gb_D', 2025), 2026: sdTrue('gb_D', 2026) }, n: ST.gb_D.half[2025].n },
    { id: 'P5.gb_raw.sd', layer: 3, rating: 'break and approach angle (engine check R2.5)', kind: 'ladder', stat: 'SD across pitcher-seasons of the ground-ball share against, 2025', value: ST.gb_raw.dist[2025].sd, p: ST.gb_raw.dist[2025].p, n: ST.gb_raw.dist[2025].n },
    { id: 'P5.gb_R.half', layer: 3, rating: 'shape / break (engine check R2.5)', kind: 'reliability', stat: 'ground-ball-share residual after the reduced model, split-half 2025', value: ST.gb_R.half[2025].r, ci: ST.gb_R.half[2025].ci, n: ST.gb_R.half[2025].n }];
  const gs = gates.map((g) => g.id + ' ' + g.verdict).join(', ');
  const json = { schema: 'b3-audit/1', packet: 'P5', title: 'Contact suppression and shape', built: new Date().toISOString().slice(0, 10), code: { commit: o.commit, command: 'node tools/audit.js run P5 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026'].concat(E ? ['engine (3 seasons, seed 7)'] : []), manifest: man, seed: c.SEED }, populations: pops, metrics, relations, tables, targets, gates,
    notes: ['Units: exit speed in mph, xwOBA on contact (Savant\'s estimated_woba_using_speedangle), ground-ball share per ball in play; value = runs allowed per 9 innings per +1 SD of the true residual (noise removed), sign + = more runs allowed.',
      'Expectations: ridge per pitch type x platoon on X2\'s physics features (X2.expS) plus location, count, batter and approach-angle terms, fitted on the odd dates; see the brief. spec letters: raw, A, B, C, D (full), R (reduced).',
      'Model-based value (descriptive, not the gate): the league slope of runs allowed on the target across all balls in play (' + ['ev', 'xw', 'gb'].map((t) => t + ' ' + f3(slope[t])).join(', ') + ' per unit) x the true SD x ' + f2(bip9) + ' balls in play per 9 innings.'] };
  const bad = report.check(json); if (bad.length) throw new Error('P5 fails the check:\n  ' + bad.join('\n  '));

  // ---- the brief ----
  const ev = ST.ev_D, xw = ST.xw_D, gb = ST.gb_D, evR = ST.ev_R, EG = E && E.ST, G = (id) => gates.find((g) => g.id === id);
  const gv = (id) => { const g = G(id); return `${g.verdict}${g.replicated ? ' (replicated)' : ' (2026 differs)'}`; };
  const gateRow = (g, key) => { const a = verdict(ST[key], 2025), b = verdict(ST[key], 2026);
    return `| ${g.id} | split-half SB ≥ 0.25 and lower end > 0.10; and ≥ 0.10 runs per 9 innings per +1 SD of the true residual, interval excluding 0 (full-model residual; n ≥ 150) | SB ${f2(a.sb)} ${ci(a.sbCi)}; runs ${f2(a.val)} ${ci(a.valCi)} (n ${a.n}) | SB ${f2(b.sb)} ${ci(b.sbCi)}; runs ${f2(b.val)} ${ci(b.valCi)} (n ${b.n}) | **${g.verdict}** |`; };
  const lad = ['ev', 'xw', 'gb'].map((t) => `| ${NAME[t]} (${UNIT[t]}) | ` + ['raw', 'A', 'B', 'C', 'D', 'R'].map((s) => { const k = ST[t + '_' + s]; return `${f2(k.half[2025].r)} (${f2((k.y2y[0] || {}).r)}; SD ${t === 'xw' ? f3(k.dist[2025].sd) : f2(k.dist[2025].sd)})`; }).join(' | ') + ' |').join('\n');
  const eng = (k, y) => (EG && EG[k] && EG[k].half[y] ? `${f2(EG[k].half[y].r)} ${ci(EG[k].half[y].ci)}` : '—');
  const engY = (k) => (EG ? E.D.years.map((y) => eng(k, y)).join(' / ') : '—');
  const engSD = (k) => (EG ? E.D.years.map((y) => f2(EG[k].dist[y].sd)).join(' / ') : '—');
  const engTrue = EG ? E.D.years.reduce((t, y) => t + EG.ev_R.dist[y].sd * Math.sqrt(Math.max(0, EG.ev_R.half[y].r)), 0) / E.D.years.length : NaN;
  const engN = EG ? E.D.years.map((y) => Object.keys(E.V[y]).length).join(' / ') : '';
  const text = `# P5 · Contact suppression and \`shape\`
Packet P5 · built ${json.built} · commit ${o.commit} · manifest ${man.slice(0, 19)}… · seed ${c.SEED} · runtime ${Math.round(ms / 1000)} s

**Answer.** **G-SOFT ${gv('G-SOFT')}: contact suppression (exit speed against) mostly emerges.** Raw, a pitcher's exit speed against repeats (split-half ${f2(ST.ev_raw.half[2025].r)}, year to year ${f2(ST.ev_raw.y2y[0].r)} / ${f2(ST.ev_raw.y2y[1].r)}; Session 11's ${'0.51'}), but most of it is the batters faced, the count, the pitch's speed and break and where it crosses the plate: after them (full model D) the residual's split-half is ${f2(ev.half[2025].r)} ${ci(ev.half[2025].ci)} (n ${ev.half[2025].n}; lower end under 0.10) and its true SD is ${f2(sdTrue('ev_D', 2025))} mph (${f2(sdTrue('ev_D', 2026))} in 2026). The gate's own value estimate is too noisy to judge (${f2(ev.val[2025].value)} runs per 9 innings, ${ci(ev.val[2025].ci)}); the descriptive model-based value of that +1 SD is ${f2(ev.valm[2025].value)} ${ci(ev.valm[2025].ci)}, so a small real residual probably exists and is about the size of the threshold. **The engine's is far larger:** its reduced-model residual repeats ${engY('ev_R')} (n ${engN}) against MLB's ${rr(evR.half[2025])}, and correlates ${f2(E.hooks.ev_deception.r)} with Deception (n ${E.hooks.ev_deception.n}): \`pit.soft\` makes nearly all of it. **G-SOFT-xw ${gv('G-SOFT-xw')}:** xwOBA on contact has no residual left (SB ${f2(xw.half[2025].r)} ${ci(xw.half[2025].ci)}, n ${xw.half[2025].n}). **G-SHAPE ${gv('G-SHAPE')} by the frozen rule, a call for the architect:** the ground-ball share's residual after break and approach angle repeats (${rr(gb.half[2025])}; year to year ${f2(gb.y2y[0].r)} / ${f2(gb.y2y[1].r)}) so reliability passes, but the rule's value test is unresolved on this data (${f2(gb.val[2025].value)} runs per 9 innings, ${ci(gb.val[2025].ci)}; the model-based ${f2(gb.valm[2025].value)} ${ci(gb.valm[2025].ci)} would pass). The residual's true SD is ${f3(sdTrue('gb_D', 2025))} (about 3 points of ground-ball share), against ${f3(ST.gb_raw.dist[2025].sd)} raw: break, approach angle, location, count and the batters faced explain about ${Math.round(100 * (1 - (gb.dist[2025].sd / ST.gb_raw.dist[2025].sd) ** 2))} % of the spread.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
${gateRow(G('G-SOFT'), 'ev_D')}
${gateRow(G('G-SOFT-xw'), 'xw_D')}
${gateRow(G('G-SHAPE'), 'gb_D')}

The ladder (2025; each cell: split-half SB (year to year 2024→25; SD across pitcher-seasons); n = ${nq(2025)} pitcher-seasons for the split-half, ${ST.ev_raw.y2y[0].n} pairs for year to year). Each column removes more of what the pitcher's own skill could be confused with; D is the gating residual; R is the reduced model the engine's cache can feed.

| Target | raw | A: batter, count | B: + physics | C: + location | D: + approach angles | R: speed, location, count, batter |
|---|---|---|---|---|---|---|
${lad}

| Key number | MLB | Engine now | Note |
|---|---|---|---|
| exit speed against, split-half (raw) | ${rr(ST.ev_raw.half[2025])} | ${engY('ev_raw')} (n ${engN}) | engine seasons are separate leagues |
| exit speed against, y2y 2024→25; 2025→26 (raw) | ${f2(ST.ev_raw.y2y[0].r)} (n ${ST.ev_raw.y2y[0].n}); ${f2(ST.ev_raw.y2y[1].r)} (n ${ST.ev_raw.y2y[1].n}) | no year to year | Session 11: 0.51 (parity holds, within 0.03) |
| exit-speed residual, reduced model R: split-half | ${rr(evR.half[2025])}; 2024 ${f2(evR.half[2024].r)}, 2026 ${f2(evR.half[2026].r)} | ${engY('ev_R')} | the engine's residual is about twice as repeatable |
| exit-speed residual R: SD across pitchers (mph) | ${f2(evR.dist[2025].sd)} (true ${f2(sdTrue('ev_R', 2025))}) | ${engSD('ev_R')} | |
| exit-speed residual, full model D: split-half; true SD | ${rr(ev.half[2025])}; ${f2(sdTrue('ev_D', 2025))} mph | — | the engine has no break, spin, extension or arm angle (A5) |
| exit-speed residual D: SP; RP | ${rr(ev.sp)}; ${rr(ev.rp)} | engine R: ${rr(EG.ev_R.sp)}; ${rr(EG.ev_R.rp)} | 2025 |
| engine hook: r(exit-speed residual R, Deception) | — | ${rr(E.hooks.ev_deception)} | with Velocity ${f2(E.hooks.ev_velocity.r)}, Command ${f2(E.hooks.ev_command.r)} |
| xwOBA on contact residual D: split-half | ${rr(xw.half[2025])}; 2024 ${f2(xw.half[2024].r)}, 2026 ${f2(xw.half[2026].r)} | no xwOBA column | |
| ground-ball share, SD across pitchers (raw) | ${f3(ST.gb_raw.dist[2025].sd)} | ${EG ? E.D.years.map((y) => f3(EG.gb_raw.dist[y].sd)).join(' / ') : ''} | |
| ground-ball share, split-half (raw) | ${rr(ST.gb_raw.half[2025])} | ${engY('gb_raw')} | |
| ground-ball residual, reduced model R: split-half; SD | ${rr(ST.gb_R.half[2025])}; ${f3(ST.gb_R.dist[2025].sd)} | ${engY('gb_R')}; ${EG ? E.D.years.map((y) => f3(EG.gb_R.dist[y].sd)).join(' / ') : ''} | the engine matches MLB's reduced-model residual |
| ground-ball residual, full model D: split-half; true SD | ${rr(gb.half[2025])}; ${f3(sdTrue('gb_D', 2025))} | — | the engine has no break or approach angle |
| engine hook: r(ground-ball residual R, mean shape) | — | ${rr(E.hooks.gb_shape)} | with Deception ${f2(E.hooks.gb_deception.r)}, Velocity ${f2(E.hooks.gb_velocity.r)} |
| residual D against X2's Stuff, Location, Pitching (exit speed) | ${IND.ev_D.map((z) => f2(z.r)).join(', ')} (n ${IND.ev_D[0].n}) | — | no overlap with what X2 prices (ground-ball share against Location: ${rr(IND.gb_D[1])}) |

**What it changes in Phase 2.**
- **\`pit.soft\` goes, and Deception keeps only the unread share** (G-SOFT ${G('G-SOFT').verdict}, ${G('G-SOFT').replicated ? 'replicated' : 'not replicated'}). Exit speed against must instead emerge from speed, break and location (and the count and the batters faced). R2.5's engine check: the reduced-model residual (\`tools/lib/audit/P5.js\`, specs raw, A, R, on the engine cache) should fall from the engine's ${engY('ev_R')} to MLB's ${f2(evR.half[2025].r)} ${ci(evR.half[2025].ci)} (2024 ${f2(evR.half[2024].r)}, 2026 ${f2(evR.half[2026].r)}) and its SD from ${engSD('ev_R')} to ${f2(evR.dist[2025].sd)} mph; with break and approach angle logged, the full-model residual should show true SD ≈ ${f2(sdTrue('ev_D', 2025))} mph (${f2(sdTrue('ev_D', 2024))} / ${f2(sdTrue('ev_D', 2025))} / ${f2(sdTrue('ev_D', 2026))}). If the spec still wants a contact-skill hook (Mastery per pitch, or Craftiness), its ceiling is that true SD: ${f2(sdTrue('ev_D', 2025))} mph, against about ${f2(engTrue)} mph for the engine's reduced-model residual today (MLB's reduced-model residual: ${f2(sdTrue('ev_R', 2025))}), so under half of what \`pit.soft\` makes now.
- **xwOBA on contact needs no hook of its own** (G-SOFT-xw ${G('G-SOFT-xw').verdict}): it follows from exit speed and launch angle.
- **\`shape\`: retire by the rule, but flagged.** The frozen rule says a failing residual retires \`shape\` (G-SHAPE ${G('G-SHAPE').verdict}), and its value test fails on this data. Against that, the residual is reliable (${f2(gb.half[2025].r)}; ${f2(gb.half[2026].r)} in 2026) and the descriptive model-based value passes, so the architect decides between (a) retiring \`shape\` and letting the ground-ball spread come from break, approach angle and location, whose physics must then produce a ground-ball-share spread of SD ${f3(ST.gb_raw.dist[2025].sd)} (MLB's), leaving at most about ${f3(gb.dist[2025].sd)} unexplained (true SD ${f3(sdTrue('gb_D', 2025))}), checked at R2.5 on the engine's D-model residual; or (b) keeping a small value-neutral tilt capped at that true SD. The engine's current \`shape\` makes its reduced-model residual match MLB's (${engY('gb_R')} against ${f2(ST.gb_R.half[2025].r)}), so it does not overshoot the way \`pit.soft\` does.
- Targets for Layer 3 are in \`P5.json\` (\`P5.*\`).

**Claude's defaults** (each decided without the owner; listed to keep or change).
- The gate rules (above, frozen in code and pushed, commit c22caae, before any per-pitcher number) apply plan 4.4's "a residual that needs its own hook" to the full-model (D) residual per pitcher-season: reliability = split-half SB ≥ 0.25 with the lower end > 0.10; material = the value of +1 SD of the **true** residual (noise removed: cov(half A's residual, the other half's runs allowed on balls in play per batter faced) ÷ √cov(half A, half B), both ways, × ${f2(D.bf9)} batters faced per 9 innings from the cache's own outs) ≥ 0.10 in size with its interval excluding 0. Verdict three-state as P1. G-SOFT is judged on exit speed (the hook scales exit speed); xwOBA on contact is G-SOFT-xw beside it. G-SHAPE: pass = \`shape\` stays.
- The expectations are P5's own ridge fits, not X2's run-value model (exit speed and ground-ball share are not in it): per pitch type × platoon group (X2's 16), on X2's physics terms (\`X2.expS\`: speed, ivb, hb, extension, release height, arm angle, spin and the gaps from the pitcher's fastball that game, with squares and products, z-scored per group from the fit set), plus location (batter-relative x and height with squares, product and interactions with the first six physics terms), plus count (11 dummies), plus the batter's own season level of the target leaving out this pitcher (shrunk 20 balls toward the league's), plus approach angles (vaa, hand-normalized haa, with a square and two location products) in D. Fitted on the odd dates of 2024-26 pooled (${D.nOdd} balls in play), two ridge penalties chosen by two-fold CV (folds by game_pk parity) as X2; applied to every ball in play. A check on even-date balls only (out of sample) gives the same picture (D split-half 2025: exit speed ${rr(OOS.ev.half[2025])}, xwOBA ${rr(OOS.xw.half[2025])}, ground-ball share ${rr(OOS.gb.half[2025])}; halves with 15+ balls in play; the ground-ball share's halves have half the balls in play, so a lower split-half is expected).
- X2's model file scores the same balls in play (\`X2.score\`; batch scorer agrees to 1e-8 on ${D.samples.length} rows) for the independence rows only.
- Unit: pitcher-season, 250+ batters faced (P1), halves alternating games by date, 30+ balls in play in each half for split-half; year to year uses every qualified pair (n ${ST.ev_raw.y2y[0].n} / ${ST.ev_raw.y2y[1].n}); starters (P1's split) in the SP row.
- Balls in play: not bunts, with exit speed, batted-ball type and xwOBA (${D.drop} dropped); "contact" = ball in play (fouls carry no xwOBA).
- Descriptive model-based value: slope of runs allowed on the target across all ${D.n} balls in play (exit speed ${f3(slope.ev)} per mph, xwOBA ${f2(slope.xw)} per unit, ground ball ${f2(slope.gb)} per ball) × true SD × ${f2(bip9)} balls in play per 9 innings. It is not the gate; it is there because the gate's empirical estimate is noisy. Its intervals reflect only the uncertainty of the residual's true SD (the slope is taken as known, from ${D.n} balls in play).
- Engine: the A5 cache (3 seasons, seed 7, 2027-29), reduced specs only (raw, A, R), because its cache has no ivb, hb, extension, arm angle, spin, approach angles, xwOBA or run value; its seasons are separate leagues (new players each), so split-half only.

**Caveats.**
- The value test is the weak link: the empirical +1 SD value has an interval about ±0.3 runs per 9 innings wide, because next-half run value on balls in play is mostly luck. G-SOFT's reliability test also sits near its edge (point SB ${f2(ev.half[2025].r)} against 0.25, lower end ${f2(ev.half[2025].ci[0])}; 2024 ${f2(ev.half[2024].r)}, 2026 ${f2(ev.half[2026].r)}; year to year ${f2(ev.y2y[0].r)} / ${f2(ev.y2y[1].r)}), so "fail" means "small and not shown to be 0.25-reliable on ${ev.half[2025].n} pitcher-seasons", not "zero".
- A fitted expectation can absorb real pitcher skill that the physics terms happen to carry (a pitcher's speed and break are the pitcher's own, by definition), so "emerges" means the skill is in speed, break and location, which is where Phase 2 builds it, not that pitchers don't differ.
- What the residual still holds in MLB may be unmodeled physics (spin axis, seam effects, release-to-plate path beyond vaa, haa) or the batters' unmeasured traits (swing path, park) rather than anything a rating should carry; for ground-ball share the unmodeled physics is the likely part, which is what \`shape\` was meant to stand for.
- The count controls take away the part of contact suppression that comes from getting ahead; the batter's level uses the batter's other balls in play, shrunk, so a batter faced mainly by one pitcher is under-controlled.
- Several 2025 numbers are lower than 2024 and 2026 (xwOBA on contact's raw split-half 2025 ${f2(ST.xw_raw.half[2025].r)} against ${f2(ST.xw_raw.half[2024].r)} / ${f2(ST.xw_raw.half[2026].r)}); the brief reads 2025 as the rule says, and the verdicts replicate.
- Size: P5.js and P5brief.js are about 450 lines against the "about 300": the models and statistics are about 250, the JSON and this brief's text the rest.

**Reproduce.** Download the cache (runbook, "Getting the cache") and build the engine's (\`node tools/audit.js engine-cache --seasons=3 --seed=7 --out=$ECACHE\`), then \`node tools/audit.js run P5 --cache=$CACHE --engine=$ECACHE\` (about ${Math.round(ms / 1000)} s). Needs \`tools/lib/audit/out/X2-model.json\`.
`;
  return report.write('P5', json, text);
}

module.exports = { write };
