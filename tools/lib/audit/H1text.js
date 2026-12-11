// H1's brief text (called by H1brief.build). Numbers come from the raw results; the reading follows the rules in H1.js and H1x.js.
'use strict';
const H = require('./H1');

function text(o, raw, G, obj, F) {
  const { f1, f2, f3, pm, ci, row, P_UNITS, B_UNITS, binLab } = F, M = raw.mlb, E = raw.eng, E2 = raw.eng2, X = raw.X;
  const g = Object.fromEntries(G.map((x) => [x.id, x])), gi = g['G-HZN.inning'], gs = g['G-HZN.short'];
  const cell = (u, h) => { const m = row(M, u, h), e = row(E, u, h); return m ? pm(m.share, f2) + ' / ' + (e ? pm(e.share, f2) : '—') : '—'; };
  const hzRows = (units, hs) => hs.map((h) => '| ' + H.HZ[h] + ' | ' + Math.round(row(M, units[0][0], h).chunk_size) + ' / ' + Math.round(row(E, units[0][0], h).chunk_size) + ' | ' + units.map(([u]) => cell(u, h)).join(' | ') + ' | ' + row(M, units[0][0], h).n_chunks + ' |').join('\n');
  const gRow = (x) => `| ${x.id} | MLB's ${x.id.endsWith('inning') ? 'half-inning' : '2-3-inning'} CSW % excess share minus the engine's ≥ 0.02, and the within-game autocorrelation beats the shuffle at p < 0.01 | ${pm(x.detail.mlb_share, f3)} vs engine ${pm(x.detail.engine_share, f3)}: diff ${pm(x.value, f3)} ${ci(x.ci)} (n ${x.n} pitchers, ${x.detail.n_chunks_mlb} chunks); autocorr ${f3(x.detail.autocorr_mlb)} vs null ${f3(x.detail.null_mean_mlb)}, p ${f3(x.detail.p_mlb)} (${x.detail.n_games_mlb} pitcher-games) | H4 | ${x.verdict} (${x.detail.excess_met ? 'excess met' : 'excess not met'}; ${x.detail.autocorr_met ? 'autocorrelation met' : 'autocorrelation not met'}) |`;
  const R = (s) => s.runs, rr = (s, lab) => `| ${lab} | ${R(s).n} | ${f3(R(s).p0)} | ${f3(R(s).p1)} | ${f3(R(s).p2)} | ${f3(R(s).p3plus)} | ${f3(R(s).mean)} | ${f3(R(s).var)} | ${f2(s.rgame)} |`;
  const W = X.walk.res, wp = W.pooled, tm = X.timing.mlb, te = X.timing.eng, S1 = X.sel, est = (b, k, f) => (f || f2)(b.est[k]) + ' ' + ci(b.ci[k], f || f2);
  const ac = (s, u) => s.units[u].ac;
  const sel = (k, lab) => `| ${lab} | ${f2(S1.x4[k].b)} ${ci(S1.x4[k].ci, f2)} (n ${S1.x4[k].n} pairs) | ${f2(S1['100'][k].b)} ${ci(S1['100'][k].ci, f2)} (n ${S1['100'][k].n} pairs) | ${f2(S1.x4[k].per_game_10)} → ${f2(S1['100'][k].per_game_10)} | ${S1['100'][k].b > S1.x4[k].ci[1] ? 'yes' : 'no'} |`;
  const relS = (a) => a.map((r) => f2(r.sb)).join(' / ');
  const tbin = (t) => t.table[0].map((c, k) => { const fb = t.table[1][k]; return `| ${binLab[k]} | ${f1(100 * c[1] / c[0])} | ${f1(100 * c[3] / c[2])} | ${c[0]} | ${f1(100 * fb[1] / fb[0])} | ${f1(100 * fb[3] / fb[2])} | ${fb[0]} |`; }).join('\n');
  const walkVerdict = wp.ci.bb_corr[1] < 0 ? 'walks matter within a pitcher' : 'inconclusive';
  const timVerdict = tm.within.ci.whiff_diff[0] > 0 ? 'timing matters more against velocity' : tm.within.ci.whiff_diff[1] < 0 ? 'timing errors cost fewer whiffs per inch against 95+ fastballs, not more' : 'no difference shown';
  const flat = ['command', 'walks', 'timing'].filter((k) => S1['100'][k].b > S1.x4[k].ci[1]);
  return `# H1 · The variance ladder
Packet H1 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine_manifest ? obj.inputs.engine_manifest.slice(0, 19) + '…' : 'n/a'} · seed ${H.SEED} · ${H.DRAWS} draws, ${H.REPS} resamples, ${H.SHUF} shuffles · runtime ${raw.runtime} s

**Answer.** **G-HZN (2025 part; 2026 replication in H4): half-inning ${gi.verdict}, 2-3 innings ${gs.verdict}.** Within a game, pitchers' CSW % by half-inning is no more clustered in MLB than in the engine (excess share ${pm(gi.detail.mlb_share, f3)} against ${pm(gi.detail.engine_share, f3)}; both below 0 because an inning's three outs and the count's limits make chunks steadier than independent pitches), and adjacent half-innings don't move together beyond a shuffle (p ${f3(gi.detail.p_mlb)}). At 2-3 innings MLB's share is ${f3(gs.value)} above the engine's (${pm(gs.detail.mlb_share, f3)} against ${pm(gs.detail.engine_share, f3)}) with the lag-1-and-2 autocorrelation at p ${f3(gs.detail.p_mlb)}${gs.verdict === 'pass' ? ', at the edge of the threshold (200 shuffles resolve p in steps of 0.005), so H4\'s replication decides; the pass comes from the engine being steadier than chance (' + pm(gs.detail.engine_share, f3) + ') more than from MLB clustering, the difference\'s interval ' + ci(gs.ci) + ' holds 0, and no other pitcher unit shows an MLB edge at 2-3 innings (xwOBA ' + pm(row(M, 'pit_xwoba', 'short').share, f2) + ' against ' + pm(row(E, 'pit_xwoba', 'short').share, f2) + ', runs ' + pm(row(M, 'pit_runs', 'short').share, f2) + ' against ' + pm(row(E, 'pit_runs', 'short').share, f2) + ')' : ''}. The real gaps sit at the **game** horizon (whiff %: MLB ${pm(row(M, 'pit_whiff', 'game').share, f2)} against the engine's ${pm(row(E, 'pit_whiff', 'game').share, f2)}; CSW %: ${pm(row(M, 'pit_csw', 'game').share, f2)} against ${pm(row(E, 'pit_csw', 'game').share, f2)}), which is H2's Condition, not an inning mechanism. Runs per half-inning: MLB ${f3(R(M).p0)} scoreless, variance ${f3(R(M).var)}; the engine ${f3(R(E).p0)}, ${f3(R(E).var)}. **The added tests:** Command's walk test is ${walkVerdict} (a season's change in BB % is almost all noise: split-half r of the change ${f2(wp.est.rel_bb)}); for Timing, ${timVerdict}, and a batter's season timing consistency predicts neither whiffs nor squaring up against 95+ in MLB (the engine's does, strongly); the selection check finds ${flat.length ? 'survivorship flattening ' + flat.join(' and ') : 'no survivorship flattening'} (on 100+ batters faced, Command ${pm(S1['100'].command.b, f2)} and walks ${pm(S1['100'].walks.b, f2)} runs per 9 per SD against X4's ${pm(S1.x4.command.b, f2)} and ${pm(S1.x4.walks.b, f2)}).

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
${gRow(gi)}
${gRow(gs)}

| Key number | MLB 2025 | Engine now (2027) | Note |
|---|---|---|---|
| runs a team-game | ${f2(M.rgame)} | ${f2(E.rgame)} | Baseball-Reference 2025: 4.45 (the MLB runs are rebuilt from base-out states; see Method) |
| runs per half-inning: P(0) / variance | ${f3(R(M).p0)} / ${f3(R(M).var)} | ${f3(R(E).p0)} / ${f3(R(E).var)} | n ${R(M).n} / ${R(E).n} half-innings; engine 2028 ${f3(R(E2).p0)} / ${f3(R(E2).var)} |
| CSW % excess share, game | ${pm(row(M, 'pit_csw', 'game').share, f3)} ${ci(row(M, 'pit_csw', 'game').ci)} | ${pm(row(E, 'pit_csw', 'game').share, f3)} ${ci(row(E, 'pit_csw', 'game').ci)} | n ${row(M, 'pit_csw', 'game').n_chunks} / ${row(E, 'pit_csw', 'game').n_chunks} pitcher-games |
| whiff % excess share, game | ${pm(row(M, 'pit_whiff', 'game').share, f3)} ${ci(row(M, 'pit_whiff', 'game').ci)} | ${pm(row(E, 'pit_whiff', 'game').share, f3)} ${ci(row(E, 'pit_whiff', 'game').ci)} | the day's state (H2) |
| batters' K % excess share, game / month | ${pm(row(M, 'bat_k', 'game').share, f3)} / ${pm(row(M, 'bat_k', 'month').share, f3)} | ${pm(row(E, 'bat_k', 'game').share, f3)} / ${pm(row(E, 'bat_k', 'month').share, f3)} | n ${row(M, 'bat_k', 'game').n_chunks} batter-games |
| season excess share (true-talent share): CSW %, whiff %, batters' K %, xwOBA | ${f2(row(M, 'pit_csw', 'season').share)}, ${f2(row(M, 'pit_whiff', 'season').share)}, ${f2(row(M, 'bat_k', 'season').share)}, ${f2(row(M, 'bat_xwoba', 'season').share)} | ${f2(row(E, 'pit_csw', 'season').share)}, ${f2(row(E, 'pit_whiff', 'season').share)}, ${f2(row(E, 'bat_k', 'season').share)}, ${f2(row(E, 'bat_xwoba', 'season').share)} (wOBA) | n ${M.units.pit_csw.players} / ${M.units.bat_k.players} players (engine ${E.units.pit_csw.players} / ${E.units.bat_k.players}) |
| within-game autocorrelation of half-innings, wOBA against (lag 1 / null) | ${f3(ac(M, 'pit_woba').half.r)} / ${f3(ac(M, 'pit_woba').half.null_mean)}, p ${f3(ac(M, 'pit_woba').half.p)} | ${f3(ac(E, 'pit_woba').half.r)} / ${f3(ac(E, 'pit_woba').half.null_mean)}, p ${f3(ac(E, 'pit_woba').half.p)} | description: both above the shuffle (the order and fatigue trend inside a game) |

**The ladder, pitchers** (excess share = 1 − expected ÷ observed variance of the chunk around its parent; MLB / engine 2027; expected from each event redrawn from the pitcher's own 2025 season, the season row from the league's; 250+ batters faced, n ${M.units.pit_csw.players} MLB / ${E.units.pit_csw.players} engine pitchers; the intervals, the engine's 2028 season and the variances are in the JSON)

| Horizon | Chunk size, MLB / engine (CSW pitches) | ${P_UNITS.map((u) => u[1]).join(' | ')} | n chunks (MLB, CSW) |
|---|---|${P_UNITS.map(() => '---').join('|')}|---|
${hzRows(P_UNITS, ['pitch', 'pa', 'half', 'short', 'game', 'month', 'season'].filter((h) => row(M, 'pit_csw', h)))}

**The ladder, batters** (250+ PA, n ${M.units.bat_k.players} MLB / ${E.units.bat_k.players} engine)

| Horizon | Chunk size, MLB / engine (PA) | ${B_UNITS.map((u) => u[1]).join(' | ')} | n chunks (MLB) |
|---|---|${B_UNITS.map(() => '---').join('|')}|---|
${hzRows(B_UNITS, ['pa', 'game', 'month', 'season'])}

Reading the ladder: pitch and PA rows are about 0 by construction for one event (the PA row of a pitch-level unit is negative because a PA's pitches are tied together by the count). Half-inning and 2-3-inning rows are centred on the pitcher's game, so they exclude the day's state; they are negative for both MLB and the engine (three outs make an inning; runs are negative mostly because a PA's runs depend on who is on base). Game and month rows are centred on the season: what is left is the day's or the month's state plus fatigue and the order. Season rows are the share of the spread that is talent.

**Runs per half-inning** (team half-innings, every inning)

| Source | n | P(0) | P(1) | P(2) | P(3+) | mean | variance | runs a team-game |
|---|---|---|---|---|---|---|---|---|
${rr(M, 'MLB 2025 (rebuilt)')}
${rr(E, 'Engine 2027 (exact)')}
${rr(E2, 'Engine 2028 (exact)')}

The rebuild run on the engine matches its exact score in ${f1(100 * E.rebuild.exact_share)} % of half-innings (runs ratio ${f3(E.rebuild.runs_ratio)}, n ${E.rebuild.n}); on MLB it gives ${f2(M.rgame)} runs a team-game against Baseball-Reference's 4.45, so it undercounts by about ${f1(100 * (1 - M.rgame / 4.45))} % (runs scoring on an inning-ending play that is not a hit).

**(1) Command's walk test** (within pitcher, 250+ batters faced in both seasons, n ${wp.n} pitchers, ${wp.pairs} season pairs; x from one half of each season's games, y from the other; runs saved per 9 innings per point; X2 Stuff's change held)

| Measure | Pooled | 2024→25 | 2025→26 |
|---|---|---|---|
| BB % change, cross-half slope (raw) | ${est(wp, 'bb', f3)} | ${f3(W['2024-25'].est.bb)} (n ${W['2024-25'].n}) | ${f3(W['2025-26'].est.bb)} (n ${W['2025-26'].n}) |
| BB % change, corrected for its noise (÷ split-half r of the change, ${f2(wp.est.rel_bb)}) | ${est(wp, 'bb_corr')} | ${f2(W['2024-25'].est.bb_corr)} | ${f2(W['2025-26'].est.bb_corr)} |
| BB % change, same-half slope (mechanical: the same walks on both sides) | ${est(wp, 'bb_same_half', f3)} | | |
| zone % (P4's adjustment) change, cross-half (raw) | ${est(wp, 'z', f3)} | ${f3(W['2024-25'].est.z)} | ${f3(W['2025-26'].est.z)} |
| zone % change, corrected (÷ ${f2(wp.est.rel_z)}) | ${est(wp, 'z_corr', f3)} | ${f3(W['2024-25'].est.z_corr)} | ${f3(W['2025-26'].est.z_corr)} |
| Stuff change, per unit (runs saved per 9 per run per 100 pitches) | ${est(wp, 'stuff')} | | |

A walk costs ${f3(X.walk.walk_minus_mean_pa)} runs more than the average PA (n ${X.walk.n_walks} walks), so a point of BB % is worth ${f3(X.walk.mech_per_point)} runs per 9 mechanically; the same-half slope (${f3(wp.est.bb_same_half)}) is about that size. Across halves the change shows ${f3(wp.est.bb)} ${ci(wp.ci.bb)}: a pitcher's walk rate barely changes between seasons beyond noise (split-half r of the change ${f2(wp.est.rel_bb)}), so this design has no power to say whether a real change in walks moves results; zone %'s change is more reliable (${f2(wp.est.rel_z)}) and its slope is positive but its interval holds 0. **Reading: ${walkVerdict}.**

**(2) Timing at short horizons** (MLB 2025: ${tm.swings} swings with a contact depth, ${tm.fast_swings} at FF/SI/FC 95+, error = depth minus B1's model, |error| median ${f1(tm.err_p50)} in, 90th ${f1(tm.err_p90)} in; engine 2027: ${te.swings} swings, ${te.fast_swings} fast, error = timing ms × pitch speed, median ${f1(te.err_p50)} in)

| \\|error\\| | MLB rest: whiff % | sq % | swings | MLB fast: whiff % | sq % | swings |
|---|---|---|---|---|---|---|
${tbin(tm)}

| Slope | MLB | Engine |
|---|---|---|
| within batter, whiff % per inch, rest / fast | ${est(tm.within, 'whiff_rest')} / ${est(tm.within, 'whiff_fast')} | ${est(te.within, 'whiff_rest')} / ${est(te.within, 'whiff_fast')} |
| within batter, fast minus rest (whiff) | ${est(tm.within, 'whiff_diff')} (n ${tm.within.n} batters) | ${est(te.within, 'whiff_diff')} (n ${te.within.n}) |
| within batter, squared-up % per inch, rest / fast | ${est(tm.within, 'sq_rest')} / ${est(tm.within, 'sq_fast')} | ${est(te.within, 'sq_rest')} / ${est(te.within, 'sq_fast')} |
| season timing SD (+1 SD, odd dates) → whiff %, rest / fast (even dates; bat speed held) | ${est(tm.between, 'wr')} / ${est(tm.between, 'wf')} (n ${tm.between.n}) | ${est(te.between, 'wr')} / ${est(te.between, 'wf')} (n ${te.between.n}) |
| season timing SD → squared-up %, rest / fast | ${est(tm.between, 'sr')} / ${est(tm.between, 'sf')} | ${est(te.between, 'sr')} / ${est(te.between, 'sf')} |
| season timing SD → whiff, fast minus rest | ${est(tm.between, 'w_diff')} | ${est(te.between, 'w_diff')} |

Plainly: in MLB a swing whose contact point is off the expected depth whiffs more (about ${f1(tm.within.est.whiff_rest)} points per inch on other pitches, ${f1(tm.within.est.whiff_fast)} on 95+ fastballs; 1 inch is about 0.6 ms at 95 mph and 0.7 ms at 85, so per millisecond the gap narrows but stays), so timing errors cost whiffs at short horizons at every speed, not more against velocity. A batter's season timing consistency does not show up in the next games' whiffs or squaring up against 95+ (${est(tm.between, 'wf')} whiff points per SD), which is why its season value is about 0 (X4). The engine's timing consistency drives squaring up strongly (${f1(te.between.est.sr)} and ${f1(te.between.est.sf)} points per SD) where MLB's barely does (${f1(tm.between.est.sr)}, ${f1(tm.between.est.sf)}). **Reading: ${timVerdict}.**

**(3) Selection check** (X4's ladder, pooled 2024→25 and 2025→26; runs per SD of the proxy in its own population: per 600 PA for Timing, per 9 innings for Command; per +10 = runs a team-game; X4's populations rerun with the same code reproduce X4's point estimates)

| Skill (proxy) | X4's population | 100+ PA or batters faced | per +10, X4 → 100+ | 100+ above X4's interval |
|---|---|---|---|---|
${sel('timing', 'Timing (-timing SD)')}
${sel('command', 'Command (X2 Location)')}
${sel('walks', 'Command (-walks per batter faced)')}
${sel('raw_power', 'Raw Power (bat speed), for scale')}
${sel('velocity', 'Velocity (fastball mph), for scale')}

Split-half reliability by season (2024 / 2025 / 2026): timing SD ${relS(S1.x4.rel_timing)} in X4's batters, ${relS(S1['100'].rel_timing)} on 100+ PA; walk rate ${relS(S1.x4.rel_walks)} in X4's pitchers, ${relS(S1['100'].rel_walks)} on 100+ batters faced. The wider population is noisier, which would shrink a slope, yet Command's two proxies grow: pitchers who walk too many lose their jobs before 250 batters faced, so the 250+ ladder sees only survivors whose other skills paid for their walks. Timing does not move (still about 0 or below).

**What it changes in Phase 2.**
- **No inning or 2-3-inning mechanism from H1** unless H4 replicates the 2-3-inning edge: ${gi.verdict === 'pass' ? '' : 'the half-inning is a check only (the PA model, the base-out play, fatigue and the order own it); '}the runs-per-half-inning table is a Layer 3 check (MLB P(0) ${f3(R(M).p0)}, P(3+) ${f3(R(M).p3plus)}, variance ${f3(R(M).var)}; the engine now ${f3(R(E).p0)}, ${f3(R(E).p3plus)}, ${f3(R(E).var)}${R(E).var < R(M).var ? ': the engine has slightly fewer big innings' : ''}).
- **The engine's pitchers are steadier than chance from game to game and month to month in CSW %** (excess share ${pm(row(E, 'pit_csw', 'game').share, f2)} and ${pm(row(E, 'pit_csw', 'month').share, f2)} against MLB's ${pm(row(M, 'pit_csw', 'game').share, f2)} and ${pm(row(M, 'pit_csw', 'month').share, f2)}; its games are also longer, ${Math.round(row(E, 'pit_csw', 'game').chunk_size)} pitches against ${Math.round(row(M, 'pit_csw', 'game').chunk_size)}): a Layer 3 check for Phase 2, whatever H2 decides about Condition.
- **The game horizon is where MLB has state the engine lacks** (whiff % and CSW % excess at the game level): this is H2's Condition question, and Layer 3's target is MLB's game-level excess share by unit (the JSON's L3.excess.game).
- **Command: its value is understated by survivorship.** On everyone with 100+ batters faced, walks and Location are worth about ${f2(S1['100'].walks.per_game_10)} and ${f2(S1['100'].command.per_game_10)} runs a team-game per +10 (X4: about 0). The value floor proposal for Command can rest on the 100+ ladder; the within-pitcher walk test cannot add to it (no power).
- **Timing: its MLB worth stays about 0 at the season level, and the short horizon does not rescue it.** Timing errors cost whiffs swing by swing at every speed, but a batter's consistency doesn't carry into results, while the engine's Timing drives squaring up strongly. Phase 2 should keep Timing's per-swing whiff cost and cut its squared-up lever (squaring up now belongs to Contact, B2), which is X4's "over-priced" in mechanism form.

**Caveats.**
- The half-inning and 2-3-inning shares are negative for MLB and the engine alike: chunks bounded by three outs and by the count are steadier than independent events, so the gate reads the difference, not the level. The 2-3-inning chunks are innings 1-3, 4-6 and 7+, so they come mostly from starters.
- MLB's runs are rebuilt from base-out states (the MLB cache has no score). The first rule (delta_run_exp plus a run-expectancy table on the inning's last play) overcounted (4.96 runs a team-game against 4.45) and was replaced after the first dry run by the hit rule (see Method); the change touches only the runs unit, not the gate.
- The engine has no xwOBA; its xwOBA rows are wOBA with MLB 2025's weights. Its timing error is the swing's own timing (ms) turned into inches; MLB's is the contact depth off a model, which also carries location and swing-plane noise, so the two error scales differ (medians ${f1(tm.err_p50)} and ${f1(te.err_p50)} in) and only the slopes' signs and ratios compare.
- The timing bins (0, 1, 2, 4, 6+ in) were set before the run; half of MLB's swings land in the 6+ bin, so the within-batter slopes carry the comparison. On 95+ fastballs squared-up % rises with |error| (${f1(100 * tm.table[1][4][3] / tm.table[1][4][2])} % in the 6+ bin, slope ${pm(tm.within.est.sq_fast, f2)} per inch), so on fast pitches the depth residual partly measures where a batter chooses to meet the ball, not only a timing miss; the whiff side is the cleaner test.
- Walk test: one season's halves are small (about 125 batters faced each), so the change in BB % is mostly noise; "inconclusive" here means "not measurable this way", not "walks don't matter" (they matter mechanically by ${f3(X.walk.mech_per_point)} runs per 9 per point).
- The selection check's two populations standardize on their own SDs, and X4's population uses B1's batter filter (250+ PA or 300+ competitive swings); per-SD values compare within a population, per +10 values across them only roughly.
- G-HZN's autocorrelation p values use 200 shuffles (steps of 0.005); the 2-3-inning p (${f3(gs.detail.p_mlb)}) sits one step under the 0.01 bar. 2026 is H4's.
- About 600 lines of new code across four files (H1.js the ladder, H1x.js the three added tests, H1brief.js the gate and JSON, H1text.js this text), twice the 300-line budget; the run takes ${raw.runtime} s for MLB 2025, two engine seasons and the added tests (three seasons for the walk and selection tests), inside the 10 minutes.

**Method.** Every pitch of MLB 2025 and of the engine's seasons 2027 and 2028 (seeds 7 and 8, A5's cache) runs through the same code. For each unit and horizon the chunk's mean is compared with its parent's (the pitcher's game for half-innings and 2-3 innings; the season for games, months, PAs and pitches; the league for the season), weighted by the chunk's size; the expected variance is the same statistic with every event redrawn ${H.DRAWS} times from the player's own season (from the league's events for the season row); the excess share is 1 − expected ÷ observed, with a 1,000-resample bootstrap over players, and the MLB-minus-engine difference pairs the two bootstraps' draws. The autocorrelation takes each pitcher-game's half-innings in order, minus the game's rate, against ${H.SHUF} within-game shuffles. MLB's runs are rebuilt from the cache's runners and outs: between two pitches, runners on plus 1 for a new PA minus runners on next minus outs added; the half's last play by the rule below; the engine's are exact (its scores). The three added tests are in \`H1x.js\`'s header (fixed before the run). Pitchers 250+ batters faced, batters 250+ PA.

**Claude's defaults (H1).**
- The primary unit for G-HZN is pitchers' CSW % (the densest pitcher-only process measure); the other units are description.
- Half-inning and 2-3-inning chunks are centred on the pitcher's game (so the day's state, H2's, is out of them); game and month on the season; the season on the league. Variances weighted by chunk size; expected variance from resampling each event from the player's own season events (binary units: the same as a draw at the season rate).
- The 2-3-inning chunk is innings 1-3, 4-6, 7+; its autocorrelation is the mean of lags 1 and 2 of the half-innings (games with 4+), the half-inning's is lag 1 (games with 3+); the null shuffles a game's half-innings.
- MLB's runs: the transition rule and the last-play rule (home run: everyone; walk-off: 1; inning-ending hit: runners on third, plus second for a double, plus everyone for a triple; else 0).
- wOBA weights: MLB 2025's mean woba_value by event, for both MLB and the engine. Pitcher "runs" = runs from a PA's first pitch to the next PA's first pitch.
- The engine's 2028 season is reported beside 2027 as its own replicate (in the JSON).
- Walk test: games alternate into halves by date; x from one half, y from the other, both orientations; BB % counts intentional walks (X4's rule); the corrected slope divides by the split-half r of the change.
- Timing test: fast = FF, SI, FC at 95+ mph; B1's league timing model fitted on 2025 contact swings; within-batter linear-probability slopes; season rows need 50+ odd-date contacts and 30+ swings, 20+ contacts per band on even dates.
- Selection: X4's code reused through exported functions (X4.js gained optional population floors; its own run is unchanged).
- Seeds ${H.SEED} (the ladder) and 20261217 (the added tests).

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; ECACHE=~/b3-audit/ecache
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run tables --cache=$CACHE
node tools/audit.js run H1 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
}
module.exports = { text };
