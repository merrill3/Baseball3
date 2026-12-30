# Step 7b2f22: the pitcher's reach on a ground ball, and his numbers with the chops in (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 690 and 690a, 688 and 688a, 683 (its tables of who has which ball) and 683a, 681a; `tools/lib/audit/r24-07b2f20/HANDOFF.md` and `plan.md`; in the copy's `js/core/ball.js`, **whole**: how it is decided which man has a ground ball (`infieldStop` and what it calls; the pitcher's and the catcher's rule; `BALL.after`, `BALL.quick`), and the misplay's code. Report as `state.md` section **691**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t5` (`a75a19bb`).

## What is known
- **His share falls with the ball's speed where MLB's doesn't.** Chops at -65 to -51 degrees, his share of 100 at 40, 50, 60 mph: MLB 55, 56, 51; ours 79, 47, 25. Under 50 mph over all low balls he has 45.9 for 40.0; under 60, 33.7 for 35.3. Hard balls near him: his share is MLB's (10 of 100 for 9; 683). Hard chops and soft balls: too many (18 for 12; 27 for 19; 683). **He is late on a quick chop (the ball is above his reach on 0 to 2 of 100 he misses) and gets everything slow.** Every pitcher's first step is the same (683: "a cliff").
- **His misplay has a step at 60 mph** (`P.slow` .126 below; his hard-ball slope, .33 at 60, above): soft chops give 17.2 hits and errors of 100 for 13.1; hard chops 29.3 for 11.0.
- The catcher has 24.5 of 100 balls under 50 mph for 12.2; about two thirds of that is our mix of weak balls (not this step's).

## Part 1. The lever table, before anything is fitted (`plan.md`)
Read the code whole and write: the lever; the one measure that pins it; where it acts (which balls a man gets to / what happens once he has it / how it is scored).
- **His reach: at most two new numbers.** Say what each is in baseball (when he can start after his delivery, and how that varies; how far to either side he is let take a ball; who yields to whom) and why that form. **Pinned by: his share of low balls by steepness (three bands) and exit speed (40, 50, 60, 70 and up to 85 mph), MLB's by year, and by direction from the mound (three bands).** Nothing else pins it.
- **His misplay: one form for all speeds, at most two numbers in all** (it replaces `P.slow` and his slope; the step goes). **Pinned by: his hits and errors of 100 by 681's four kinds** (soft chops 13.1, hard chops 11.0, other soft 15.8, other hard 26.5).
- **Not levers here (read only):** the catcher's rule and `C.slow`; the four's reach; the push.
- If any "acts in" isn't what this brief supposes, or MLB's level share can't be had from a rule of the kind above, tell the architect before any season is read.

## Part 2. The part (`t6`): fitted on paper first (replayed flights), then played once on 631 to 634. A second round only if a pinned row is past two errors; say what moved.

## Part 3. The read (`t6` beside `t5`, MLB with its years)
1. His share by steepness, speed and direction; the same for the catcher, first and third.
2. Where a chop is picked up (688's table, 10th 50th 90th), above all -65 to -51 degrees.
3. His hits and errors by kind; the catcher's, first's and third's under 60 mph; a second more of the batter on the pitcher's and catcher's balls (MLB -15).
4. Soft chops by man of 1,000 low balls (third 35.6, pitcher 36.1, catcher 5.6); pitcher and catcher within 30 ft (8.6).
5. Guards: hard balls near him (share and 681's rows); flat balls (-35 up) with the push alone as the ruler; the four's outs within 10 ft and double plays (read); infield hits by sprint speed; runs (read only).
6. **A null pair:** `t5` against `t5` with one lever that does nothing but draw once more, on the same four seasons, so the size of two arms' luck is known for the guards. Give each guard's shift beside it.
7. What cancels, named.

## Told beforehand (the architect; each with what would overturn it)
1. **His share comes within 6 of 100 of MLB's in at least 7 of the 9 steep cells (three bands by 40, 50, 60 mph) with two numbers or fewer:** 1 in 2.
2. **The middle-steep chop's median at 50 and 60 mph falls to within 8 ft of MLB's 54 and 61:** 1 in 2.
3. **Third's soft chops fall from 39.4 to under 37.5 (MLB 35.6) with no lever of its own:** 3 in 5.
4. **The catcher's share under 50 mph falls by a third of its surplus or more:** 2 in 5.
5. **Hard balls near him don't move (share within one error):** 7 in 10.
6. **All four kinds of his hits and errors within two errors after the refit:** 2 in 5.

## Rules
Own branch `claude/r24-07b2f22` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Lever off, the old checksums must come back (`7aa3cff8`, `39096a04`, `cfa2be74`, `d967b5d0`, `a75a19bb`). Long jobs in the background. A paper fit isn't corrected cell by cell from played arms. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000.** Report: the measure first; the spread, not only the middle; levers and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
