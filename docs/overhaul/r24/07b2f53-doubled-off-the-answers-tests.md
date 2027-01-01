# Step 7b2f53: the doubled-off runner: the outside answer's checks on MLB's rows, then a paper model with one contrast for each number (measuring and paper only; no arm, no unplayed seed; NO VERDICT)
**Arm: `t16f` (`d367397a`), on the copy made by `tools/lib/audit/r24-07b2f49/copy49.sh` after the chain its HANDOFF names; seasons 631 to 634, spent. Your branch: `claude/r24-07b2f53`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 713 (its forms, trades and pins), 713a, 715 and 715a, 715b; `docs/overhaul/r24/gemini/runner-doubled-off-at-second.md` from "Short form" down (not the whole answer); `tools/lib/audit/r24-07b2f46/` (`HANDOFF.md`, its paper "B" and readers) and `r24-07b2f44/HANDOFF.md`; in the copy's `js/core/ball.js`, whole: `caughtBall` and `cover`. Report as `state.md` section **721**. Nothing in `js/` or `tools/tests`.

## What is counted (as 715)
One runner on one base; a ball caught in the air by the pitcher or an infielder, launch under 25, under two outs; no bunts; high parks out; the runner not stealing. Doubled off of 100 such catches.

## Part 1. The answer's checks, on MLB's rows (counts only; each with its error; rules in `plan.md` first)
a. **The force against the cover.** Man on second, first taken against first empty, by launch (under 5, 5 to 10, 10 to 17, 17 to 25), corner men's catches and middle men's catches apart. *If the forced runner's lean is the cause the gap is largest at the lowest launch and fades; if the cover is, corner catches keep a large gap at 12 to 25.*
b. **Who made the out:** by his own foot or by a throw, and who took the throw, by who caught it, first taken and empty (man on second); the same for the man on first.
c. **One runner a play.** Man on third: third only; first and third; second and third; full. With the bases full: runners doubled off at ANY base of 100 catches, by base, none out and one out. Man on first: second empty and taken.
d. **Who catches it:** each man's share of these catches, first taken and empty.
e. **The runner's speed** (three bands of sprint speed): doubled off of 100 for middle men's catches with first taken; corner men's catches with first empty; first only. *No slope on corner catches with first empty would say those are throws not made, not races.*
f. **Outs:** none against one, each base.
g. **What Savant says a lead is:** read its own glossary or leaderboard notes (baseballsavant.mlb.com only): from which point of the base to which point of the runner, at which moment; whether any lead at contact is published. Say it in two lines.

## Part 2. The paper model. Each number, the ONE contrast that pins it, where it acts
Replay our catches (paper "B" of 7b2f46 gives 713's and 715's rows back first). The forms are set here, before any row:
| Number | What it is | Pinned by |
|---|---|---|
| `read` | he starts back `read` s after CONTACT (not after the catch) | the fall across the ball's seconds in the air (under .8, .8 to 1.2, 1.2 up) for runners who are NOT forced: man on second with first empty, and third alone |
| `lean` | a forced runner on a ball under 10 degrees starts back `lean` s later, and brakes as the code has it | forced less unforced, under 10 degrees, man on second, middle men's catches |
| `late` | one number added to the ball's seconds at the base: it stands for a slower release after a catch and the runner's reach on a dive together (they can't be told apart from outs) | the level: all runners, under 25 degrees, pooled |
| `wait` | with the runner not forced, the man covering second or third starts `wait` s after the catch; with first taken, or at first base, as the code | corner men's catches less middle men's, man on second, first empty |
| not numbers | no brake for a man who didn't lean; the way back from Savant's splits as 713 set it; **one runner a play: the defense plays on the runner it has the best margin on** | |
**Fit the four together; give each with its error and the trades between them.** Not to be trusted, and said so: any error over .15 s; `read` outside .2 to .9 s; `lean` outside 0 to .6; `late` outside -.2 to .8; `wait` outside 0 to 1.5. **Nothing is played.**

## Part 3. The test: unfitted rows
By base and launch (first 32.9 and 15.6; second 23.1 and 18.0; third 15.0 and 5.6, under 10 and 10 to 25); man on second by who caught it, first taken and empty (eight rows: 19.0, 6.1; 29.5, 18.4; 33.6, 19.7; 22.0, 5.4); man on first at .8 to 1.2 s in the air (36.8); the first baseman's own catches with a man on first (59.9); third, full and not (2.6, 13.7). How often a right model has them all within two errors (state the method). What cancels, named.

## Told beforehand (the architect)
1. **MLB's gap between first taken and first empty (man on second) is largest under 10 degrees and at least halves by 17 to 25:** 3 in 5. 2. **Corner men's catches with first empty show no slope by the runner's speed:** 1 in 2. 3. **All four numbers inside their ranges with errors under .15 s:** 1 in 3. 4. **Every by-base row of part 3 within two errors:** 1 in 4. 5. **With the bases full, runners doubled off at any base are within 5 of 100 of the rate with one man on:** 1 in 2.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. No MLB row built on the hand-entered "going" mark is fitted or judged. A generic User-Agent, one request at a time, stop if a site refuses or shows a robot check. `plan.md` first (the bands, the counting rules, the fit's rule, your own told lines), pushed before any row is read; if the brief's table conflicts with the code, message the architect (eight lines) and go on with part 1. Show the checksums (`7aa3cff8`, `d367397a`). Every reader prints its balls in play a game beside MLB's first. No form beyond this table is fitted; one you think is needed is said in the report. Long jobs in the background. Commit and push after each part. **Write every table to a file under `out/` and print only its totals and the rows this brief names. Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: part 1 a, c, b, e, then part 2 and 3, then 1 d, f, g; name in a `HANDOFF.md` what isn't done.**
