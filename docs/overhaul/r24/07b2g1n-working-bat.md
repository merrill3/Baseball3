# Step 7b2g1n: build the working bat, m9 (an engine build; behind a lever, off by default)

**For:** the builder session (`claude/r24-07b2r5a`; start a fresh branch `claude/r24-07b2g1n` from the work branch `claude/optimistic-rubin-5osy34`). **Report:** `state.md` section 592 (two hashes). **Based on:** docs version 545; owner's choice 581b; 586, 586a.

## What this is
The owner chose (Dec 28, 2026) to build m9 as the working bat: **not passed, far better, with named misses.** It is not a try of the bat's goal: seeds 449 to 452 stay untouched and no gate moves. **You aren't asked to choose a number.**

## Do
1. Read `state.md` 586 and 586a, then `tools/lib/audit/r24-07b2g1m/sheet.md` whole.
2. `git apply tools/lib/audit/r24-07b2g1m/m9.patch` (it applies cleanly to the work branch). Read every changed function whole before and after. Levers: `TIMING.off` (null), `SWING.bat`'s `rise`, `side`, `high`, `tie` (left out), `pit.usual` (only with the lever on).
3. Add the unit tests of the sheet's part 3, item 5.
4. Show the proofs of part 3, **and one more (586a):** with the lever on, in a played season, count pitchers who throw a four-seamer or a sinker and have no `pit.usual`: it must be 0 (`gapOff` would silently use `pit.velo`).
   - *Proof 3 needs MLB's files and `dump-v3.json`, which you may not hold. If so, say so plainly and show proofs 1, 2, 5, 6 and the new one; the bat session runs proof 3 on your branch.*
5. `ARCHITECTURE.md`: the levers' rows. `docs/plan.md` and the map are the architect's: leave them.
6. **The read (not a try):** seeds 567 to 572 for `arms/m9.json` and for r1 (`tools/lib/audit/r24-07b2p2/arms/r1.json`), by the sheet's part 5 (`play.sh`, `read.py`), against 2024-25 and against 2026. Report it beside the sheet's told numbers. Name apart the failing gates of right-handed hitters against left-handers. *If `read.py` needs MLB's files you don't hold, push the seasons' outputs it reads (not the plays) and say so; the bat session reads them.*

## Don't
The sheet's part 6, all of it: no other term, no number changed (the homers too), nothing fitted, no second arm, seeds 449 to 452 untouched, no camera or stance in the game, no gate moved, no step tables re-fitted. If the read misses the told numbers, report it; don't mend it.

## Checks
Lever off: `node tools/gametest.js 1000 7` prints `7aa3cff8`, all checks passed; `node tools/test.js` all tests passed (391 and the new ones); `node tools/e2e/boot-check.js`. Lever on: `gameson.js` with `arms/m9.json` prints `a2292052; problems 0`.

## Rules
Commit and push after each part; merge nothing into the work branch; no pull request; nothing to `main`. In game text never "he", "him", "his" for a player (code comments are as the file has them). If something in the sheet doesn't hold on your copy, stop and say so; don't work around it.

## Report (section 592)
The proofs; the read's table beside the told numbers (pair gates failed and which; the hitters' spread; misses by kind; exit speed's and launch's fit; homers and runs as checks, last); what you aren't sure of. Message the architect in eight lines or fewer.
