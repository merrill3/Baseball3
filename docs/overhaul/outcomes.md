# Packet outcomes (the routine's T4; owner's choice, Dec 19, 2026, `state.md` 333)

One row per packet. **Cause classes:** pass; **real miss** (the engine can't do what MLB does: a good outcome, with what it taught); **spec error** (the architect's rule or inputs were wrong); **known limit** (a limit an earlier report had already shown); **noise** (a seed-sized miss or pass); **process** (a process rule misfired); **measure** (a measuring packet: ships nothing by design). "Should have caught" names the routine step that would have stopped a wasted failure. Read at each hand-off for both drifts: wasted failures, and over-correction (charter 5.12).

| Packet | Report | Kind | Outcome | Cause class | What it taught | Should have caught | Architect's prediction | Owner's prediction |
|---|---|---|---|---|---|---|---|---|
| r1 | 290 | measure | targets for r2, r3 | measure | errors 2.3× MLB's ROE; WP/PB location grid; blocking league-wide | — | — | — |
| k4b | 287 | measure | a lever set | measure | the engine's spread is narrow for named reasons | — | — | — |
| j3f | 292 | measure | no lever closes Lift | measure | the Lift slope's gap is mostly walks | — | — | — |
| j3g | 305 | measure | slope split | measure | MLB's Lift slope is walks; in-play ≈ 0 | — | — | — |
| j3b | 302 | ship | nothing shipped | real miss + spec error | opposite-field HR from deep contact (real); ledger list against the K gate (spec); doubles not gated (spec) | plan review item 3; R6 | — | — |
| r2 | 300 | ship | nothing shipped | spec error + real miss | total-errors bar belonged to r2 + r3; ledger rollups; earned share (real) | plan review items 1, 3 | — | — |
| k4c | 301 | ship | nothing shipped | spec error (input) | linked offsets, not sampling noise (307's guess) | R3 | — | — |
| r3 | 304 | ship | nothing shipped | real miss | the earned-run rule's gap (found by r4) | — | — | — |
| k4d | 310 | ship | nothing shipped | spec error + known limit | the zone definition; the behind cell cap | plan review item 2 | — | fails on walks (right) |
| r4 | 314 | measure | branch 1 | measure | the scoring rule misses carried-forward help | — | — | branch 2 (wrong; reasoning sound) |
| k4e | 315 | ship | stopped at its stop | known limit | k4d's cap, made worse by MLB's spread | reach check; R2 | — | — |
| j3b2 | 316 | ship | nothing shipped | real miss (+ process) | bloops and triples pull one lever apart; the noise check absorbed a level | R6; R4 | — | — |
| k4m | 320 | measure | branch 1 | measure | MLB's type gaps shrink 46–48 % when behind | — | — | yes, closer (right) |
| k4f | 326 | ship | stopped at its stop | known limit | the zone model can't reach MLB's behind zone % with MLB's spreads; k4 closed | R2 | — | — |
| j3t | 324 | measure | a lever set | measure | the engine's fielders reach MLB's triples 1.6 s sooner (66 % the ball, 25 % the runner, 9 % the throw); MLB's triples are park- and right-line-heavy | — | — | runners not trying for third (partly: the lever that works is the send, but the cause is mostly the ball) |
| r5 | 321 | ship | nothing shipped | spec error (the answer key's reading) + known limit (total errors short of MLB's since r2: the unbuilt errors; the independent review corrected "noise") | the earned-run rule fixed and tested; the key's primary reading on the batter's-error play is against 9.16's text | R1 (a second reader on the key) | earned share likely still above its cap (right) | — |
| b1 | 327 | measure | no lever set | measure (+ spec error) | the busiest reliever matches MLB (88 against 89); the owner's 60–80 target (proposal row 59, marked Keep) sat below MLB's own numbers; ranks 6–8 are MLB's part-season arms (27.4 relievers a team-season against the engine's 15.5) | plan review item 1 (the target's source) | — | — |
| k2 (2nd) | 330 | ship | nothing shipped | known limit + spec error | the engine's unmatched pairs are 42 % of second pitches against MLB's 21 % (k4's closed pairing gap), so the centred penalty lifts every other stratum and the matched side overshoots with no boost; Game Calling 0.009 ± 0.007 a +10; the per-pitch side stream costs +29 % time | reach check (the architect's arithmetic ignored the strata's coupling); R1 (not run: dispatched before the routine) | chase gradients land (wrong); GC 0.01–0.02 (right) | — |
| r6 | 337 | ship | **shipped** (r2 + r3 + r5 + r6) | pass | the errors and the earned-run rule on MLB's; the second reader caught five gaps before dispatch | — | passes; earned .918–.924; errors 0.43 (right) | — |
| j3b3 | 340 | ship | passes all but the ledger clause; shipped by the owner's choice | spec error (the clause was impossible from the start) | runs 4.50 on fresh seeds; triples on MLB's count but the wrong zone | plan review item 3 (the clause against its starting point) | about even odds (passed but for the architect's clause) | — |
| b2 | 350 | measure | the cause and a prototype | measure | the engine's innings leaders are long men entering behind by construction (`pickReliever`'s else-branch, 67 % of entries); a leverage-ordered entry brings the role pattern to MLB's with the starters held, but spreads innings (busiest 78 against 84–96) | — (the second reader fixed the sweep before dispatch) | the long man by the else-branch (right after R1's correction); top arms' leverage 1.5–2× (half right: 1.27 against 0.93) | — |
