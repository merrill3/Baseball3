// Packet P2's brief (plan section 8.2's template), from the JSON that P2brief.js builds. Nameless.
'use strict';
const f2 = (x) => (Number.isFinite(x) ? x.toFixed(2) : '—');
const f1 = (x) => (Number.isFinite(x) ? x.toFixed(1) : '—');
const ci = (c) => (c ? '[' + c.map(f2).join(', ') + ']' : '');
const med = (a) => { const s = a.slice().sort((x, y) => x - y), m = s.length >> 1; return s.length ? (s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2) : NaN; };
const TN = { FF: 'four-seam', SI: 'sinker', FC: 'cutter', SL: 'slider', ST: 'sweeper', CU: 'curve', CH: 'changeup', FS: 'splitter' };

function brief(o, X, obj) {
  const T = Object.fromEntries(obj.tables.map((t) => [t.id, t])), G = obj.gates[0], P = T.gmov_primary, V = T.gmov_variants.rows, M = obj.metrics;
  const mv = T.resid_move_2025, ld = T.cross_loadings_2025.rows, sp = T.spin_one_factor_2025, rsp = T.resid_spin_2025;
  // Post-hoc, descriptive: cross-type pairs of the residual matrix by direction (vertical with vertical, horizontal with horizontal, mixed).
  const dir = { vv: [], hh: [], vh: [] }, nd = { vv: [], hh: [], vh: [] };
  mv.rows.forEach((a, i) => mv.rows.forEach((b, j) => { if (j <= i || a[0] + a[1] === b[0] + b[1] || mv.values[i][j] === null) return; const k = a[3] === b[3] ? a[3] + b[3] : 'vh'; dir[k].push(Math.abs(mv.values[i][j])); nd[k].push(mv.n[i][j]); }));
  const L = (v, g) => { const r = ld.find((x) => x.v === v); return r && r[g] ? f2(r[g].r) + ', n ' + r[g].n : '—'; };
  const nv = Object.keys(V).filter((k) => V[k].structure !== P.structure);
  const relRow = (t) => ['v', 'h', 's'].map((c) => { const m = M['resid_' + t + '_' + c], a = m.rel, b = m.rel_p1;
    return `| ${t} ${c === 'v' ? 'vertical' : c === 'h' ? 'arm-side' : 'spin'} | ${f2(m.dist && m.dist.r2)}; ${f2(m.dist && m.dist.sd)} (n ${m.dist ? m.dist.n : 0}) | ${a.half ? f2(a.half.r) + ' (' + a.half.n + ')' : '—'} | ${a.y2y.map((x) => f2(x.r) + ' (' + x.n + ')').join(' / ') || '—'} | ${a.skill} | ${b.y2y.map((x) => f2(x.r) + ' (' + x.n + ')').join(' / ') || '—'} | ${b.skill} |`; }).join('\n');
  const pairT = Object.entries(P.groups).map(([g, x]) => x.pairs.map((p) => `| ${g} | ${p.a} × ${p.b} | ${f2(p.r)} | ${p.n} |`).join('\n')).join('\n');
  const varT = Object.entries(V).map(([k, v]) => `| ${v.what} | ${f2(v.med)} ${ci(v.med_ci)} | ${f2(v.share)} ${ci(v.share_ci)} | ${v.npairs} | ${v.n} | ${v.structure} |`).join('\n');
  const AS = T.active_spin.rows, asT = Object.entries(AS).map(([t, a]) => { const d = a.dist['2025']; return `| ${t} | ${d ? f1(d.p[5]) + ' / ' + f1(d.p[50]) + ' / ' + f1(d.p[95]) + ' (n ' + d.n + ')' : '—'} | ${a.y2y.map((x) => f2(x.r) + ' (' + x.n + ')').join(' / ')} |`; }).join('\n');
  const C = T.counts.rows['2025'];
  return `# P2 · Movement structure (Ride / Break / Gyro)
Packet P2 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · seed ${obj.inputs.seed} · runtime ${Math.round(X.ms / 1000)} s

**Answer.** **G-MOV: structure B.** In 2025 the median cross-type |r| inside Part 2's groups is ${f2(P.med)} ${ci(P.med_ci)} (${P.npairs} pairs) and one factor per group explains ${f2(P.share)} ${ci(P.share_ci)} of the per-pitch residual variance; both fall just under 0.30 and both intervals contain it. The share is borderline (it reaches 0.30–0.34 in 2024, 2026, P1's population and with sweepers), but the median stays under 0.30 in every season and population (0.24–0.28), so B rests on it; only two pre-set variants give A: same-kind pairs only (${f2(V.same_component.med)}) and raw means with no league model (${f2(V.raw.med)}, inflated by arm angle). What is clearly pitcher-level is **spin rate** (one factor explains ${f2(sp.resid.share)} of the per-type spin residuals; cross-type median |r| ${f2(rsp.cross_med_abs)}). Movement is pitcher-level only weakly, and by **direction** rather than by Part 2's groups: glove-side with glove-side, drop with drop, run with run, and the four-seam's ride with the sinker's and cutter's vertical break (cross-type same-direction median |r| ${f2(med(dir.vv))} vertical, ${f2(med(dir.hh))} horizontal, against ${f2(med(dir.vh))} for mixed). Every per-pitch residual is a stable trait (split-half 0.97–1.00, year to year 0.73–0.96), so Mastery is real; only FF, SI and SL reach P1's n floor of 150 pairs, which does not affect G-MOV (it uses no year-to-year pairs).

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-MOV | ${G.rule} | median \\|r\\| ${f2(P.med)} ${ci(P.med_ci)}; share ${f2(P.share)} ${ci(P.share_ci)} (n ${P.n} pitcher-seasons, ${P.npairs} pairs) | median ${f2(V.y2026.med)}; share ${f2(V.y2026.share)} → ${V.y2026.structure} (n ${V.y2026.n}; 2024: ${f2(V.y2024.med)}; ${f2(V.y2024.share)} → ${V.y2024.structure}) | fail (structure B) |

| Key number (2025) | MLB | Engine now | Note |
|---|---|---|---|
| G-MOV median cross-type \\|r\\| in Part 2's groups | ${f2(P.med)} (${P.npairs} pairs) | — | Break ${f2(P.groups.Break.med)} (${P.groups.Break.pairs.length} pairs), Gyro ${f2(P.groups.Gyro.med)} (${P.groups.Gyro.pairs.length}) |
| one-factor share of per-pitch residual variance | ${f2(P.share)} | — | Break ${f2(P.groups.Break.share)}, Gyro ${f2(P.groups.Gyro.share)} |
| same direction, cross-type (post hoc, descriptive) | vertical ${f2(med(dir.vv))} (${dir.vv.length} pairs); horizontal ${f2(med(dir.hh))} (${dir.hh.length}) | — | mixed vertical × horizontal ${f2(med(dir.vh))} (${dir.vh.length} pairs); pairs with n ≥ 30, n ${Math.min(...nd.vv, ...nd.hh)}–${Math.max(...nd.vv, ...nd.hh)} |
| spin-rate residual, one factor across types | ${f2(sp.resid.share)} | — | raw spin ${f2(sp.raw.share)}; changeup and splitter load least (${f2(sp.resid.loadings[6].l)}, ${f2(sp.resid.loadings[7].l)}) |
| eigenvalues, movement residuals (${mv.eigen_vars} variables with every pair n ≥ 30: FF, SI, SL, CU) | ${mv.eigen.slice(0, 4).map(f2).join(', ')} … | — | first ${f2(mv.eigen[0] / mv.eigen_vars)} of the variance, first two ${f2((mv.eigen[0] + mv.eigen[1]) / mv.eigen_vars)} |
| eigenvalues, spin residuals (${rsp.eigen_vars} variables: FF, SI, SL, CU) | ${rsp.eigen.map(f2).join(', ')} | — | cross-type median \\|r\\| ${f2(rsp.cross_med_abs)} over ${rsp.cross_pairs} pairs |

The engine cache has no break, spin or arm-angle columns, so there is no engine column (as in P1).

**G-MOV's pairs** (2025; oriented so + = more of the group's movement; n = pitchers with 100+ pitches of both types; pairs with n < 30 left out: no changeup × splitter pair reaches 30).

| Group | Pair | r | n |
|---|---|---|---|
${pairT}

**Pre-set variants** (fixed in the first commit, before any run; the verdict counts as robust only if all agree).

| Variant | Median \\|r\\| [95%] | Share [95%] | Pairs | n | Structure |
|---|---|---|---|---|---|
| primary (2025, 100+ pitches of the type) | ${f2(P.med)} ${ci(P.med_ci)} | ${f2(P.share)} ${ci(P.share_ci)} | ${P.npairs} | ${P.n} | ${P.structure} |
${varT}

**Is it robust to P1's n problem?** Yes on that count, no on another. G-MOV correlates residuals across types *within* 2025; it doesn't use year-to-year pairs, so P1's floor (150 pairs) doesn't bind it, and the residuals are precise (split-half 0.97–1.00), so noise moves its r by under 3 % (disattenuated median about ${f2(P.med / 0.985)}). Restricting to P1's population (250+ batters faced, n ${V.p1_pop.n}) gives ${f2(V.p1_pop.med)} / ${f2(V.p1_pop.share)}, still B. What makes it close is the margin, not n: the share criterion is a coin toss (it passes in 2024, 2026, P1's population and with sweepers, and fails only in the primary at ${f2(P.share)}), while the median criterion fails everywhere except the two A variants; counting only same-kind pairs (Part 2's intent read narrowly) passes both. Some pairs are thin (splitter pairs n 36; cutter pairs 57–68), and the intervals of both statistics straddle 0.30. Pre-set robustness (every variant agrees) is not met.

**Mastery's reliability** (each residual, per pitcher-season with 100+ pitches of the type; split-half = 2025, games alternated by date, Spearman–Brown; y2y = 2024→25 / 2025→26 with each season's own model; verdict = P1's three states; 95 % intervals in the JSON). The model's R² and the residual SD (in inches, or rpm for spin) are the size of what Mastery must carry.

| Residual | Model R²; residual SD (n) | SB (n) | y2y (n) | Skill | P1 pop.: y2y (n) | Skill |
|---|---|---|---|---|---|---|
${['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].map(relRow).join('\n')}

**Can one pitch have more than one kind of movement? (the owner's question)** Yes. Each row below is one pitch's residual against the pitcher's Ride (four-seam ride residual), Break and Gyro scores (built from the pitcher's *other* types only, so a pitch never correlates with itself) and spin capacity (other types' spin residuals); n = pitchers. Signs: a residual's v is + for more rise and h is + for more arm-side; the Break and Gyro scores are + for more glove-side, drop or run, so a sweeper's -0.41 with Break means more sweep. A cutter's vertical residual follows the pitcher's Ride (r ${L('FC.v', 'Ride')}) while its horizontal residual follows Break (${L('FC.h', 'Break')}) and spin capacity (${L('FC.h', 'Spin')}). A sweeper's sweep follows Break (${L('ST.h', 'Break')}) while its vertical residual follows Gyro (${L('ST.v', 'Gyro')}). A sinker's vertical residual follows Ride (${L('SI.v', 'Ride')}) and its run follows Gyro (${L('SI.h', 'Gyro')}); a splitter's drop follows both Ride (${L('FS.v', 'Ride')}) and Gyro (${L('FS.v', 'Gyro')}, n small). So one pitch's shape mixes two or three pitcher-level directions, which fits structure B's "each pitch's shape coordinates" better than one sub-rating per pitch. The loadings are moderate (0.2–0.55): most of each pitch's residual is its own.

| Residual (2025) | Ride | Break | Gyro | Spin |
|---|---|---|---|---|
${ld.map((r) => `| ${r.v} | ${L(r.v, 'Ride')} | ${L(r.v, 'Break')} | ${L(r.v, 'Gyro')} | ${L(r.v, 'Spin')} |`).join('\n')}

**Active spin by type** (Savant's leaderboard, its own minimum; % of spin that makes movement; y2y over pitchers listed in both seasons, 2024→25 / 2025→26).

| Type | 2025 p5 / p50 / p95 (n) | y2y (n) |
|---|---|---|
${asT}

**What it changes in Phase 2.**
- **Structure B by the frozen rule:** a pitcher-level **spin capacity** (spin rate's cross-type factor is strong: ${f2(sp.resid.share)} of the residual variance), with Ride / Break / Gyro as each pitch's shape coordinates and per-pitch Mastery carrying the rest. The architect may prefer to read it as "B, borderline" and say so in the spec: the margin is small, and the same-kind variant passes.
- **If the spec wants pitcher-level movement beyond spin,** the data point to direction, not Part 2's groups: a vertical tendency (four-seam ride with sinker, cutter and splitter vertical break; sinker, changeup and splitter drop together) and a horizontal one (glove-side across slider, curve, cutter; run across sinker and changeup). It is weak (same-direction cross-type median |r| ${f2(med(dir.vv))} and ${f2(med(dir.hh))}, so it would not pass G-MOV's 0.30 either) and post hoc, so it needs H4's 2026 check before it carries weight. Drop with run is weak (|r| 0.07–0.24), and a curve's drop with glove-side break is near zero (0.06).
- **Mastery's size:** per-pitch residual SD of about 1.6–3.6 in of break after the league model (targets \`L1.mastery.*\`), and every residual repeats year to year (0.73–0.96): Mastery is a real, stable per-pitch trait, not noise.
- **Generation:** the league models (speed, arm angle and its square, extension → break and spin, per type; \`relations\` in the JSON) are the expected movement for a slot; arm angle carries most of the four-seam's and sinker's break (R² 0.41–0.65) and little of the sliders' or sweepers' (0.05–0.16).

**Claude's defaults (P2).**
- **Unit:** every pitcher-season with 100+ pitches of the type (plan 4.1's per-type filter), relievers included: movement is near-physics, so the 250+ batters-faced floor only cuts n. P1's population is a variant. Halves alternate games by date (50+ pitches a half).
- **Types:** FF, SI, FC, SL, ST, CU, CH, FS; knuckle curves (KC) counted as curves; slurves (about 3,500 a season), knuckleballs, forkballs, screwballs and eephus pitches left out.
- **League model:** per type and season, ordinary least squares over pitcher-seasons (unweighted) of induced vertical break, arm-side break (the cache's, hand-normalized) and spin rate on the type's mean speed, arm angle, (arm angle − 35)² and extension. Each season has its own fit (so a league-wide drift stays out of the residual).
- **G-MOV's details** (the packet leaves them open; set in commit a3b6295 before the first run): pairs pooled over Break and Gyro (Ride has no cross-type pair); every cross-type pair of variables, drop with run included; a pair needs n ≥ 30; "explain" = a one-factor model per group fitted by least squares to the group's cross-type cells only (within-type cells such as curve drop × curve glove-side are excluded: they are one pitch's axis, not a pitcher-level factor), share = the mean squared loading over the ten Break and Gyro variables; Ride is left out of the share (with one variable its "factor" is the pitch itself, 100 % by definition). Signs orient each variable (+ = more glove-side, drop or run); |r| and the share don't depend on them.
- **Robust** was defined in advance as "every variant gives the same structure"; it is not met (2 of 6 give A). The raw variant (no league model) was meant to show what the model removes: arm angle moves every pitch together, so raw correlations are higher and its A is expected; the same-kind variant is the substantive one.
- **The owner's question** is answered from per-type residual correlations with leave-own-type-out scores (sweepers added to Break there); the "by direction" summary was done after seeing the gate's pairs, so it is labelled descriptive.
- **Active spin** comes from Savant's leaderboard as downloaded (its own minimum pitches); not recomputed from the cache (spin axis alone can't give it without the movement-based model Savant uses).
- Seed 20261212, 1,000 bootstrap resamples over pitchers.

**Caveats.**
- Thin pairs: the splitter is thrown 100+ times by only ${C.FS.all} pitchers in 2025 (${C.FS.p1} with 250+ batters faced); no changeup × splitter pair reaches n 30, so the Gyro group has 8 of its 12 pairs. The gate's cutter pairs are n 57–68.
- Per-type reliability by P1's three states: only FF, SI and SL pass (n ≥ 150 pairs in both years, all pitchers); the rest are inconclusive on n alone (their values pass easily); the splitter fails in P1's population only because fewer than 30 pitchers qualify in both years.
- The residual removes speed, arm angle and extension only; release height, side and spin axis are not in the model (axis *is* the movement, so putting it in would remove what is measured). Arm angle is Savant's per-pitch estimate.
- Spin's model barely explains spin (R² 0.02–0.34), so spin residuals ≈ raw spin.
- Types are Savant's labels; a pitcher's "slider" and another's "sweeper" can be similar pitches, which can lower cross-type r a little.
- Size: P2.js 255 lines, the JSON builder (P2brief.js, 74) and this brief's writer (P2text.js, 108) (as P1, past the 300 by the writer). Runtime about ${Math.round(X.ms / 1000)} s.

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache" (activespin_YYYY.csv comes with it); verify the hashes there
node tools/audit.js run P2 --cache=$CACHE
node tools/audit.js check
\`\`\`
`;
}
module.exports = { brief };
