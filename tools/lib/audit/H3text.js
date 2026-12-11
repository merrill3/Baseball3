// H3's brief text (called by H3brief.build). Numbers come from the run; the wording of what they mean is fixed here.
'use strict';
const cache = require('./cache');

function write(o, data, G, obj, report, F) {
  const { pt, pp, ival, get, tab, mk, pairRows, gt, ga, rk, P, P6, M, fit, rar } = F, { R, E, eyears, tune, PRE } = data;
  const g = Object.fromEntries(G.map((x) => [x.id, x])), e1 = eyears[0];
  const wa = (D, id, nm) => get(fit(D, id), nm), K = (D, nm) => wa(D, 'both_k_all', nm);
  const s = (e, f) => f(e.est) + ' [' + f(e.ci[0]) + ', ' + f(e.ci[1]) + ']';
  const meet = (D) => wa(D, 'meetlin_xw', 'mlin'), st = (D, id, nm) => wa(D, id, nm);
  const gw = (id) => g[id];
  const brief = `# H3 · The order, fatigue and adaptation
Packet H3 · built 2026-12-11 · commit ${o.commit} · manifest ${cache.manifestHash(o.cache).slice(0, 18)}… · seed ${data.seed} · runtime ${data.runtime} s

**Answer.** **G-TTO is inconclusive** by its frozen precision rule: on wOBA, MLB's order dummy (3rd time or later, ${s(wa(R[2025], 'both_w_all', 'tto3'), pt)} points, n ${wa(R[2025], 'both_w_all', 'tto3').n.toLocaleString('en-US')} PAs in 2025; ${s(wa(R[2026], 'both_w_all', 'tto3'), pt)} in 2026) and its pitch-count effect at 75 pitches (${s(wa(R[2025], 'both_w_all', 'fatigue@75'), pt)}; ${s(wa(R[2026], 'both_w_all', 'fatigue@75'), pt)}) have 95% intervals about ±17–19 points wide, against a floor of ±10. Inside those intervals the engine's numbers fit (order ${s(wa(E[e1], 'both_w_all', 'tto3'), pt)} and ${s(wa(E[eyears[1]], 'both_w_all', 'tto3'), pt)} in its two seasons; fatigue at 75 ${s(wa(E[e1], 'both_w_all', 'fatigue@75'), pt)}), so wOBA gives no reason to refit \`PITCH.familiar\` or \`fade\` in size. The finer outcome says the **mix is different**: MLB's strikeouts fall through the order (2nd time ${s(K(R[2025], 'tto2'), pp)} points, 3rd+ ${s(K(R[2025], 'tto3'), pp)}; 2026 ${s(K(R[2026], 'tto3'), pp)}) and do not fall with the pitch count (at 75 pitches ${s(K(R[2025], 'fatigue@75'), pp)}), while the engine's strikeouts do not fall through the order (3rd+ ${s(K(E[e1], 'tto3'), pp)}) and fall with the pitch count (${s(K(E[e1], 'fatigue@75'), pp)}). **G-ADAPT fails**: a meeting tier is worth ${s(meet(R[2025]), pt)} xwOBA points in 2025 (${s(meet(R[2026]), pt)} in 2026; n ${R[2025].meet_tiers.reduce((a, b) => a + b, 0).toLocaleString('en-US')} PAs; the bar is +10), and first-season pitchers' second-half-minus-first-half gap against veterans' is ${pt(rk[0].gap)} points (interval ${pt(rk[0].ci[0])} to ${pt(rk[0].ci[1])}; ${rk[0].n_rookies} rookies against ${rk[0].n_veterans} veterans in 2025; ${rk[1].n_rookies} against ${rk[1].n_veterans} in 2026, both under the 30-rookie floor, so that clause alone would be inconclusive). Rarity does not change through the order (rarity × 3rd time ${rar(R[2025], 'rar_w_all', 'rar3', pt)} wOBA points per SD, 2025). The tunneling look (descriptive) finds a gradient in chase, not in whiffs.

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-TTO | engine inside MLB's interval for the order dummy and the 75-pitch effect (wOBA), and MLB's interval within ±10 points | order ${s(wa(R[2025], 'both_w_all', 'tto3'), pt)}; 75 pitches ${s(wa(R[2025], 'both_w_all', 'fatigue@75'), pt)} (n ${wa(R[2025], 'both_w_all', 'tto3').n.toLocaleString('en-US')}) | order ${pt(wa(R[2026], 'both_w_all', 'tto3').est)}; 75 pitches ${pt(wa(R[2026], 'both_w_all', 'fatigue@75').est)} | **${gw('G-TTO').verdict}** (the engine is inside both intervals in both seasons; the precision floor fails) |
| G-ADAPT | a meeting-tier slope or the rookies' gap ≥ +10 xwOBA points, interval excluding 0, same sign in 2026 | tier slope ${s(meet(R[2025]), pt)} (n ${meet(R[2025]).n.toLocaleString('en-US')}); rookies' gap ${pt(rk[0].gap)} [${pt(rk[0].ci[0])}, ${pt(rk[0].ci[1])}] (${rk[0].pa_rookies.toLocaleString('en-US')} rookie PAs) | tier slope ${pt(meet(R[2026]).est)}; gap ${pt(rk[1].gap)} | **${gw('G-ADAPT').verdict}** |

Coefficients are in points of 0.001 above the leave-one-PA-out log5 expectation (strikeouts in percentage points). The same model on all four datasets (\`both_*\` in the JSON): const, same-hand, batter-at-home, the order dummies, and a four-term pitch-count spline.

**wOBA, all pitchers** (the gate's rows)

${tab('both_w_all', pt)}

**wOBA, starters only** (n ${wa(R[2025], 'both_w_SP', 'tto3').n.toLocaleString('en-US')} PAs in 2025)

${tab('both_w_SP', pt)}

**Strikeouts, percentage points, all pitchers**

${tab('both_k_all', pp)}

**xwOBA, all pitchers (MLB only)**

${tab('both_xw_all', pt)}

| Key number | MLB 2025 | MLB 2026 | Engine now (${eyears.join(', ')}) | Note |
|---|---|---|---|---|
| Order, 3rd+ time, wOBA points | ${s(wa(R[2025], 'both_w_all', 'tto3'), pt)} | ${s(wa(R[2026], 'both_w_all', 'tto3'), pt)} | ${pt(wa(E[e1], 'both_w_all', 'tto3').est)} / ${pt(wa(E[eyears[1]], 'both_w_all', 'tto3').est)} | n in the JSON; the engine is \`PITCH.familiar\` alone, the pitch count held |
| Order alone (no count terms), wOBA points | ${s(wa(R[2025], 'order_w_all', 'tto3'), pt)} | ${s(wa(R[2026], 'order_w_all', 'tto3'), pt)} | ${pt(wa(E[e1], 'order_w_all', 'tto3').est)} | same model without the spline |
| Pitch count alone, effect at 75 pitches | ${s(wa(R[2025], 'count_w_all', 'fatigue@75'), pt)} | ${s(wa(R[2026], 'count_w_all', 'fatigue@75'), pt)} | ${pt(wa(E[e1], 'count_w_all', 'fatigue@75').est)} | no order terms: the two are collinear, which is why the joint model is the gate's |
| Per earlier meeting in the game ("faced today", linear, cap 3), wOBA points | ${s(wa(R[2025], 'lin_w_all', 'per'), pt)} | ${s(wa(R[2026], 'lin_w_all', 'per'), pt)} | ${pt(wa(E[e1], 'lin_w_all', 'per').est)} | the engine's own form (\`familiar\` is linear in \`seen\`) |
| Strikeouts at 75 pitches, points | ${s(K(R[2025], 'fatigue@75'), pp)} | ${s(K(R[2026], 'fatigue@75'), pp)} | ${pp(K(E[e1], 'fatigue@75').est)} | the engine's fade cuts strikeouts, MLB's does not |
| Meeting-tier slope, xwOBA points (wOBA for the engine) | ${s(meet(R[2025]), pt)} | ${s(meet(R[2026]), pt)} | ${pt(wa(E[e1], 'meetlin_w', 'mlin').est)} | engine: no memory across games, so about 0 is right and the method is unbiased |
| Start against the same team: 2nd / 3rd+, xwOBA points | ${pt(st(R[2025], 'start_xw', 'n1').est)} / ${pt(st(R[2025], 'start_xw', 'n2').est)} | ${pt(st(R[2026], 'start_xw', 'n1').est)} / ${pt(st(R[2026], 'start_xw', 'n2').est)} | — | intervals in the JSON; none excludes 0 |
| Rarity × 2nd / × 3rd+ time, wOBA points per SD | ${rar(R[2025], 'rar_w_all', 'rar2', pt)} / ${rar(R[2025], 'rar_w_all', 'rar3', pt)} | ${rar(R[2026], 'rar_w_all', 'rar2', pt)} / ${rar(R[2026], 'rar_w_all', 'rar3', pt)} | — | n ${R[2025].fits.rar_w_all.n.toLocaleString('en-US')} PAs; ${R[2025].rarity_n} pitcher-seasons with a slot |

**Across games** (xwOBA points; model: the gate's plus the tiers; n PAs per tier in 2025: 0 earlier meetings ${R[2025].meet_tiers[0].toLocaleString('en-US')}, 1–2 ${R[2025].meet_tiers[1].toLocaleString('en-US')}, 3+ ${R[2025].meet_tiers[2].toLocaleString('en-US')})

| | 2025 | 2026 |
|---|---|---|
| tier 1–2 against 0 | ${s(wa(R[2025], 'meet_xw', 'm1'), pt)} | ${s(wa(R[2026], 'meet_xw', 'm1'), pt)} |
| tier 3+ against 0 | ${s(wa(R[2025], 'meet_xw', 'm2'), pt)} | ${s(wa(R[2026], 'meet_xw', 'm2'), pt)} |
| linear slope per tier (the gate) | ${s(meet(R[2025]), pt)} | ${s(meet(R[2026]), pt)} |
| starters only, slope per tier | ${s(wa(R[2025], 'meetsplin_xw', 'mlin'), pt)} | ${s(wa(R[2026], 'meetsplin_xw', 'mlin'), pt)} |
| a starter's 2nd start against a team / 3rd+ (starts in the tiers 2025: ${R[2025].starts_tiers.join(' / ')} PAs) | ${s(wa(R[2025], 'start_xw', 'n1'), pt)} / ${s(wa(R[2025], 'start_xw', 'n2'), pt)} | ${s(wa(R[2026], 'start_xw', 'n1'), pt)} / ${s(wa(R[2026], 'start_xw', 'n2'), pt)} |
| first-season pitchers: second half minus first half (n ${rk[0].n_rookies} / ${rk[1].n_rookies}) | ${pt(rk[0].rookie)} [${pt(rk[0].rookie_ci[0])}, ${pt(rk[0].rookie_ci[1])}] | ${pt(rk[1].rookie)} [${pt(rk[1].rookie_ci[0])}, ${pt(rk[1].rookie_ci[1])}] |
| veterans, the same (n ${rk[0].n_veterans} / ${rk[1].n_veterans}) | ${pt(rk[0].veteran)} [${pt(rk[0].veteran_ci[0])}, ${pt(rk[0].veteran_ci[1])}] | ${pt(rk[1].veteran)} [${pt(rk[1].veteran_ci[0])}, ${pt(rk[1].veteran_ci[1])}] |
| rookies minus veterans (the gate) | ${pt(rk[0].gap)} [${pt(rk[0].ci[0])}, ${pt(rk[0].ci[1])}] | ${pt(rk[1].gap)} [${pt(rk[1].ci[0])}, ${pt(rk[1].ci[1])}] |

**Pitch pairs, 2025** (second pitch of consecutive pitches of one PA; lift = observed ÷ the pair's own type × count × attack-zone rate over all pairs; tunnel distance in inches / speed gap in mph; cut points ${P.cuts[0].toFixed(1)} and ${P.cuts[1].toFixed(1)} in; n ${P.n_pairs.toLocaleString('en-US')} pairs, ${P.n_pitchers} pitchers; 2026 in the JSON with the same cuts)

| Second pitch after | tunnel d / speed gap | whiff % of swings (swings) | whiff lift | chase % (outside pitches) | chase lift |
|---|---|---|---|---|---|
${pairRows(P)}

2026 chase lift: ${P6.groups.map((x) => x.group + ' ' + x.chase_lift.toFixed(2)).join('; ')}. 2026 whiff lift: ${P6.groups.map((x) => x.whiff_lift.toFixed(2)).join(', ')}.

**What it changes in Phase 2.**
- **Order and pitch count (G-TTO inconclusive): keep the sizes, change the split.** wOBA cannot tell the engine from MLB, so \`PITCH.familiar\` (per meeting: unread ×${tune.familiar.unread}, timing spread ×${tune.familiar.timingSd}, square ×${tune.familiar.square}) and \`fade\` (${tune.fade.points} rating points × x^${tune.fade.power}, ${tune.fade.past} past the stamina, at most ${tune.fade.max}) are not refit on this gate. The split is what Layer 3 should examine: MLB pays the order's extra wOBA with fewer strikeouts (more contact, and better contact: xwOBA ${s(wa(R[2025], 'both_xw_all', 'tto3'), pt)} at 3rd+) and shows no strikeout loss with the pitch count, while the engine's fade removes strikeouts and its familiarity does not add contact in the K column. R2.5's calibration should add the order's K and xwOBA rows (tables above) as targets rather than wOBA alone.
- **Adaptation (G-ADAPT fails): build no League Exposure scalar** and no hook on meetings or repeated starts: the meeting slope is about zero (and the engine's null check is zero too), and no tier or start-against-a-team coefficient excludes 0.
- **Rarity × order: no decay evidence.** Rarity's order interactions are small and straddle 0 in both seasons, so G-SLOT's "faster decay through the order" clause has no support here (P3 owns that gate's other clauses).
- **Craftiness (first look only):** a matched early path is followed by more chase (lift ${P.groups[1].chase_lift.toFixed(2)}) than an unmatched one (${P.groups[3].chase_lift.toFixed(2)}), the same in 2026, but not by more whiffs (${P.groups[1].whiff_lift.toFixed(2)} against ${P.groups[3].whiff_lift.toFixed(2)}); this is a pitch-location pattern as much as a tunnel (the distance is also how far the second pitch lands from the first's line), so it is a lead for Part 3's sequencing, not a size.

**Caveats.**
- **Precision.** One season is about 183,000 PAs; an order effect of 2 to 3 wOBA points per step needs about ±10 points to separate from noise, which this model, with the spline taking a share of the same variation, does not reach. Pooling seasons would; the rule was fixed per season.
- **Order and count are collinear.** Starters are pulled by the third time through; the spline's top term (past 90 pitches) rests on few PAs and is wide in both MLB and the engine. Single-factor rows show both effects with the other left out.
- **Selection.** Pitchers who stay in are the better ones (the log5 rates are season rates), which is why the pitch-count terms come out negative (batters do worse against pitchers allowed to go deep) in MLB and in the engine alike; and relievers' orders and counts are short; the starters-only table is the cleaner read.
- **log5.** Rates are shrunk to the league by 100 PAs and leave out the PA itself; they contain the same order and fatigue effects. wOBA uses fixed 2024 weights for MLB and the engine alike.
- **Meetings** count a batter's PAs against the pitcher in earlier games of the season only; the tiers are not independent of who plays regularly. xwOBA is the estimate on balls in play and the weight on K and BB; a PA with no estimate falls back to its wOBA value (about 1 %).
- **Team of a start** is inferred: a batter in a top half is given the team of the nearest of his bottom-half games, and the game's away team is the mode of its top-half batters.
- **Rookies** are pitchers with an MLB debut in the season (from MLB's Stats API) and 200+ batters faced: survivors only, so their gap is an upper bound; the first and second halves are the pitcher's own PAs in order, and the veterans' trend carries any league drift over the year.
- **Tunnel proxy.** The release point stands for the 50 ft mark (x0 and z0 are not in the cache); distance is the gap between the two pitches' positions 20 ft later; the expected rate controls for type, count and zone but not for the speed gap or the batter.
- **Engine.** \`n_thruorder_pitcher\` is not used: the order count comes from the log in both sources (it agrees with MLB's column in ${(R[2025].parity.agree * 100).toFixed(1)} % of ${R[2025].parity.n.toLocaleString('en-US')} PAs).
- About 330 lines of new code in H3.js plus the writing in two more files (past the 300-line budget; the packet has four jobs).

**Method.** Per PA, y = outcome − log5 expectation (batter and pitcher rates leave out the PA and are shrunk 100 PAs to the league; additive for wOBA and xwOBA, odds-ratio for K, BB, HR), regressed with cluster-bootstrap intervals (500 reps over games) on the controls, the order dummies, the pitch-count spline (knots 30, 60, 90) and, in other models, the meeting tiers, start number, and arm-slot rarity (P3's, within hand). The same file reads MLB and the engine. Pitch pairs use the cache's \`vx0 vy0 vz0 ax ay az\`; the rookie split uses MLB's Stats API debut dates.

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; ECACHE=~/b3-audit/ecache
node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE --report
node tools/audit.js run H3 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check && node tools/test.js
\`\`\`

**Claude's defaults (H3).**
- wOBA with fixed 2024 weights (no sac bunts, intentional walks or catcher interference) as the gate's outcome, because the engine has no xwOBA; xwOBA, K, BB and HR beside it.
- G-TTO's rule (the packet and plan give none): the engine inside MLB 2025's interval for two quantities (the 3rd+ dummy and the 75-pitch effect, wOBA, all pitchers), MLB's half-width within ±10 points, else inconclusive. G-ADAPT: the plan's +0.010 on the meeting-tier slope (tiers coded 0, 1, 2) or the rookies' gap, "replicated" as the same sign in 2026, with floors (3,000 PAs in the 3+ tier; 30 rookies).
- Order and "faced today" from the log's own count (cap at 3+), the pitch count a spline with knots at 30, 60, 90 pitches (before the PA), starters those who throw a game's first pitch of a team.
- Log5 shrinkage 100 PAs, leave-one-PA-out; clusters are games; 500 bootstrap reps (a fit takes about a second).
- Rarity: P3's definition (kernel density of mean arm angle, bandwidth 4°, within hand, pitcher-seasons with 250+ batters faced), standardized within hand.
- The engine's two seasons (2027, 2028; seed 7) are two readings of one league; the first is the gate's value.
`;
  return report.write('H3', obj, brief, 'H3');
}
module.exports = { write };
