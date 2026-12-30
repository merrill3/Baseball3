# Step 7b2f18: the infield's fourth try: which balls the pitcher gets to, then his misplay again with the chops in (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 681 and 681a; `tools/lib/audit/r24-07b2f17/HANDOFF.md`, `copy17.sh`, `part1.py`; in `js/core/ball.js` the whole of `infieldStop`, `reachT` and `hot`, and in `js/core/tune.js` the comments on `BALL.quick` and `BALL.after` (read each function whole before you say what it does). Report as `state.md` section **683**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 are NOT played. At most two rounds.** Base: `t3e`'s form (the pitcher's own misplay, scored a hit).

## What is known (681)
Of 1,000 low balls the pitcher touches first: hard, no chop 18.2 for MLB's 14.2; hard chops 7.4 for 4.0; soft, no chop 13.5 for 8.5; soft chops 31.5 for 40.7. Half of what he costs too much is this. Why isn't known.

## Part 1. Why, on paper (no season with a new lever)
1. **Where and when:** MLB and ours (`t3e`), balls he touches first of 100 low balls, by feet to the side of the mound's line to home (bins of 2 ft to 10) and by exit speed (677's five bands), chops apart; and for ours, the seconds he had.
2. **Who takes the ball he doesn't:** for soft chops in front of the plate and up the lines, who touches first in MLB and in ours (pitcher, catcher, first, third), by where the ball stops or is met (three zones are enough).
3. **Say which of these it is, with the count that shows it:** he is off the mark too soon; he reaches too far to the side; another man takes his soft chops (or he doesn't come in for them); something else. *My guess, not an input: a pitcher finishing a delivery is late, and ours isn't late enough; on soft chops ours waits where MLB's charges.*

## Part 2. The mend (`t4`), with levers the patch already has where one exists
At most **two numbers** for which balls he gets to, each pinned by one measure from part 1 (write the table in `plan.md` before fitting). If no lever in the copy can move a measure, **stop and say which is missing**; don't force it with another.
Then his misplay's `at` and `time` refitted **with hard chops in the fit** (681's paper form), the scoring rule kept. If one slope by exit speed still can't give both a ball at his body (26 hits of 100) and a hard chop (10), say so; one more number for chops is allowed only if you show that.

## Part 3. The read
681's tables with `t4` beside `t3e`, `t1c`, MLB: how often by kind; what happens by kind; hits and errors of 1,000 low balls by kind (MLB 10.8 in all); who ended with it; his double plays; infield hits by sprint speed and level; the rows by feet (read); **the four's outs and through by feet from their spots, and their double plays** (read: they are the next step's aim, so say what they are with the pitcher right); runs (read only).

## Told beforehand (the architect; each with what would overturn it)
1. **Hard balls: ours is off the mark too soon** (the seconds he had explain most of the 1.29): 3 in 5.
2. **Soft chops: another man takes them in ours** (the catcher or a corner): 1 in 2.
3. **After the mend, each kind within .15 of MLB's count (as a ratio):** 1 in 2.
4. **His hits and errors of 1,000 low balls land 9.8 to 11.8:** 3 in 5.
5. **Hard chops need their own number:** 3 in 5.
6. **With him right, the four's outs within 10 ft of their spots stay 7 to 10 of 1,000 short and their double plays 2 to 4 of 100 short:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f18` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. `plan.md` first. Every free lever pinned by exactly one named measure. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part and round. Report: the measure first, rows, levers and what they trade against, what cancels, told and got, what was chosen after rows were seen, checksums (lever off: `39096a04`, `7aa3cff8`, `cfa2be74`; `t3e` `d967b5d0`).
