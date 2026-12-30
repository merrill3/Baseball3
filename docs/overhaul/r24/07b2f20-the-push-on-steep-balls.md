# Step 7b2f20: the ground's push on steep chops, with what the catcher and pitcher do with a dead ball (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 685 and 685a, 648a, 681a; `docs/overhaul/r24/gemini/chop-first-bounce.md` and `weak-chop-who-and-how-fast.md` (the short forms and tests at the end of each); `tools/lib/audit/r24-07b2f19/` (`HANDOFF.md` if there is one, `out/part2.txt`'s headings, `copy19.sh`); in the copy's `js/core/ball.js` the whole of `hop()` and what calls it, and the whole of the misplay's code (7b2f15 and 7b2f17's patch). Report as `state.md` section **688**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t3e` (`d967b5d0`).

## What is known (685)
A steeply topped ball (-51 degrees and steeper) is thrown forward at its first bounce: ours does 33 to 48 ft/s at 14 ft from home, MLB's catcher's play needs under 8. With the push left out at the first bounce it ends 7 to 45 ft out, where MLB's are picked up (20 to 42), and is a little too dead under 40 mph. From -35 degrees up nothing is wrong with where the ball is had. **The push and the men cancel (648): with a dead ball our catcher gives 1 hit in 100 where MLB's gives 9 to 12, our pitcher 7 where MLB's gives 11 to 14.**

## Part 1. The lever table, before anything is fitted (`plan.md`)
Read `hop()` whole. Write the table with three columns: the lever; the one measure that pins it; where it acts. Rules for it:
- **The push: at most two numbers,** acting at the bounce only. Say what each is physically (a cap on the forward speed the grip can add, as the loss has; less spin at the rim for a steeply topped ball; the grip's limit) and why that form, from the code and outside answer 15 as tested. **Pinned by: feet from home where a ball is picked up, by steepness (three bands) and exit speed (four), MLB's table of 685** (10th, 50th, 90th). *Nothing published gives the spin, so the spin is not an input.*
- **Guard, not fitted:** balls from -35 degrees up must not move (where had; hits of 100; who has it), by more than one error.
- **The catcher's and the pitcher's dead ball: the misplay's form** (681's `misplay.P`; the catcher gets his own if the patch needs it): at most one new number each, **pinned by hits and errors of 100 of their own balls under 60 mph** (MLB: catcher 9 to 12, pitcher 11 to 14, by year in 648). The scoring rule of 681a stays for the pitcher.
- A lever is pinned only by a measure of what it acts on. If the "acts in" of any lever isn't what this brief supposes, tell the architect before any season is read.

## Part 2. The part (`t5`), fitted on paper first, then played
Fit the push on the pick-up table (the recorder's replayed flights will do; no season needed for that), then the two men on their own rows, then play 631 to 634 once. One more round only if a pinned row is past two errors, and say what moved.

## Part 3. The read (`t5` beside `t3e`, `t1c`, MLB with its years)
1. Where picked up, by steepness and speed, three percentiles; untouched slow balls' end.
2. Who has a ball under 60 mph (pitcher, catcher, first, third), and soft chops by man of 1,000 low balls (683's table: third 59.9 for 47.1; pitcher and catcher at the plate .1 for 8.3).
3. Hits and errors of 100 on those balls by man, and by the batter's time (the slope a second).
4. The guards: flat grounders; 681's pitcher table by kind; infield hits by sprint speed and their level; the four's outs by feet (read); double plays (read); runs (read only).
5. **What cancels,** named: above all whether the push and the two men were mended together or one is now carrying the other.

## Told beforehand (the architect; each with what would overturn it)
1. **One number can't do it; two can** (a cap or a lower spin for steep balls, and something for the under-40 ball that is too dead without any push): 3 in 5.
2. **After the mend the catcher has 8 to 14 of 100 balls under 50 mph (MLB 11 to 13) and the pitcher and catcher pick up 5 to 11 of 1,000 low balls within 30 ft (MLB 8.3):** 3 in 5.
3. **Third's soft chops fall from 59.9 toward MLB's 47.1 by at least half the gap without touching third:** 1 in 2.
4. **Flat grounders don't move (every guard within one error):** 7 in 10.
5. **Infield hits of 100 balls in play rise (dead balls are hits more often than chops to third): by .1 to .4:** 1 in 2. *That would put the level further over MLB's (4.55 for 3.75 already): say so; it is the 10-degree-and-up balls' part, not this step's.*

## Rules
Own branch `claude/r24-07b2f20` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Lever off, the old checksums must come back (`39096a04`, `7aa3cff8`, `cfa2be74`, `d967b5d0`). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. Stop at 90,000 tokens by your own estimate. Report: the measure first; the spread, not only the middle; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
