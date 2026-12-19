# R1 second reader on packet R2.3r6 (`phase2-r23.md` 6.3 item 1p; `state.md` 336)

Read: 6.3 item 1p, section 2 (packets' rules and gates), charter 5, `state.md` 290, 300, 304, 314, 321, 335, 336. Nothing run; numbers are from those reports.

**Verdict: the gates can all pass, and no target is out of reach. The packet has five gaps. Two of them (3b, 3c) can fail it or fail `test.js` for a reason the rule doesn't foresee.**

## 1. Can every gate pass at once?
Yes, on paper. From r5's before (321: earned share .9298/.9264/.9319 pitcher-level; total errors .391/.405/.414, mean .403):
- The strict reading takes about 0.007 off the share (321: .920–.925 under the key's strictROE). Team-level adds about −0.001 (66 relief-clause runs over 65,330). CI and steal-throw add about 0.01 unearned runs of 4.45, about −0.002. Expected .918–.923, inside .9035–.9265, as 336 predicts.
- Total errors: .403 + 0.019 + 0.014 = .436 (floor .406, cap .474, MLB .439).
- Runs: the two new events add about +0.015, so 4.49 on r5's mean 4.478 (cap 4.6225).

Pulls and tensions:
- **(a) The earned share cap is the thin gate.** Seed 12's strict value is .9254 against a cap of .9265, on the key's count. The seed-to-seed SD is about .003 (321). With an expected mean near .921 each seed passes about 95 % of the time, so about 85 % for three seeds. R5 repeats that on 16–18, so the whole packet passes about 3 times in 4 on the earned share alone. No lever moves the share (it is a result, not a fitted part). That is acceptable, but the packet should say so.
- **(b) Runs and HR gate on different definitions in the same packet.** Section 2 gates HR at 1.07–1.21 and runs at 4.3–4.6 per seed. Item 1p gates HR as drift against a before and runs on "r3's corrected table" (4.2775–4.6225), which is wider than section 2. r5's seeds 10–12 had HR 1.185/1.217/1.238, so seed 12 already fails section 2's HR. Charter 323 says seeds 4–9 run hot (runs 4.63, HR 1.236). Runs have **no before on seeds 13–15 and no drift reading.** If those seeds run hot, runs fail with no lever to bring them down, and the fourth build is spent (R2). Fix: run the before on seeds 13–15 and read runs as drift too (charter 5.6, "level, not noise").
- **(c) The levers are fitted on seeds 13–14 and judged on 13–15.** Two of the three seeds are in-sample for CI and steal-throw. The bands are loose (about ±50 %), so this is harmless, but R5 is the real test.
- **(d) Time:** seasontest ran 78.7–80.0 s against 90 s (321), 11 % headroom on a loaded machine, and the packet adds two draws per play. Low risk, but it is a gate.

## 2. Targets against levers, and limits already hit
- CI 0.019 comes from B-Ref's XI column (290: .021/.018/.017). That is measured and in reach.
- **Steal-throw 0.014 is not measured.** 290 row "a runner 2+ bases on a steal-type pitch" is inferred from runner bases between pitches. 290's own S-default and caveat (line 119) say a steal and a wild pitch cannot be told apart. r3 then fitted WP to B-Ref's real total (0.296), so some of that 0.011–0.018 is already in WP, and the engine's WP gate is 0.2663–0.3238. The lever is in reach because the band is wide (0.006–0.022). The "target" is a ceiling, not a fit point (see 5).
- No earlier limit is repeated. r5's total-errors miss (floor .406) is closed by the +0.033, but only with margin 0.03 on seed 10 (.391 + .033 = .424).

## 3. Gated or visible numbers the changes move that the rule doesn't name
- **(a) Steal success %, SB and CS counts (`league.steals`).** The engine's CS rate was calibrated to MLB's SB %, which already contains MLB's throw errors. A throw error on a throw that would have been an out turns CS into SB. Applied to every throw, it adds about 1 pp to SB % (0.014 over about 1 attempt a team-game). Applied only to safe throws, it adds no new safe runners. The packet doesn't say which, and nothing gates it. `league.steals` is only a drift line (321).
- **(b) PA, AB and rate denominators.** CI is a PA with no AB. The code must not take the ROE branch, which adds an AB. K %, BB % and HR per PA move by about 0.05 % of PAs. Negligible, but it is a new branch in `game.js`, the box and the stats.
- **(c) Tests that flip.** The packet names only `game.test.js` inning 2 (back to 0). `earned.test.js` (r5's 14 planted half-innings) has at least two cases built on the old reading: "B: … the batter is the out; the runners keep their moves" (`want [1,0]`) and the batting-again case. The strict reading flips B. Per the test-integrity rule those need the "Tests changed" heading, or `test.js` cannot say all pass. `box.test.js`, `boxtext.test.js` and `ball.test.js` also have to take the CI and steal-error lines.
- **(d) The ledger gets two new play classes** (CI, steal error). The drift guard compares to a base with neither. "The ledger as r3's" should say they are exempt.
- **(e) Catcher E, fielding % and any catcher ladder row** change. Save format: the packet says there is none, but an XI stat needs a stats key if the season file stores one (check `save`).

## 4. Definition mismatches
- **The earned share is gated on a count the engine doesn't produce.** The engine's flags (box ER by pitcher) keep the relief clause (335 ruling 2). The gate reads key v2's *team-level* count. "Key v2 disagrees under 0.2 %" checks the pitcher-level count. The team-level count the gate uses is checked against nothing. The size is about 0.001 of share (66 of 65,330 runs), so no verdict changes, but the shown ER (the sum of pitchers) and the gated number differ. Whether B-Ref's published team ER is a team-level count or the sum of pitchers' ER is a claim about B-Ref; 314 reads B-Ref's R − ER, and the packet doesn't say which.
- **Total errors' parts.** MLB 0.439 is 0.212 ROE + 0.221 other (290). Those 0.221 hold XI .019, steal throws .014 and pickoff errors (about .03 in the engine), so the engine's other errors .153 + .03 + .033 = .216 against .221 are consistent. But 290 (line 103) fitted advance-only (.15) to reach "0.42–0.45" *without* XI and steal ("optional extras"). So the 0.033 is added on top of a budget that may already include it. The sum lands .436, so it passes. It doesn't fail by double count, and the gate band would hide one.
- **The yield, 0.841.** 314 says (R − ER) ÷ E holds PB, CI and the placed runner too, so "per error" isn't like for like. It is reported only, not gated, so fine. After the changes: unearned about .316 + .031 + .01 = .357 over .436 errors = .82, near MLB's .36–.38 over .44 (314 table).
- **CI under 9.16.** The packet says "an error on the catcher". For the reconstruction it never says whether CI is an out (an error, so the batter is out and forced runners hold) or an award with no out. The key v2 and the engine must agree, or the 0.2 % gate fails on one rule edge. State it (9.16(a) lists "interference or obstruction" beside "fielding error").

## 5. Hypothesis used as an input (R3)
- **The steal-throw target** (3: inferred; 290 line 119). Label it a ceiling.
- **"The unbuilt errors are what total errors lacks (about .03)"** (321, 336): the gap is .036 against .033 built; plausible, but a hypothesis until measured. The packet's band, not a fit point, holds it.
- **"Each run they cause is unearned"** (336 item 3): true for the extra base, not for runs the runner would have scored anyway.
- **Key v2's strict count equals what the engine's rule will give** (321 measured the key's strictROE, not an engine rule built that way). The 0.2 % gate checks it after the build; it is not a given.

## 6. The strict reading of 9.16 (packet item (i))
- **"Runners … hold their bases" is the flat version of 335's rule** ("they don't keep the moves the error play gave them unless errorless play forces them"). With the batter out, nothing forces any runner, so "hold" and 335 agree here. But 9.16(a) gives the pitcher the benefit of the doubt only where errorless play is in doubt; a runner on third with fewer than two outs on a fly ball, or the like, could be an automatic score in errorless play. Written as "always hold", the key goes further than the text in that corner. It is rare (r4: 482 runs in 9 seasons), but the packet should say "hold, unless the batted ball makes the advance certain" or say it keeps the flat reading by choice.
- **The batter who reached on an error is an out in the reconstruction** (r5's outs count it). The packet doesn't repeat this and the key v2 must; otherwise the reconstruction's third out comes a play late.
- **"A runner who reached on an error never earned"** must key on the plate appearance, not the player. r5 lets a batter who bats around score earned the second time (321 "C" line, earned.test). A per-player key breaks that.
- **Walk-off:** correct, with the strict reading it also means a walk-off ROE with a runner from third is unearned (batter out, runner holds).

## Smallest fixes before dispatch
1. Add a before on seeds 13–15 and read runs as drift; say which of section 2's HR and runs bands the packet follows.
2. State where the steal-throw error sits (before or after the CS roll) and name `league.steals` / SB % as read, not gated.
3. Name `earned.test.js` cases B and batting-again as "Tests changed", with before and after.
4. Say CI is an out in the reconstruction or not, and that the batter-out counts toward the third out.
5. Label 0.014 as a ceiling (inferred), and the new ledger classes exempt.
