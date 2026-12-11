// The brief text of packet E2 (docs/overhaul/briefs/E2.md), filled from the run's numbers. Part of tools/lib/audit/E2.js.
'use strict';
const E = require('./E2');

function text(D, B, obj, t) {
  const A = D.engA, C = D.cfA, M = D.mlb, M25 = M[2025].a, SV = B.SV;
  const v = (a, k) => E.val(a, k);
  const f = (x) => E.f2(x);
  const ci = (a, k) => { const e = a.res[k]; if (!e) return '—'; return f(e.v) + ' [' + f(e.ci[0]) + ', ' + f(e.ci[1]) + ']'; };
  const nM = (y) => M[y].a.n;
  const sd = (a, s) => f(v(a, s + '|sd'));
  const rel = (s) => f(D.rel[s].sb);
  const chainEng = v(A, 'chain|launch|eng'), chainMlb = v(A, 'chain|launch|mlb');
  const verdict = (g) => SV[g].verdict + (SV[g].flagged.length ? ' (' + SV[g].flagged.join(', ') + ')' : ' (none flagged)');
  const row = (g, s) => `| ${g} → ${E.LABEL[s]} | ${ci(A, `${g}|${s}|raw`)} | ${g === 'rawPower' ? '—' : ci(A, `${g}|${s}|rp`)} | ${ci(A, `${g}|${s}|oth`)} | ${ci(C, `${g}|${s}|raw`)} |`;
  const ratingRow = (g) => `| ${g} | ${ci(A, g + '|woba|raw')} | ${ci(A, g + '|woba|oth')} | ${ci(C, g + '|woba|raw')} | ${f(v(A, g + '|woba|beta'))} |`;
  const stRow = (s) => `| ${E.LABEL[s]} | ${ci(A, s + '|woba|raw')} / ${ci(A, s + '|woba|bs')} | ${M25.res[s + '|woba|raw'] ? ci(M25, s + '|woba|raw') + ' / ' + ci(M25, s + '|woba|bs') : 'n/a'} | ${f(v(A, s + '|woba|slope'))} | ${M25.res[s + '|woba|slope'] ? f(v(M25, s + '|woba|slope')) : 'n/a'} | ${sd(A, s)} | ${M25.res[s + '|sd'] ? sd(M25, s) : 'n/a'} |`;
  const dist = (s) => { const e = obj.metrics[s]; const q = (d) => (d ? `${f(d.p['5'])} / ${f(d.p['50'])} / ${f(d.p['95'])}` : 'n/a'); return `| ${E.LABEL[s]} | ${q(e.dist)} | ${q(e.mlb25)} | ${rel(s)} |`; };
  const ss = (g) => Object.values(D.season[g]);
  const lo = (g, k) => Math.min(...ss(g).map((x) => x[k].r)), hi = (g, k) => Math.max(...ss(g).map((x) => x[k].r));
  const gen = D.gen.res, cg = D.cfGen.res;
  return `# E2 · The engine's Contact and Launch (backlog items 2 and 12)
Packet E2 · built ${obj.built} · commit ${obj.code.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · seed ${E.SEED} · runtime ${t} s (plus the engine caches: 6 leagues about 4.5 minutes, the counterfactual 6 leagues about 4.5 minutes)

**Answer.** **Contact's weak link is generation, not physics and not the value chain.** In ${A.n} engine hitter-seasons (6 generated leagues, 250+ PA) Contact moves its own stats strongly (partial r ${f(v(A, 'contact|zone_contact|oth'))} with zone contact, ${f(v(A, 'contact|whiff|oth'))} with whiff, the other five ratings held), the engine's zone contact is worth as much as MLB's (r with wOBA holding bat speed ${f(v(A, 'zone_contact|woba|bs'))} against MLB 2025's ${f(v(M25, 'zone_contact|woba|bs'))}, n ${M25.n}), and yet Contact's own r with wOBA is **${f(v(A, 'contact|woba|raw'))}** [${f(A.res['contact|woba|raw'].ci[0])}, ${f(A.res['contact|woba|raw'].ci[1])}]. Holding the other five ratings it is **+${f(v(A, 'contact|woba|oth'))}**; **setting the generation's rating links to zero (same seeds, n ${C.n}) moves the raw r to +${f(v(C, 'contact|woba|raw'))}**. The links drag it: Contact goes with Raw Power at ${f(gen['contact|rawPower'].v)}, Recognition ${f(gen['contact|recognition'].v)}, Discipline ${f(gen['contact|discipline'].v)} (n ${D.gen.n} hitters; the code's \`hitLinks\` are −0.5, −0.4, −0.35; the packet's "−0.3 Raw Power link" is Session 10's old number), and those three carry value. MLB shows the same shape at the stat level (zone contact with wOBA ${f(v(M25, 'zone_contact|woba|raw'))}, n ${M25.n}), so the owner's "contact is a joke" is partly MLB-true; the engine adds to it with a trade-off that is stronger than MLB's (zone contact with bat speed ${f(v(A, 'zone_contact|bat_speed'))} against MLB's ${f(v(M[2024].a, 'zone_contact|bat_speed'))} / ${f(v(M25, 'zone_contact|bat_speed'))} / ${f(v(M[2026].a, 'zone_contact|bat_speed'))}; with the links off ${f(v(C, 'zone_contact|bat_speed'))}). **Launch has no weak link by the rule**: its r with wOBA is +${f(v(A, 'launch|woba|raw'))} raw, +${f(v(A, 'launch|woba|oth'))} holding the others, level with Timing and Recognition; Launch has no generation links (shift ${f(SV.launch.shift)}); its own stats move with it (LA spread ${f(v(A, 'launch|la_sd|oth'))}, popup ${f(v(A, 'launch|popup|oth'))}, sweet ${f(v(A, 'launch|sweet|oth'))}). The popup and pull misses explain none of it; the one place the engine's Launch chain is thin is **LA spread's value: through MLB's slopes Launch's chain would be ${f(chainMlb)} wOBA points per +10 against the engine's ${f(chainEng)}** (suggestive: MLB's slope interval is wide).

| Gate | Rule (fixed before the run; Claude's default) | Engine pooled | MLB 2025 | Verdict |
|---|---|---|---|---|
| G-E2-CONTACT | a stage is weak when: physics, partial r of the rating with its own stat < 0.5; value, the engine's own-stat r with wOBA (bat speed held) < 0.67 × MLB's; generation, the links set to zero move the raw r with wOBA by ≥ 0.10 | physics ${f(SV.contact.phys)} (n ${A.n}); value ${f(SV.contact.eng)}; generation shift ${f(SV.contact.shift)} (n ${C.n}) | value ${f(SV.contact.mlb)} (n ${M25.n}) | ${verdict('contact')} |
| G-E2-LAUNCH | the same, own stat = LA spread | physics ${f(SV.launch.phys)}; value ${f(SV.launch.eng)}; generation shift ${f(SV.launch.shift)} | value ${f(SV.launch.mlb)} (n ${M25.n}) | ${verdict('launch')} |

(E2 has no gate in plan 4.4; these two are diagnostic. "pass" means exactly one stage is flagged; "inconclusive" means none or several, here none.)

**Contact and Launch against their own stats and against wOBA** (engine, n ${A.n} hitter-seasons; Pearson r with 95% bootstrap intervals from ${E.REPS} resamples of the table; "Raw Power held" = partial r given Raw Power; "five held" = given the other five hitting ratings; last column the same raw r with the links set to zero, n ${C.n}).

| Rating → stat | r | Raw Power held | five held | links off, r |
|---|---|---|---|---|
${['contact', 'launch'].map((g) => ['zone_contact', 'whiff', 'k', 'avg', 'babip', 'woba', 'sweet', 'popup', 'la_sd', 'pull'].map((s) => row(g, s)).join('\n')).join('\n')}
${row('rawPower', 'zone_contact')}
${row('rawPower', 'woba')}

Each own-stat's split-half reliability (engine, Spearman–Brown, n ${A.n}): zone contact ${rel('zone_contact')}, whiff ${rel('whiff')}, popup ${rel('popup')}, LA spread ${rel('la_sd')}, sweet ${rel('sweet')}, AVG ${rel('avg')}, wOBA ${rel('woba')}: wOBA itself is only ${rel('woba')} reliable over a season, so no rating's r with wOBA can pass about ${f(Math.sqrt(D.rel.woba.sb))}.

**The ratings against wOBA** (n ${A.n}; wOBA with FanGraphs' weights, wRC+ is linear in it, so the same r; "per +10" = wOBA points per +10 rating points with all six ratings in one regression).

| Rating | r raw | r five held | r raw, links off | wOBA points per +10 |
|---|---|---|---|---|
${['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline'].map(ratingRow).join('\n')}

Contact's whole effect on wOBA runs through its own stats (its standardized coefficient ${f(v(A, 'contact|med|without'))} falls to ${f(v(A, 'contact|med|with'))} once zone contact, whiff and K % are in; Launch ${f(v(A, 'launch|med|without'))} to ${f(v(A, 'launch|med|with'))} with LA spread, popup, sweet and pull). Within each league the raw r of Contact with wOBA is ${f(lo('contact', 'raw'))} to ${f(hi('contact', 'raw'))} (six leagues, n 309–320 each) and Launch ${f(lo('launch', 'raw'))} to ${f(hi('launch', 'raw'))}.

**The value chain, engine against MLB** (r of the own stat with wOBA: raw / holding bat speed; MLB 2025, n ${M25.n}, Savant leaderboards, 250+ PA; slope in wOBA points per point of the stat; SD across hitters).

| Own stat | Engine r raw / bs | MLB 2025 r raw / bs | Engine slope | MLB slope | Engine SD | MLB SD |
|---|---|---|---|---|---|---|
${['zone_contact', 'whiff', 'k', 'sweet', 'popup', 'la_sd', 'pull', 'ev', 'bat_speed'].map(stRow).join('\n')}

MLB's zone contact with wOBA holding bat speed is ${f(v(M[2024].a, 'zone_contact|woba|bs'))} / ${f(v(M25, 'zone_contact|woba|bs'))} / ${f(v(M[2026].a, 'zone_contact|woba|bs'))} (2024 / 2025 / 2026, n ${nM(2024)} / ${nM(2025)} / ${nM(2026)}); the engine's ${f(v(A, 'zone_contact|woba|bs'))} is larger, so the engine pays for contact at least as well as MLB.

| Key number | MLB 2025 | Engine now | Note |
|---|---|---|---|
| zone contact p5 / p50 / p95 | ${obj.metrics.zone_contact.mlb25.p['5']} / ${obj.metrics.zone_contact.mlb25.p['50']} / ${obj.metrics.zone_contact.mlb25.p['95']} | ${obj.metrics.zone_contact.dist.p['5']} / ${obj.metrics.zone_contact.dist.p['50']} / ${obj.metrics.zone_contact.dist.p['95']} | matches (n ${M25.n} / ${A.n}) |
| popup % p5 / p50 / p95 | ${obj.metrics.popup.mlb25.p['5']} / ${obj.metrics.popup.mlb25.p['50']} / ${obj.metrics.popup.mlb25.p['95']} | ${obj.metrics.popup.dist.p['5']} / ${obj.metrics.popup.dist.p['50']} / ${obj.metrics.popup.dist.p['95']} | B1's miss; a level, SD ${sd(A, 'popup')} against ${sd(M25, 'popup')} |
| LA spread p5 / p50 / p95 | ${obj.metrics.la_sd.mlb25.p['5']} / ${obj.metrics.la_sd.mlb25.p['50']} / ${obj.metrics.la_sd.mlb25.p['95']} | ${obj.metrics.la_sd.dist.p['5']} / ${obj.metrics.la_sd.dist.p['50']} / ${obj.metrics.la_sd.dist.p['95']} | B1's miss; SD across hitters ${sd(A, 'la_sd')} against ${sd(M25, 'la_sd')} |
| pull % p5 / p50 / p95 | ${obj.metrics.pull.mlb25.p['5']} / ${obj.metrics.pull.mlb25.p['50']} / ${obj.metrics.pull.mlb25.p['95']} | ${obj.metrics.pull.dist.p['5']} / ${obj.metrics.pull.dist.p['50']} / ${obj.metrics.pull.dist.p['95']} | B1's miss: narrow; SD ${sd(A, 'pull')} against ${sd(M25, 'pull')} |
| r(zone contact, bat speed) | ${f(v(M25, 'zone_contact|bat_speed'))} (2024 ${f(v(M[2024].a, 'zone_contact|bat_speed'))}, 2026 ${f(v(M[2026].a, 'zone_contact|bat_speed'))}) | ${f(v(A, 'zone_contact|bat_speed'))} | links off ${f(v(C, 'zone_contact|bat_speed'))} |
| r(Contact, Raw Power), all hitters | — | ${f(gen['contact|rawPower'].v)} (n ${D.gen.n}) | links off ${f(cg['contact|rawPower'].v)} (n ${D.cfGen.n}) |

**How much of Launch's weak link the engine's misses explain.** Launch is not the weak rating: in wOBA points per +10 rating points it is ${f(v(A, 'launch|woba|beta'))} against Contact's ${f(v(A, 'contact|woba|beta'))}, Timing's ${f(v(A, 'timing|woba|beta'))}, Raw Power's ${f(v(A, 'rawPower|woba|beta'))}. By miss (n ${A.n}; MLB n ${M25.n}):
- **Popups (11.7 % against 6.8):** a level, not a link. Each popup point costs the engine ${f(v(A, 'popup|woba|slope'))} wOBA points against MLB's ${f(v(M25, 'popup|woba|slope'))}; the engine's popup SD is wider (${sd(A, 'popup')} against ${sd(M25, 'popup')}) and Launch drives it (partial r ${f(v(A, 'launch|popup|oth'))}). Explains none of the weakness (if anything the engine overpays for popups).
- **Pull (too narrow):** Launch → pull r ${f(v(A, 'launch|pull|oth'))}, but pull is worth ${f(v(A, 'pull|woba|slope'))} points a point in the engine and ${f(v(M25, 'pull|woba|slope'))} in MLB, r with wOBA ${f(v(A, 'pull|woba|raw'))} / ${f(v(M25, 'pull|woba|raw'))}: too small to move Launch's link in either.
- **LA spread (33° against 28°):** the level is irrelevant to r, but the *value* differs: with popup %, sweet-spot % and bat speed held, a degree of LA spread is worth ${f(v(A, 'mv|la_sd'))} wOBA points in the engine and ${f(v(M25, 'mv|la_sd'))} in MLB 2025 (interval ${f(M25.res['mv|la_sd'].ci[0])} to ${f(M25.res['mv|la_sd'].ci[1])}, n ${M25.n}); popup ${f(v(A, 'mv|popup'))} against ${f(v(M25, 'mv|popup'))}, sweet ${f(v(A, 'mv|sweet'))} against ${f(v(M25, 'mv|sweet'))}. Launch's chain (its slope on LA spread, popup and sweet × each stat's value) is ${f(chainEng)} wOBA points per +10 [${f(A.res['chain|launch|eng'].ci[0])}, ${f(A.res['chain|launch|eng'].ci[1])}] with the engine's values and ${f(chainMlb)} with MLB's. So **the misses explain about nothing of the engine's measured Launch link, but MLB's data say the real Launch is worth up to ${f(chainMlb / chainEng)}× more than the engine's** because MLB values LA spread beyond popups and sweet spots (home-run and barrel damage the engine's chain does not pay for); that is a value-chain item for Phase 2, resting on one MLB season.

**Where the weak link comes from.** *Physics* (the ratings barely move their own stats): **no**: partial r of Contact with zone contact ${f(v(A, 'contact|zone_contact|oth'))}, Launch with LA spread ${f(v(A, 'launch|la_sd|oth'))}. *Value chain* (own stats barely move runs): **no for Contact, partly for Launch**: the engine's zone contact is worth more than MLB's; MLB's own zone contact barely moves wOBA either (raw ${f(v(M25, 'zone_contact|woba|raw'))}); LA spread is underpaid (above). *Generation* (the Contact links): **yes, the main cause for Contact**: raw r −${f(Math.abs(v(A, 'contact|woba|raw')))} → +${f(v(C, 'contact|woba|raw'))} with the links off, and in the default league Contact's raw r with AVG is ${f(v(A, 'contact|avg|raw'))} (links off ${f(v(C, 'contact|avg|raw'))}). A second, smaller cause is physics of another rating: Raw Power moves zone contact by ${f(v(A, 'rawPower|zone_contact|oth'))} (links off the stat-level trade-off is ${f(v(C, 'zone_contact|bat_speed'))}, MLB-like, so the links make the engine's trade-off stronger than MLB's).

**What it changes in Phase 2.**
- **The generation's links, not Contact's physics, are what to revisit** (G-E2-CONTACT located in generation): \`GEN.hitLinks\` contact–rawPower −0.5, contact–recognition −0.4, contact–discipline −0.35; the stat-level target is zone contact × bat speed at MLB's ${f(v(M[2024].a, 'zone_contact|bat_speed'))} to ${f(v(M25, 'zone_contact|bat_speed'))} (the engine ${f(v(A, 'zone_contact|bat_speed'))}); with no links the engine is ${f(v(C, 'zone_contact|bat_speed'))}, inside MLB's range, so the physics alone already supplies MLB's trade-off. The owner decides whether the rating links stay (a design choice, Session 31).
- **Contact's physics and value need no change** for this complaint; do not recalibrate to raise Contact.
- **Launch:** keep LA spread / popup / sweet as its own stats; the open item is the value of LA spread (HR and barrel damage); G-SQ / B2 and the spec's Launch chain should take MLB's LA-spread value as a target (\`L1.launch.la_sd_value\` in the JSON).
- Targets in \`E2.json\`: zone contact × bat speed (MLB, 3 seasons), zone contact → wOBA holding bat speed (MLB, 3 seasons), LA spread's value.

**Claude's defaults (E2).**
- Engine data: 6 leagues from \`engine-cache --seasons=6 --seed=7\` (seeds 7–12, years 2027–2032), 250+ PA, ratings joined from \`players-YYYY.json\`; each league is a new set of players, so hitter-seasons are independent. n by league 309–320.
- Counterfactual: same seeds with \`B3.players.GEN.hitLinks = {}\` set in the sandbox (no core file changed; \`buildCounterfactual\` wraps \`loadCore\`); the players correspond one-to-one with the default leagues' (same random draws), only the links differ.
- wOBA from the cache's events with FanGraphs' recent weights (BB .689, HBP .72, 1B .884, 2B 1.261, 3B 1.601, HR 2.072) over AB + BB + SF + HBP; wRC+ not computed (linear in wOBA, so the same r); no park or run-value column in the engine cache. MLB: the leaderboard's own wOBA, K %, whiff, in-zone contact, sweet, popups, bat speed (battrack), LA spread from the 2025 pitch cache (B1's definition).
- Every interval is a percentile bootstrap, ${E.REPS} resamples of the whole hitter table at once (the same resample for every statistic), seed ${E.SEED}; the by-league intervals are Fisher's.
- The diagnostic gates' thresholds (0.5, 0.67, 0.10) were fixed before the run.
- MLB bat speed is the leaderboard's (competitive swings); the engine's is every swing's mean. Games alternate by game number parity for the split halves.

**Caveats.**
- The packet says the Contact–Raw Power link is −0.3; the code's is −0.5 since Session 31 (\`players.js\`'s comment: "from Session 10's −0.3 to −0.5 inside the set"); the realized r over all hitters is ${f(gen['contact|rawPower'].v)}, over 250+ PA hitters ${f(v(A, 'contact|rawPower|gen'))}. Neither the −0.3 nor the −0.5 is what a league shows.
- MLB's value numbers are one population per season (n ${nM(2024)} / ${nM(2025)} / ${nM(2026)}); MLB zone contact's raw r with wOBA has an interval across zero (${ci(M25, 'zone_contact|woba|raw')}). LA spread's MLB value rests on 2025 only (the leaderboard has no LA SD; the pitch cache for 2024 and 2026 was not downloaded).
- The "MLB-valued chain" carries only the engine's interval, not MLB's.
- wOBA is noisy (reliability ${rel('woba')}), so every r with it is capped near ${f(Math.sqrt(D.rel.woba.sb))}; partial r's "five held" remove other ratings' variance, which is why they exceed the raw ones even for ratings with no links.
- One 2025 MLB cache month set was used to compute LA spread (tables built on a 2025-only copy); nothing per player is committed.
- Size: \`E2.js\` about 330 lines and \`E2brief.js\` about 90 (mostly this text): past the packets' 300 lines, as B1.

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache   # the Release's leaderboards (bat_Y.csv, battrack_Y.csv) and pitches-2025-*; see runbook.md
MLB=~/b3-audit/mlb       # symlinks to those files plus a manifest.json limited to 2025; node tools/audit.js run tables --cache=$MLB
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=6 --seed=7 --out=$ECACHE
node tools/audit.js run E2 --cache=$ECACHE --mlb=$MLB --cf=~/b3-audit/cf   # builds the counterfactual cache when the folder has no manifest
node tools/audit.js check
\`\`\`
`;
}
module.exports = { text };
