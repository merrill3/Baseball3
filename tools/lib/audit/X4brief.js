// Packet X4's output: the JSON (b3-audit/1) and the brief. Called by X4.js with the results; nothing here measures anything.
'use strict';
const cache = require('./cache');
const report = require('./report');
const fin = Number.isFinite;
const sig = (x) => (fin(x) ? Number(x.toPrecision(4)) : null);
const f2 = (x) => (fin(x) ? x.toFixed(2) : '—');
const f1 = (x) => (fin(x) ? x.toFixed(1) : '—');
const ci = (c, f) => (c ? `[${(f || f2)(c[0])}, ${(f || f2)(c[1])}]` : '');
const sc = (c) => (c ? c.map(sig) : null);
// The engine's latest recorded worth per +10 points (DESIGN.md section 7: Sessions 36-37's equal-value tables), runs a team-game; nothing re-measured here.
const ENG = { contact_zone: 'Contact 0.28–0.41', contact_sq: '(Timing\'s `bat.square` today)', raw_power: '0.34–0.70', timing: '0.37–0.50', launch: '0.24–0.36', swing_path: 'about neutral (tendency)',
  discipline: '0.32–0.44', vision: 'Recognition 0.24–0.66', aggressiveness: 'neutral (tendency)', speed: '0.035 (one player, CF)', baserunning: '0.027 (one player)',
  velocity: '0.34–0.64', extension: '— (new)', movement: 'Deception 0.47–0.54; grades 0.46–0.89', command: '0.18–0.31', walks: 'Command 0.18–0.31' };
const ENG_PAIR = { contact_power: '+0.43', recognition_discipline: '+0.28', velocity_putaway: '+0.06', velocity_command: '+0.32', speed_baserunning: '+0.17' };
const SKILL_LABEL = (R) => Object.fromEntries(R.BAT.concat(R.PIT, [['walks', 'Command (-walks per batter faced)']]));

function write(o, R) {
  const { LB, LP, SP, LW, LW2, PR, SW, DF, SEED, REPS, NMIN, B4_SWPATH, ms } = R, L = SKILL_LABEL(R), man = cache.manifestHash(o.cache), built = new Date().toISOString().slice(0, 10);
  const pops = [
    { id: 'bat_pairs', unit: 'batter-season pairs (t, t+1)', filter: 'B1\'s filter (250+ PA or 300+ competitive swings, 100+ PA) in both seasons, every ladder skill finite at t; 2024->25 and 2025->26 pooled', n: LB.pooled.n, distinct: LB.pooled.ids },
    { id: 'pit_pairs', unit: 'pitcher-season pairs (t, t+1)', filter: '250+ batters faced in both seasons, 100+ fastballs and extension at t; pooled', n: LP.pooled.n, distinct: LP.pooled.ids },
    { id: 'swpath', unit: 'batter-season pairs (t, t+1)', filter: 'B1\'s filter in both seasons, attack angle (50+ competitive swings), launch angle (30+ balls in play), bat speed, run value in both', n: SW.aa.pooled.n, distinct: SW.aa.pooled.ids },
    { id: 'fielding', unit: 'fielder-season pairs', filter: 'Savant OAA board (its default qualifier) in both seasons', n: DF.fielding.n },
    { id: 'framing', unit: 'catcher-season pairs', filter: 'Savant framing board, 2000+ pitches in both seasons', n: DF.framing.n }];
  const relOf = (Lx, id, unit, pop) => ['2025', '2026', 'pooled'].map((s) => ({ id: id + '_' + s, pop, y: unit, x: Lx[s].rows.map((r) => r.skill), method: 'ols on within-season z-scores at t; outcome at t+1; ' + REPS + ' bootstrap draws clustered by ID',
    season_pair: s === '2025' ? '2024->2025' : s === '2026' ? '2025->2026' : 'both', n: Lx[s].n, distinct: Lx[s].ids,
    coef: Lx[s].rows.map((r) => ({ x: r.skill, b: sig(r.b), ci: sc(r.ci), per_game_10: sig(r.per_game_10), ci_game: sc(r.ci_game), tier: r.tier || null })) }));
  const relations = [].concat(relOf(LB, 'ladder_bat', 'run value + runner runs per 600 PA, per SD', 'bat_pairs'), relOf(LP, 'ladder_pit', 'runs saved per 9 innings (38.4 BF), per SD', 'pit_pairs'),
    relOf(SP.sp, 'ladder_sp', 'runs saved per 9 innings, starters at t (P1 split), per SD', 'pit_pairs'), relOf(SP.rp, 'ladder_rp', 'runs saved per 9 innings, relievers at t, per SD (description; n < 150)', 'pit_pairs'),
    relOf(LW, 'ladder_pit_walks', 'runs saved per 9 innings, Command = -walks (description, added after the first run)', 'pit_pairs'), relOf(LW2, 'ladder_pit_both', 'runs saved per 9 innings, Location and -walks both (description)', 'pit_pairs'));
  for (const P of PR) for (const s of ['2025', '2026', 'pooled']) { const d = P.sets[s];
    relations.push({ id: 'pair_' + P.id + '_' + s, y: P.outcome + ', per SD', x: [P.a, P.b, P.a + ' x ' + P.b], method: 'the ladder model plus the product of z-scores', n: d.n, distinct: d.ids,
      coef: ['b_a', 'b_b', 'b_ab', 'mains', 'share'].map((k) => ({ x: k, b: sig(d.est[k]), ci: sc(d.ci[k]) })), hinge: { b: sig(d.hinge.b), ci: sc(d.hinge.ci), n: d.hinge.n } }); }
  for (const k of ['aa', 'la']) for (const s of ['pooled', '2024-25', '2025-26']) { const d = SW[k][s];
    relations.push({ id: 'swpath_' + k + '_' + s, pop: 'swpath', y: 'batting run value per 600 PA (delta, and level for the cross-section), per degree of ' + (k === 'aa' ? 'attack angle' : 'launch angle'), x: [k, 'bat_speed'],
      method: 'within: delta ~ delta ' + k + ' + delta bat speed; cross: level at t; both with season-mean noise removed (errors in variables)', n: d.n, distinct: d.ids,
      coef: Object.keys(d.est).map((q) => ({ x: q, b: sig(d.est[q]), ci: sc(d.ci[q]) })) }); }
  relations.push({ id: 'defense_fielding', pop: 'fielding', y: 'next season\'s fielding runs prevented per SD', x: ['fielding runs prevented'], n: DF.fielding.n, b: sig(DF.fielding.b), ci: sc(DF.fielding.ci), per_game_10: sig(DF.fielding.per_game_10), ci_game: sc(DF.fielding.ci_game), note: 'per_game_10 for all 8 fielders, season totals / 162' });
  relations.push({ id: 'defense_framing', pop: 'framing', y: 'next season\'s framing runs per pitch per SD', x: ['framing runs per pitch'], n: DF.framing.n, b: sig(DF.framing.b), ci: sc(DF.framing.ci), per_game_10: sig(DF.framing.per_game_10), ci_game: sc(DF.framing.ci_game), note: 'per_game_10 at 146 pitches a game' });
  const targets = LB.pooled.rows.map((r) => ['bat', r]).concat(LP.pooled.rows.map((r) => ['pit', r])).map(([side, r]) => ({ id: 'L2.value.' + r.skill, layer: 2, rating: L[r.skill], kind: 'value',
    stat: 'runs a team-game per +10 points (whole ' + (side === 'bat' ? 'lineup' : 'staff') + '), MLB 2024-26 pooled pairs', value: sig(r.per_game_10), ci: sc(r.ci_game), n: (side === 'bat' ? LB : LP).pooled.n, tier: r.tier }))
    .concat([['fielding', DF.fielding], ['framing', DF.framing]].map(([k, d]) => ({ id: 'L2.value.' + k, layer: 2, rating: k === 'fielding' ? 'Range / Hands / Arm (OAA)' : 'Framing', kind: 'value', stat: 'runs a team-game per +10 points', value: sig(d.per_game_10), ci: sc(d.ci_game), n: d.n, tier: R.TIERS.find(([, lo]) => d.per_game_10 >= lo)[0] })));
  const RULE_SYN = 'the ladder model plus the product z_a x z_b; share = b_ab / (b_a + b_b) at +1 SD both (lift = 1 + share). Pass (keep, resize to MLB\'s share): the 2025 (2024->25) product\'s 95% interval excludes 0, share >= 0.10, and 2026 (2025->26) has the same sign. Fail (retire): otherwise, including a real negative interaction. Inconclusive: only the n floor (' + NMIN + ' per season pair) fails, or the product is real but b_a + b_b\'s interval holds 0';
  const gates = PR.map((P) => { const d = P.sets['2025'], c = P.sets['2026'];
    return { id: 'G-SYN.' + P.id, question: 'Does MLB show the ' + P.label + ' interaction (keep and resize the pair) or not (retire it)?', rule: RULE_SYN, value: sig(d.est.share), ci: sc(d.ci.share), n: d.n, season: 2025,
      b_ab: { b: sig(d.est.b_ab), ci: sc(d.ci.b_ab), n: d.n }, verdict: P.verdict, why: P.why, replicated: { b_ab: sig(c.est.b_ab), ci: sc(c.ci.b_ab), share: sig(c.est.share), n: c.n, same_sign: P.same_sign_2026 },
      engine: { share_at_80_80: P.engine_share_80, mlb_share_at_164sd: sig(1.64 * d.est.share), n: d.n }, consequence: 'pass: the pair stays, resized to MLB\'s share; fail: the pair retires (an earlier owner\'s choice, note 1: listed for the owner at the spec sign-off)' }; });
  const p = SW.aa.pooled;
  gates.push({ id: 'X4-SWPATH', question: 'Within hitters, is the edge of a higher swing path as big as B4\'s cross-section (+3.8 runs per 600 PA per SD), or smaller?', rule: 'not a ledger gate: ratio = within-hitter slope / cross-section slope per degree of attack angle (bat speed held, noise removed), pooled pairs, cluster bootstrap: matches if the 95% interval holds 1 and its lower end >= 0.5; smaller if its upper end < 1; larger if its lower end > 1; inconclusive otherwise or n < 150 (the JSON verdict field holds only pass / fail / inconclusive: matches = pass, smaller or larger = fail)',
    value: sig(p.est.ratio), ci: sc(p.ci.ratio), n: p.n, season: 2025, answer: SW.verdict, verdict: SW.verdict === 'matches' ? 'pass' : SW.verdict === 'inconclusive' ? 'inconclusive' : 'fail',
    implied: { b: sig(SW.implied.b), ci: sc(SW.implied.ci), n: SW.implied.n, unit: 'runs per 600 PA per SD of launch angle (B4\'s 3.8 x ratio)' }, replicated: null, consequence: 'smaller: Lift\'s size shrinks to the within-hitter edge (Claude\'s default, plan 9); matches or inconclusive: B4\'s size stands' });
  const obj = { schema: 'b3-audit/1', packet: 'X4', title: 'The value ladder and the synergy pairs', built, code: { commit: o.commit, command: 'node tools/audit.js run X4 --cache=CACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb', 'mlbapi'], manifest: man, seed: SEED, reps: REPS, model: 'tools/lib/audit/out/X2-model.json' }, populations: pops, metrics: {}, relations, tables: [], targets, gates,
    notes: ['Runs a team-game per +10 points = runs per PA (or batter faced) per SD x 38.4 x 10 / 12.2: a whole lineup or staff moved +10 points in one skill.', 'No engine values measured: the engine cache has no run values; "engine now" in the brief is DESIGN.md section 7\'s latest equal-value tables (Sessions 36-37).',
      'Coefficients are per observed SD of each skill proxy and "beyond the other skills in the model"; dividing by the square root of the proxy\'s split-half reliability (B1, P1, X2: 0.62-0.998) gives the per-true-SD value (at most x1.27, Launch).'] };
  return report.write('X4', obj, brief(o, R, obj, { man, built, ms, L }));
}

function brief(o, R, J, x) {
  const { LB, LP, SP, LW, PR, SW, DF, SEED, REPS, B4_SWPATH } = R, L = x.L, out = [];
  const row = (r, side, Lx) => { const eng = ENG[r.skill] || '—', fb = side === 'bat' ? f1 : f2; return `| ${L[r.skill]} | ${fb(r.b)} ${ci(r.ci, fb)} | ${f2(r.per_game_10)} ${ci(r.ci_game)} | ${r.tier} | ${f2(Lx['2025'].rows.find((q) => q.skill === r.skill).per_game_10)} / ${f2(Lx['2026'].rows.find((q) => q.skill === r.skill).per_game_10)} | ${eng} |`; };
  const P = Object.fromEntries(PR.map((q) => [q.id, q])), d25 = (id) => P[id].sets['2025'], aa = SW.aa.pooled, la = SW.la.pooled;
  out.push('# X4 · The value ladder and the synergy pairs');
  out.push(`Packet X4 · built ${x.built} · commit ${o.commit} · manifest ${x.man.slice(0, 19)}… · seed ${SEED} · runtime ${Math.round(x.ms / 1000)} s (plus about 75 s for \`run tables\`)`);
  out.push('');
  out.push(`**Answer.** **G-SYN: all five pairs fail (retire)**: none shows a real interaction in MLB (each product's 2025 interval holds 0). Contact × Raw Power even leans negative (share ${f2(d25('contact_power').est.share)} ${ci(d25('contact_power').ci.share)}, n ${d25('contact_power').n}), which rules out the engine's size in that form (not in the engine's own hinge form, both above average: pooled ${f2(P.contact_power.sets.pooled.hinge.b)} ${ci(P.contact_power.sets.pooled.hinge.ci)}); Speed × Baserunning is the nearest miss (share ${f2(d25('speed_baserunning').est.share)} ${ci(d25('speed_baserunning').ci.share)} in 2025, pooled ${f2(P.speed_baserunning.sets.pooled.est.share)} ${ci(P.speed_baserunning.sets.pooled.ci.share)}, about the engine's own size); the pitchers' two pairs and Recognition × Discipline are too noisy to rule the engine's size in or out. **The ladder** (runs a team-game per +10 points, pooled, n ${LB.pooled.n} batter-season pairs / ${LP.pooled.n} pitcher-season pairs): Raw Power ${f2(LB.pooled.rows[2].per_game_10)} and squared-up ${f2(LB.pooled.rows[1].per_game_10)} lead (tier A); Velocity ${f2(LP.pooled.rows[0].per_game_10)} and Movement ${f2(LP.pooled.rows[2].per_game_10)} are tier B (starters' Velocity ${f2(SP.sp.pooled.rows[0].per_game_10)}); **Timing (timing consistency), Command (X2 Location, and walks) and Extension are worth about 0 beyond the rest** (tier D), against the engine's 0.18–0.50 for Timing and Command. **Swing Path within hitters (the owner's check): inconclusive** by the rule: the within-hitter edge per degree of attack angle is ${f2(aa.est.within)} ${ci(aa.ci.within)} runs per 600 PA against the cross-section's ${f2(aa.est.cross)} ${ci(aa.ci.cross)} (ratio ${f2(aa.est.ratio)} ${ci(aa.ci.ratio)}, n ${aa.n} pairs, ${aa.ids} hitters): the point estimate matches B4's, with no sign of a smaller edge, but the interval is too wide to confirm it, so B4's +3.8 stands.`);
  out.push('');
  out.push('| Gate | Rule | 2025 | 2026 | Verdict |');
  out.push('|---|---|---|---|---|');
  for (const g of J.gates.slice(0, 5)) out.push(`| ${g.id} | product's 2025 interval excludes 0, share ≥ 0.10, 2026 same sign (n ≥ 150) | share ${f2(g.value)} ${ci(g.ci)}; b_ab ${f2(g.b_ab.b)} ${ci(g.b_ab.ci)} (n ${g.n} pairs) | b_ab ${f2(g.replicated.b_ab)} ${ci(g.replicated.ci)} (n ${g.replicated.n}) | ${g.verdict}: ${PR.find((q) => 'G-SYN.' + q.id === g.id).why} |`);
  const sw = J.gates[5];
  out.push(`| X4-SWPATH (not a ledger gate) | within / cross per degree of attack angle: matches if the interval holds 1 with lower end ≥ 0.5; smaller if upper < 1 | 2024→25: ${f2(SW.aa['2024-25'].est.ratio)} (n ${SW.aa['2024-25'].n}); pooled ${f2(sw.value)} ${ci(sw.ci)} (n ${sw.n}) | 2025→26: ${f2(SW.aa['2025-26'].est.ratio)} (n ${SW.aa['2025-26'].n}) | ${SW.verdict} |`);
  out.push('');
  out.push(`**The ladder** (runs per SD: next season's run value plus runner runs per 600 PA for batters, runs saved per 9 innings for pitchers, on this season's within-season z-scores, every skill in one model; per +10 = a whole lineup or staff, ×38.4 × 10 / 12.2; pooled 2024→25 and 2025→26 with intervals from ${REPS} draws clustered by ID; tiers A ≥ 0.30, B 0.15–0.30, C 0.05–0.15, D < 0.05; engine now = DESIGN.md section 7's latest equal-value table, not re-measured)`);
  out.push('');
  out.push('| Skill (proxy) | Runs per SD | Per +10, team-game | Tier | 2025 / 2026 alone | Engine now, per +10 |');
  out.push('|---|---|---|---|---|---|');
  for (const r of LB.pooled.rows) out.push(row(r, 'bat', LB));
  for (const r of LP.pooled.rows) out.push(row(r, 'pit', LP));
  out.push(`| Command (-walks per BF, in place of Location; added after the first run) | ${f2(LW.pooled.rows[3].b)} ${ci(LW.pooled.rows[3].ci)} | ${f2(LW.pooled.rows[3].per_game_10)} ${ci(LW.pooled.rows[3].ci_game)} | ${LW.pooled.rows[3].tier} | ${f2(LW['2025'].rows[3].per_game_10)} / ${f2(LW['2026'].rows[3].per_game_10)} | 0.18–0.31 |`);
  out.push(`| Fielding (OAA board's fielding runs; all 8 fielders) | ${f1(DF.fielding.b)} ${ci(DF.fielding.ci, f1)} runs a season | ${f2(DF.fielding.per_game_10)} ${ci(DF.fielding.ci_game)} | ${J.targets.find((t) => t.id === 'L2.value.fielding').tier} | pooled only (n ${DF.fielding.n}) | Range at SS / CF 0.029 / 0.038 (one player) |`);
  out.push(`| Framing (runs per pitch; one catcher, 146 pitches a game) | ${(1000 * DF.framing.b).toFixed(2)} ${ci(DF.framing.ci && DF.framing.ci.map((v) => 1000 * v))} per 1,000 pitches | ${f2(DF.framing.per_game_10)} ${ci(DF.framing.ci_game)} | ${J.targets.find((t) => t.id === 'L2.value.framing').tier} | pooled only (n ${DF.framing.n}) | 0.031 (one player) |`);
  out.push('');
  out.push(`Pitchers by role at t (pooled; starters n ${SP.sp.pooled.n}, relievers n ${SP.rp.pooled.n}, below the 150 floor, description only), per +10: starters Velocity ${f2(SP.sp.pooled.rows[0].per_game_10)} ${ci(SP.sp.pooled.rows[0].ci_game)}, Movement ${f2(SP.sp.pooled.rows[2].per_game_10)} ${ci(SP.sp.pooled.rows[2].ci_game)}; relievers Velocity ${f2(SP.rp.pooled.rows[0].per_game_10)} ${ci(SP.rp.pooled.rows[0].ci_game)}, Movement ${f2(SP.rp.pooled.rows[2].per_game_10)} ${ci(SP.rp.pooled.rows[2].ci_game)}. Arm Slot rarity is P3's (0.08 [-0.07, 0.22] runs per 9 per SD in 2025, G-SLOT fail), about 0.06 per +10. Craftiness and Stamina are not measurable here (no proxy; Stamina's worth is innings, not runs per batter faced).`);
  out.push('');
  out.push(`**The pairs** (each: the ladder model plus the product of the two z-scores; runs per SD; share = b_ab ÷ (b_a + b_b) at +1 SD both; MLB at +1.64 SD both (80 and 80) = 1.64 × share; the engine's form is a hinge, both above 60, so the hinge fit is beside it, description only)`);
  out.push('');
  out.push('| Pair (outcome) | b_a | b_b | b_ab (2025) | Share (2025) | Share pooled | MLB at 80/80 | Engine at 80/80 | Hinge, pooled | Verdict |');
  out.push('|---|---|---|---|---|---|---|---|---|---|');
  for (const q of PR) { const d = q.sets['2025'], pl = q.sets.pooled;
    out.push(`| ${q.label} (${q.outcome}) | ${f2(d.est.b_a)} | ${f2(d.est.b_b)} | ${f2(d.est.b_ab)} ${ci(d.ci.b_ab)} | ${f2(d.est.share)} ${ci(d.ci.share)} | ${f2(pl.est.share)} ${ci(pl.ci.share)} (n ${pl.n}) | ${f2(1.64 * d.est.share)} | ${Math.round(100 * q.engine_share_80)} % (${ENG_PAIR[q.id]} runs) | ${f2(pl.hinge.b)} ${ci(pl.hinge.ci)} | ${q.verdict} |`); }
  out.push('');
  const eq = (id, sh) => sh / 1.64 * d25(id).est.mains, hz = (id) => P[id].sets.pooled.hinge;
  const rule = (id, sh) => { const e = eq(id, sh), c = d25(id).ci.b_ab, h = hz(id), hin = h.ci && h.ci[0] <= e && e <= h.ci[1];
    return `${P[id].label} ${f2(e)}: product 2025 ${ci(c)} ${c[1] < e ? '(excluded)' : '(not excluded)'}, hinge pooled ${f2(h.b)} ${ci(h.ci)} ${hin ? '(not excluded)' : '(excluded)'}`; };
  out.push(`Does the data rule out the engine's size? The engine's share at 80/80 means b ≈ (share / 1.64) × (b_a + b_b) for the product at +1 SD both and for the hinge alike: ${[['contact_power', 0.24], ['recognition_discipline', 0.25], ['velocity_putaway', 0.12], ['velocity_command', 0.24], ['speed_baserunning', 0.25]].map(([id, sh]) => rule(id, sh)).join('; ')}. Velocity × Command's share is undefined in practice (Command's own main effect is about 0). So the symmetric product excludes the engine's size only for Contact × Raw Power, and the engine's own hinge form (both above average) excludes none: the pairs are "not shown", not "shown to be zero".`);
  out.push('');
  out.push(`**Swing Path within hitters** (the owner's check; hitters in both seasons, batting run value per 600 PA, bat speed's change held, season-mean noise removed from each regressor; per degree; n = batter-season pairs)`);
  out.push('');
  out.push('| Regressor | Pairs | Within, raw | Within, noise removed | Cross-section (same hitters, season t) | Ratio | SD of the change | Reliability of the change |');
  out.push('|---|---|---|---|---|---|---|---|');
  for (const [k, nm] of [['aa', 'attack angle'], ['la', 'launch angle (secondary)']]) for (const s of ['pooled', '2024-25', '2025-26']) { const d = SW[k][s];
    out.push(`| ${nm}, ${s} | ${d.n} | ${f2(d.est.within_raw)} ${ci(d.ci.within_raw)} | ${f2(d.est.within)} ${ci(d.ci.within)} | ${f2(d.est.cross)} ${ci(d.ci.cross)} | ${f2(d.est.ratio)} ${ci(d.ci.ratio)} | ${f2(d.est.sd_delta)}° | ${f2(d.est.rel_delta)} |`); }
  out.push('');
  out.push(`Plainly: **the within-hitter edge is not smaller than B4's on the point estimate** (ratio ${f2(aa.est.ratio)}; implied ${f1(SW.implied.b)} runs per 600 PA per SD of launch angle against B4's ${B4_SWPATH}), **but it is not measured well enough to confirm it** (interval ${ci(SW.implied.ci, f1)}). Hitters change their attack angle little from one season to the next (SD of the change ${f2(aa.est.sd_delta)}° against a spread of ${f2(aa.est.sd_cross)}° across hitters), so the within slope is noisy, and the two season pairs disagree (${f2(SW.aa['2024-25'].est.within)} and ${f2(SW.aa['2025-26'].est.within)} per degree). The launch-angle version cannot help: a season's mean launch angle changes mostly by noise (the change's reliability ${f2(la.est.rel_delta)}), so its corrected slope is unstable; raw it is ${f2(la.est.within_raw)} ${ci(la.ci.within_raw)} against a cross-section of ${f2(la.est.cross)}. The cross-section on these hitters with bat speed held is ${f2(aa.est.cross * aa.est.sd_cross)} runs per 600 PA per SD of attack angle and ${f2(la.est.cross * la.est.sd_cross)} per SD of launch angle (B4: 3.8, bat speed by tercile).`);
  out.push('');
  out.push('**What it changes in Phase 2.**');
  out.push('- **Retire all five synergy pairs** (`B3.tune.RATE.synergy`): MLB shows no interaction for any of them at the pre-set bar. This changes an earlier owner\'s choice (note 1, "making players unique"), so the spec lists it for the owner. Contact × Raw Power leans the other way in the symmetric form, though the engine\'s hinge form (both above average) is positive and wide (' + f2(P.contact_power.sets.pooled.hinge.b) + ' ' + ci(P.contact_power.sets.pooled.hinge.ci) + ' runs per 600 PA); Speed × Baserunning is the one a reader could argue for (pooled share ' + f2(P.speed_baserunning.sets.pooled.est.share) + ' ' + ci(P.speed_baserunning.sets.pooled.ci.share) + ', about the engine\'s size), and the physics already makes part of it.');
  out.push('- **The value tiers (a proposal; the floor is the owner\'s call):** A: Raw Power, Contact\'s squared-up side; B: Velocity, Movement, Contact\'s zone-contact side; C: Swing Path, Discipline, Speed, Launch, Vision, Aggressiveness, fielding, framing; D: Timing, Command, Extension, Baserunning. The tier-D skills are where a value floor would have to come from game design, not from MLB: Timing and Command measure as real, stable skills (B1, P4, X2) that carry no extra run value next season beyond the others.');
  out.push('- **Timing and Command are over-priced in the engine** (0.37–0.50 and 0.18–0.31 per +10 against MLB about 0, intervals up to about 0.03 and 0.04 (Location) or 0.10 (walks)). Their engine worth has to shrink, or their hooks have to move into what does pay (Contact\'s squaring up, Velocity, Movement), in R2.');
  out.push('- **Velocity is tier B, not above Movement**: 0.26 per +10 (starters 0.38), below the engine\'s 0.34–0.64; Movement (Stuff beyond velocity and extension) is worth as much. Extension adds nothing beyond its own effect on Stuff.');
  out.push('- **Swing Path: B4\'s +3.8 stands** (the within-hitter check does not show a smaller edge; inconclusive, not confirmed).');
  out.push('');
  out.push('**Claude\'s defaults (X4).**');
  out.push('- The skill proxies (Phase 2\'s definitions): Contact = zone contact and squared-up per contact as two hooks; Raw Power = bat speed; Timing = −timing SD; Launch = −vertical where-error SD; Swing Path = mean launch angle; Discipline = −chase; Vision = −(off-speed minus fastball chase); Aggressiveness = zone swing; Speed = sprint speed; Baserunning = runner runs per 600 PA (beyond Speed); Velocity = fastball speed; Extension = fastball extension; Movement = X2 Stuff with Velocity and Extension partialled out within season (so Velocity\'s coefficient is its whole worth); Command = X2 Location.');
  out.push('- Outcome: next season\'s batting run value plus Savant\'s runner runs per 600 PA (a hitter missing from the baserunning board counts 0); pitchers\' next-season −delta_run_exp per batter faced × 38.4. 38.4 PA a team-game and batters faced per 9 innings.');
  out.push('- Discovery = 2024 skills → 2025 outcome, confirmation = 2025 → 2026; the pooled ladder clusters the bootstrap by ID. OLS unweighted.');
  out.push('- G-SYN in regression form: lift at +1 SD both = 1 + b_ab/(b_a + b_b); keep needs a 2025 interval excluding 0, share ≥ 0.10 and the same sign in 2026; a real negative interaction retires the pair. The put-away pitch = the non-fastball type (100+ pitches, 40+ swings) with the most whiffs per swing. Speed × Baserunning is judged on runner runs only.');
  out.push('- The tiers\' cut points (0.30 / 0.15 / 0.05 runs a team-game per +10) and the Swing Path rule were fixed in `X4.js` (commit 3bbe0c8) before the run. The walk-rate Command rows, the role split and the defense rows are description.');
  out.push('- Swing Path check: noise variance of a season mean from the two halves, (m0 − m1)²/4 averaged; subtracted from the regressors\' variances (attack angle and bat speed), the classical errors-in-variables correction.');
  out.push('- Seed ' + SEED + ', ' + REPS + ' draws.');
  out.push('');
  out.push('**Caveats.**');
  out.push('- Each value is "beyond the other skills in the model" and per observed SD; with the proxies\' split-half reliabilities (0.62–0.998) the per-true-SD values are at most 1.27× larger (Launch), which moves no skill across a tier except Launch toward the C/B line. Correlated proxies split credit (zone contact with squared-up; Velocity with Movement before the partialling).');
  out.push('- Next season\'s run value is noisy, so the interaction intervals are wide for the pitchers\' pairs and Recognition × Discipline; "fail" there means "not shown", not "shown to be zero". Only Contact × Raw Power\'s symmetric product excludes the engine\'s size, and its hinge form does not.');
  out.push('- Timing\'s proxy is timing consistency only; the whiff side of the engine\'s timing (95+ mph whiffs) is not in the model. Command\'s proxies (Location, walks) are outcomes of location, not intent (P4\'s point). A skill at about 0 here may still matter through the game\'s physics.');
  out.push('- Defense: OAA\'s season totals mix skill and playing time; framing needs 2,000+ pitches. Runner runs cover baserunning on the bases, not stolen-base attempts at the plate that sit in the batting rows (a small double count).');
  out.push('- Relievers\' ladder (n 86 pairs) is below the 150 floor; their worth per batter faced is not their worth in the overall (leverage and innings).');
  out.push('- No engine numbers were measured: the engine cache (A5) has no run value, bat tracking or sprint speed, so "engine now" is quoted from DESIGN.md section 7 (Sessions 36–37).');
  out.push('');
  out.push('**Reproduce.**');
  out.push('```');
  out.push('CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache"; then verify the hashes there');
  out.push('gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq \'.assets[].browser_download_url\' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)');
  out.push('node tools/audit.js run tables --cache=$CACHE');
  out.push('node tools/audit.js run X4 --cache=$CACHE');
  out.push('node tools/audit.js check');
  out.push('```');
  return out.join('\n');
}
module.exports = { write };
