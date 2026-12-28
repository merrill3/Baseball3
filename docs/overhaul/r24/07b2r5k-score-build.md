# Step 7b2r5k: build the score habit (engine; one word in `BALL.clock`, off by default)

**For:** the builder session, a new branch `claude/r24-07b2r5k` from the work branch. **Report:** `state.md` section 607 (two hashes). **Based on:** docs version 559; 603, 603a.

## Build
**The sheet is `tools/lib/audit/r24-07b2r5e/sheet.md`. Read it whole; build exactly what it says** (`clock83.py` holds the old and new lines): in `ball.js` `tagupAsk`, a runner on third whose side is behind by `by` or more in inning `from` or later asks `more` seconds more. No draw; nothing in `tagTimes`, `tagup` or `manager.js`; a runner on second untouched.

## Proofs (the sheet's, each to show)
1. Checksums, seed 7 and seed 8, as the sheet's table: lever off `7aa3cff8`; `a8` `0798a1eb` (seed 8 `5dc8ff24`); `arms/h8.json` `51818263` (seed 8 **`3e9e5df1`**); `h8-keep` seed 8 `829c2fd5`; `h8-zero` `0798a1eb`. **Seed 7 can't see the habit; seed 8 must.**
2. Unit tests of what the runner asks (the sheet's table), through the game's own path: behind by 3 in the 4th yes; behind by 2 in the 9th, behind by 3 in the 3rd, ahead by 5, tied: no; home side and visitors alike; a clock without `behind` as today; asked twice the same; no draw.
3. *Not yours* (MLB's files): proof 3 is run by the runner session on your branch.
4. Seasons 104 to 107 with `arms/h8.json`, file for file against `tools/lib/audit/r24-07b2r5e/out/hashes-104-107.txt`.
5. **592a's practice:** in a played season (h8, seed 104) count how often the habit was asked for and that it was never asked for a runner on second, on a hit or on a steal.
6. `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`.

## Rules
- Don't move `plate` without `behind` or the other way; put the habit nowhere else; draw nothing; tune nothing. If a proof fails, stop and say so.
- Don't play seeds 579 to 584: the runner session does, on your branch.
- A line in `ARCHITECTURE.md` beside the clock's. Commit and push often; leave `docs/plan.md` alone; merge nothing into the work branch; no pull request. No model names in pushed files. In the game's text a player is never "he".

## Report (section 607)
The proofs as a table; your own decisions; what isn't verified. Message the architect in five lines or fewer.
