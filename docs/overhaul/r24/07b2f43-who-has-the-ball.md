# Step 7b2f43: who has the ball on a chop (measuring and paper only; no arm, nothing played as a new arm)
**Base: arm `t14` (`6b9d2de7`; `state.md` 709a), on the copy made by `tools/lib/audit/r24-07b2f40/copy40.sh` after the chain its HANDOFF names. Your branch: `claude/r24-07b2f43`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 690a, 691 and 691a, 699 (its "balls had" rows), 703a; `tools/lib/audit/r24-07b2f22/` (`HANDOFF.md` with its three traps, `rec22.js`'s paper hook for the first bounce, `fit22.py`, `why22.py`); in the copy's `js/core/ball.js`, whole: the ground ball's first bounce and roll, who is asked to field it and in what order, the pitcher's and the catcher's start and reach. Report as `state.md` section **712**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634; no unplayed seed.

## What is known
- On `t5` (691): no rule about the pitcher alone gives MLB's share of quick chops (at launch -65 to -51 and 60 mph he has 25 of 100 for MLB's 51; with every ball let to him, 30). Slowing that ball at its first bounce as the pick-up feet asked gives him 61 with hard balls unchanged, and overshoots; the catcher has none of these balls (0 for MLB's 1 to 17 by speed).
- On `t7` (699): the pitcher ends with 3.3 to 3.9 of 100 low balls too many by the bat alone; too few chops (7.9 too few under -35 degrees), too many above.
- On `t10` (703a): his bar is set on a wrong mix of balls; at 90 mph up he goes to second 47.7 of 100 for MLB's 53.4.
- The null pair's luck in one steep cell is about 3.4 of 100: judge in pooled bands.

## Part 0. Who has it today, by the bat alone (MLB beside ours on MLB's mix; pooled bands, written in `plan.md` before looking)
Of 100 low balls (launch under 9.5, no bunts), who ends with the ball: pitcher, catcher, first, second, third, short, through to the outfield. By launch (under -35; -35 to -10; -10 to 9.5) by exit speed (under 60; 60 to 85; 85 up), and again by direction (five strips). `t14`, the game as it is, MLB with its years. Then: **how much of each man's gap goes away when ours is re-weighted to MLB's mix of direction** (the bat's part, which isn't mended here), and the feet from home where the ball is picked up (median and the 10th and 90th of 100) in the same bands.

## Part 1. The lever table, before any fit (`plan.md`): the lever; the one measure that pins it; where it acts (read from the code)
Candidates, yours to correct from the code: the share of forward speed kept at the first bounce for steep balls (a line in launch or speed: at most two numbers), pinned by the pick-up feet in pooled bands; the catcher's start on a chop (one number), pinned by the catcher's share of balls under -35 degrees; who yields between pitcher and the corners (a rule). **No lever is pinned by a row another lever is pinned by. A lever in the race is pinned by a race measure only.** If the code can't take one of these, say so and what it would need.

## Part 2. On paper (the same balls replayed with 691's hook, rebuilt for this copy; first show that the replay gives back `t14`'s played rows)
Fit the table's levers together. Then read, unfitted: who has the ball in every part 0 band; the pitcher's balls had by the bat alone; the pitcher's and the corners' outs and infield hits of 100 on those balls; whether hard balls (85 up) move at all.

## Part 3. What a build would be
The levers and settings; what it can't mend (named); which earlier pins it would disturb (the pitcher's three numbers of 703, the corners' misplay levels, third's pin of 695) and so must be read again after it.

## Told beforehand (the architect; each with what would overturn it)
1. **Re-weighting to MLB's direction mix removes under a third of the pitcher's surplus of balls:** 7 in 10. 2. **A kept share and a catcher's start, fitted together on paper, put pitcher, catcher, first and third each within 3 of 100 of MLB's share in every pooled band under -10 degrees:** 2 in 5. 3. **Hard balls (85 up) move by under 1 of 100 for every man:** 4 in 5. 4. **The catcher can't reach MLB's share of the slowest chops with a start alone (he needs the ball slower as well):** 3 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first (bands, rules, your own told lines), pushed before any row is read. Show the checksums (`7aa3cff8`, `07d2c0cf`, `6b9d2de7`), also with your hook loaded and idle. Every reader prints its balls in play a game beside MLB's before any row is read. **MLB's degrees of direction are written places drawn toward the man who had the ball: say where that could make a row look better or worse than it is.** No row sorted by what a man did is fitted or judged. A paper fit isn't corrected cell by cell. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: parts 0, 1, then 2, then 3; a part not reached is named in a `HANDOFF.md`.** Report: the measure first; MLB's years beside every number; the spread (the pick-up feet's 10th and 90th, not only the middle); what cancels; told and got; what was chosen after rows were seen.
