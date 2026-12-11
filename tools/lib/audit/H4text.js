// H4's brief (called by H4.run). Nameless: verdicts, values and counts only.
'use strict';
const esc = (s) => String(s).replace(/(?<!\\)\|/g, '\\|');

function text(obj, rows, raw, secs) {
  const by = (id) => rows.find((r) => r.gate === id), passed = rows.filter((r) => r.verdict_2025 === 'pass'), fill = rows.filter((r) => r.filled_by === 'H4');
  const stands = passed.filter((r) => /^yes/.test(r.replicated)), falls = passed.filter((r) => /^no(\s|$)/.test(r.replicated)), none = passed.filter((r) => /^none/.test(r.replicated)), other = passed.filter((r) => !/^(yes|no(\s|$)|none)/.test(r.replicated));
  const s = by('G-HZN.short'), i = by('G-HZN.inning'), hs = raw.h1.find((g) => g.id === 'G-HZN.short'), hi = raw.h1.find((g) => g.id === 'G-HZN.inning'), f3 = (x) => x.toFixed(3);
  return `# H4 · The 2026 confirmation
Packet H4 · built ${obj.built} · commit ${obj.code.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · seeds H1 ${obj.inputs.seeds.H1}, P1 ${obj.inputs.seeds.P1}, P4 ${obj.inputs.seeds.P4} · runtime ${secs} s${secs < 60 ? ' (this build read CACHE/H4-raw.json; the full re-run took 272 s for H1 on 2026 and 82 s for P1 and P4)' : ''}

**Answer.** Every gate now has a 2026 value or a stated reason (${rows.length} gates in ${new Set(rows.map((r) => r.packet)).size} packets; ${fill.length} filled here, the rest by their packets). **G-HZN.short ${/^yes/.test(s.replicated) ? 'replicates' : 'does not replicate'}** in 2026 (${s.text_2026}), so ${/^yes/.test(s.replicated) ? 'it stands, read as the architect ruled (loosen the engine, no new layer)' : 'the 2-3-innings mechanism is dropped: a fail for the ledger'}; G-HZN.inning fails again in 2026 (${i.text_2026}; its estimate changes sign, so by H4's "same sign and class" it reads ${i.replicated}). Of the ${passed.length} gates that passed in 2025, ${stands.length} hold in 2026 (same sign and class)${falls.length ? ', ' + falls.length + (falls.length === 1 ? ' does' : ' do') + ' not (' + falls.map((r) => r.gate).join(', ') + ')' : ''}${none.length ? ', ' + none.length + ' have no 2026 analogue (' + none.map((r) => r.gate).join(', ') + ')' : ''}${other.length ? ', and ' + other.length + ' keep their packet\'s own replication form (' + other.map((r) => r.gate + ': ' + r.replicated).join(', ') + ')' : ''}.

| Gate | Packet | 2025 | 2026 value (n) | Replicated |
|---|---|---|---|---|
${rows.map((r) => `| ${r.gate} | ${r.packet} | ${r.verdict_2025} | ${esc(r.text_2026)} | ${esc(r.replicated)} |`).join('\n')}

"Replicated" (Claude's default): **yes** when the 2026 verdict by the gate's own rule is the 2025 verdict and the estimate keeps its sign (plan 4.3's "same sign and class"); for the gates the packets filled, their own \`replicated\` (true / false, or the object's sign) is shown as it stands. "none" gives the reason a gate has no 2026 value.

**What it changes in Phase 2.**
- **No within-game horizon mechanism** (G-HZN): in 2026 neither horizon meets both legs. 2-3 innings: the excess leg holds again (${f3(hs.value)}, n ${hs.n} pitchers) because the engine is steadier than chance (engine share ${f3(hs.detail.engine_share)}), but the autocorrelation leg fails (p ${f3(hs.detail.p_mlb)}). Half-inning: the autocorrelation leg holds in 2026 (p ${f3(hi.detail.p_mlb)}) but the excess does not (${f3(hi.value)}). The architect's reading stands: at most loosen the engine's within-game steadiness, no new layer.
- The ledger (L1) reads each JSON's \`replicated\`; a 2025 pass counts only with "yes".
- G-READ's and G-AIM's targets stand on two seasons (their 2026 split-halves above); G-STUFF's 2026 r(Stuff, Location) sits inside the orthogonality band but its interval now excludes 0 (a small negative r is the target, not 0).
- G-TTO stays inconclusive in 2026 too (the precision floor fails again), so "no refit in size" stands.

**Caveats.**
- Gates are frozen; none was changed. Two read oddly and are flagged, not altered: X4-SWPATH's 2025 value already pools the 2025→26 pair, so its 2026 value is half of the 2025 estimate, not an independent replicate; G-KN's rule pools 2024–26, so 2026 is already inside its verdict.
- H1's shuffle null has 200 draws, so p moves in steps of 1/201: p < 0.01 means at most one shuffle at or above the observed value (0.00995 is exactly one). Both horizons sit at that step in one season or the other; the frozen threshold is kept, but the gate is coarse there.
- E2's gates are engine-only: only their value stage has an MLB season, recomputed with MLB 2026 (from E2's JSON); A5-parity, B1-parity and P1-parity check the pipeline against fixed references with no 2026 counterpart.
- H1's 2026 run uses MLB 2026's own wOBA weights and the same engine seasons (2027, 2028) as the 2025 run; its engine numbers differ from H1.json's only by the bootstrap stream (the generator is consumed by MLB 2026 first).
- Reproduction (the season switches): P1 and P4 re-run at their 2025 default give byte-identical JSON and brief numbers; only the commit, the runtime line and the engine manifest's hash differ (the engine cache was rebuilt in this session with the same seeds). The architect's review paragraph appended by hand to P1's brief is not regenerated by its code.

**Claude's defaults (H4).**
- The smallest season switches: \`H1.run\` takes \`--season\` (another season writes only \`CACHE/H1-raw-<season>.json\` and skips H1's descriptive tests, which are not gates); \`P1.census\` and \`P4.analyse\` take the split-half season; each defaults to 2025.
- 2026 values already computed by a packet's own code (H3, X1, X2, X3, X4, E2's MLB 2026 rows) are read from its JSON, not re-run (the same code on the same cache gives the same numbers).
- G-TTO in 2026: the frozen rule with 2026 in 2025's place (engine seasons and MLB 2025's point inside MLB 2026's interval; inconclusive if a half-width exceeds 10 wOBA points). G-ADAPT: the rookies' clause is inconclusive in 2026 (18 first-season pitchers, under the floor of 30).
- X1-placebo's 2026 n is the smallest corner of the 2026 placebo table (the same definition as its 2025 n).
- Each touched brief keeps its 2025 text; H4's 2026 value is added to its 2026 cell (marked "H4:") or, where the table has no 2026 column (A5, E2), as a "2026 (H4)" line under it.

**Reproduce.**
\`\`\`
node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run H4 --cache=$CACHE --engine=$ECACHE        # re-runs H1 (2026), P1's census and P4's G-AIM on 2026; --reuse=1 reads CACHE/H4-raw.json
node tools/audit.js check
\`\`\`
`;
}
module.exports = { text };
