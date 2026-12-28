# Step 7b2r5m: build the runner's clock on hits (engine; `BALL.clock.hits`, off by default)

**For:** the builder session, a new branch `claude/r24-07b2r5m` from the work branch. **Report:** `state.md` section 613 (two hashes). **Based on:** docs version 564; 609, 609a, 611, 611a.

## Build
**The sheet is `tools/lib/audit/r24-07b2r5b/sheet.md`. Read it whole; build exactly what it says.** `build87.py` beside it holds every old and new line of the patch as it runs on today's `js/` in a scratch copy. `ball.js` only; `tune.js` keeps `clock: null` and gets the comment; `hits.unsure` is gone.

## Proofs (the sheet's, each to show)
1. Checksums, seeds 7 and 8, as the sheet's table: lever off `7aa3cff8`; `a8` `0798a1eb`, `h8` `51818263` (seed 8 `5dc8ff24`, `3e9e5df1`); **`arms/b10.json` `1cd9ea9a` (seed 8 `1654035a`); `arms/hb10.json` `929c1c8b` (seed 8 `b57b9d66`)**; no problems in any.
2. Seasons 104 to 107 with `b10.json`, file for file against the sheet's hashes.
3. Unit tests of what each runner asks (the sheet's table), through the game's own path.
4. **592a's practice, in a played season (`hb10`, seed 104), counted:** `hits.clean` drawn once for every ball an outfielder picks up and never on an infielder's; `luck` drawn once for each throw made; nothing drawn with `hits` null; `dear` asked only of a runner from second going home under two out. **And a clock whose `hits` lacks one of the eight words must fail loudly or be caught by a test, not fall back silently:** say which.
5. `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`.

## Rules
- Move no number; put `dear` on no runner from first and `clean` on no infielder; tune nothing. If a proof fails, stop and say so.
- Don't play seeds 585 to 590: the runner session does, on the merged build.
- A row in `ARCHITECTURE.md` (and take "nothing reads it yet" out of the older row's words about `hits`, by a note in the new row, not by rewriting history). Commit and push often; leave `docs/plan.md` alone; merge nothing into the work branch; no pull request. No model names in pushed files. In the game's text a player is never "he".

## Report (section 613)
The proofs as a table; your own decisions; what isn't verified. Message the architect in five lines or fewer.
