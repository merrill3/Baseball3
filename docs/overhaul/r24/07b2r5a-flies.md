# Step 7b2r5a: the runner's clock on caught flies, built (one lever, off by default)

**For:** a fresh cloud session. **Branch:** `claude/r24-07b2r5a` (from the work branch `claude/optimistic-rubin-5osy34`). **Report:** `state.md` section 575. **Based on:** docs version 525.

## Read, in this order
1. `CLAUDE.md` (the hard rules; the tests).
2. `tools/lib/audit/r24-07b2r5/sheet.md`: **the whole build, written for you.** Then `gates.md` beside it.
3. `state.md` 570j (the ruling that sends you), 570h and 570a if you want the reasons. Nothing else is needed.

## The goal, one
Move **part A only** of `clock75.py`'s patch into `js/` behind the lever `BALL.clock` (off: `null`), so that the built game is the scratch game to the byte, with tests, and judge it on six fresh seasons. **You choose no number.** Part B (the sheet's `hits`) is not built here: the lever's `hits` word exists and stays `null`, and nothing reads it yet.

## Steps
1. Make the scratch copy as the sheet says and `diff` it against `js/`. Bring over items A1 to A6. Write the comments in the game's own words (what it does and where it was measured: `state.md` 561, 570, 570h), no model or session names, players never "he" in game text (comments may follow the file's own habit).
2. **Proofs that it is the same game:**
   - lever off: `node tools/gametest.js 1000 7` prints `all checks passed` and **`7aa3cff8`**;
   - lever on with `arms/a5.json`: the same command as the sheet gives it prints **`76e46f2a`**;
   - one season (seed 104) from your `js/` with `a5` is the scratch copy's, file for file (only `manifest.json` differs).
   If any of the three fails, the build differs: find the difference, don't adjust a number.
3. **Tests** in `tools/tests/ball.test.js` as the sheet lists (off as today; the throw's leaving time to third and home by the way he ran; an infielder gets none; the run times and the asks in the sheet's tables). `node tools/test.js` must print `all tests passed`; `node tools/e2e/boot-check.js` must pass.
4. **The verdict, six fresh seasons: seeds 549 to 554**, `g4` and `a5`, read as `season75.py` reads them. Judge gates A1 to A7 of `gates.md` as written, on the mean of the six, and print each seed beside the mean with the spread. *MLB's side of each gate is in `gates.md`; if the reader won't run without MLB's files, make it read our side alone rather than fetch them. Say what you did.*
5. **One check the sheet asks for:** on fitting seeds **108 to 115**, `g4` against `a5`, a team-game's double plays, with their error by season. Does the scratch copy's -.019 stay? If it does, find which plays carry it (the sheet's `dp75.py`), and say so; don't mend it.
6. `ARCHITECTURE.md`: the lever in its list of `BALL`'s words, two lines. That bumps the docs version: **leave `docs/plan.md` alone and say in your report that the architect must bump it.**

## Rules
- The lever is off by default; `g4` stays the base arm. No gate is loosened or re-read; a miss is reported as a miss. **The named open misses in `gates.md` are not tuned at.**
- Nothing outside part A: not `hit`, not `arrive`, not `manager.js` beyond `cpu.tagup`.
- No build step, no dependencies, `js/core/` never touches the DOM.
- Commit and push after each step. Merge nothing into the work branch; no pull request; nothing to `main`.
- If the patch can't be brought over as written (a line it expects isn't there), stop and message the architect with the line.

## Report (section 575 on your branch)
The underlying measure first (the tag-up's tries and outs by outs and field, six seeds, spread beside the mean, MLB beside); the three proofs; each gate, pass or miss; the double-play check; what you told beforehand and what came; your own decisions, each labelled Claude's default; what isn't verified; how to test; the branch. Then message the architect in ten lines or fewer.
