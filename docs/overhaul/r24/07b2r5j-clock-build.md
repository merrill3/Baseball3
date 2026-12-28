# Step 7b2r5j: build the runner's clock, second try (engine; behind `BALL.clock`, off by default)

**For:** the builder session, a new branch `claude/r24-07b2r5j` from the work branch. **Report:** `state.md` section 599 (two hashes). **Based on:** docs version 552; 589, 589a, 597, 597a, 597b.

## Build
**The sheet is `tools/lib/audit/r24-07b2r5h/sheet.md`. Read it whole; build its part 3 exactly; show its part 4's proofs.** `clock78.py` beside it holds every old and new line. Mind its last part ("What the builder must not do").

## Added to the sheet
1. **The base and the arm (597):** the working bat is under it now. The arm for the verdict is `tools/lib/audit/r24-07b2r5i/arms/a8.json`; rows "less g4" are read less `tools/lib/audit/r24-07b2r5i/arms/g8.json`. **Don't compose either again** (m9's own file sits on r1's ball).
2. **Checksums to show** (`gameson.js` as in 592): lever off `7aa3cff8`; `r24-07b2r5/arms/a5.json` `76e46f2a`; `r24-07b2r5h/arms/a7.json` `6292362e`; **`a8.json` `0798a1eb`**; `g8.json` `eb4c1a9b`; m9 `02534c8c`.
3. **592a's practices:** an arm without the four new words is part A to the byte (`76e46f2a`); with them, **count in a played season (a8, seed 104) that both draws happen where the sheet says and nowhere else** (tag-up plays with a runner on third and an outfielder's catch; none for a runner on second, an infielder's catch, a hit). Proofs go through the game's own path.
4. **589a:** once `luck` is on, `tagupOdds` isn't a true chance (the race has a draw the asking doesn't see). Say so in the function's comment and in `ARCHITECTURE.md`. Nothing in `js/ui` reads it today.
5. **Seasons 104 to 107 with `a8`, file for file:** the runner session pushes the hashes of its scratch seasons (a8 and g8) on `claude/r24-07b2r4`; yours must match (`manifest.json` aside). If they don't, stop and say which file.

## The verdict is not yours to play
You hold no MLB files. **Don't play seeds 555 to 560.** When your proofs are pushed, message the architect; the runner session checks out your branch, plays 555 to 560 once and reads them.

## Rules
- Nothing but the sheet's part 3 in `js/`; unit tests as its part 4 lists; `node tools/test.js`, `node tools/gametest.js 1000 7` (`7aa3cff8`), `node tools/e2e/boot-check.js`.
- Tune nothing. If a proof fails, stop and say so; don't mend past the sheet without a ruling.
- Commit and push often; leave `docs/plan.md` alone (say what the architect must bump); merge nothing into the work branch; no pull request. No model names in pushed files. In the game's text a player is never "he".

## Report (section 599)
The proofs as a table; what you decided yourself; what isn't verified. Message the architect in six lines or fewer.
