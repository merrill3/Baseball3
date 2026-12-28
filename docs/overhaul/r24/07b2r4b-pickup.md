# Step 7b2r4b: the ball off the ground, read again on the mended first hop (paper; nothing in `js/`). The 7b2r4 session, branch `claude/r24-07b2r4`

**One goal:** 561 fitted +.33 s for an outfielder picking a ball up off the ground, on a ground whose hard low balls ran too fast. The first hop is now built (`BALL.ground`'s `by`, `circle`, `rim`; arm **g4**, `tools/lib/audit/r24-07b2h4/arms/g4.json`; `state.md` 563, 563a, 565, 565a). **Say how much of the .33 was the ball's, what the pick-up is on g4, and whether part 7's miss (the batter to second on low balls down the lines, .28 s) is still there, as the game plays it.** Report in `state.md` **566**. Opus, medium. Keep it short: your context is nearly full, so commit and push after each part, and read this brief again if you are compacted.

**Read only:** `state.md` 561 part 7, 561a, 561b, 563a, 565a; your own `gates.md` and `clock62.py`.

**Tell first** (the pick-up on g4, by the split below; the batter's second), in `plan.md`, pushed before measuring.

**Do**
1. Move the scratch copy onto the work branch's code with g4 (the three new words are in `js/` now, off; your `BALL.clock` stays in the scratch copy only).
2. **The pick-up again, on MLB's balls through our field on g4,** by: a grounder through the infield against a ball that lands in the outfield; exit speed in four steps; the lines against the rest; the three fields. With errors, and 10 50 90 of what is left over, not only the middle. **One number, or does it go by the kind of ball?** *Don't fit it by the rows that will judge it: fit on 2024 and 2025, read 2026 apart.*
3. **As the game plays it** (no luck added on paper; scratch seasons 104 to 107, with the clock and without, on g4): the batter to second by launch (under 10, 10 to 20, 20 up) and by lines against gaps; first to third by outs and field; second to home; outs of 100 tries. Beside MLB's and beside 561 part 7's rows on g3.
4. **Anything else of the clock that moves by more than its error on g4** (the turn at a base, the wait from second, the throw home): say it; don't refit what doesn't move.
5. **Faults that cancel:** which of 561 part 6's pairs the mended hop changes.

**Then say:** the numbers 7b2r5's step 2 (hits) should be built with, each measured or a guess, and what it would still miss, in a list the build can be held to.

**Rules:** percentiles beside middles; no gate changed; nothing in `js/` (checksum `7aa3cff8`); MLB's files stay outside the repository; Montreal's park out of every test. Tools under `tools/lib/audit/r24-07b2r4b/`. Leave `docs/plan.md` and the map to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
