# Step 7b2f51: the carrier's turn and the flip near second, pinned on race rows (measuring and paper only; no arm, no unplayed seed; NO VERDICT)
**Arm: `t15` (`76d687ef`), on the copy made by `tools/lib/audit/r24-07b2f47/copy47.sh` after the chain its HANDOFF names; seasons 631 to 634, spent. Your branch: `claude/r24-07b2f51`.** *(A build, step 7b2f49, is changing the wild throw beside you; it doesn't touch what you read.)*
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 714 (its tables and forms), 714a, 714b; 705 (the flip) and 706 (the carrier's `own`) for how each number was fitted; `docs/overhaul/r24/gemini/double-play-soft-balls-near-second.md` from "Short form" down (not the whole answer); `tools/lib/audit/r24-07b2f45/` (`HANDOFF.md`, `lib45.py`, `fit45.py`: its replay gives `t14`'s rows back, and `t15`'s balls are the same); in the copy's `js/core/ball.js`, whole: the `near` block (`carries`, `tC`, `tF`, `rC`, `rF`, `fed36`) and the relay. Report as `state.md` section **719**. Nothing in `js/` or `tools/tests`.

## Why
An outside reader pointed at two numbers, and our record bears it out: **the flip's 1.07 s was fitted on how often he goes to second, and the carrier's .66 s (second) and .46 s (short) after the bag on how often he takes it himself. Both are choices; both numbers sit in the race.** A man carrying the ball has it in his hand when his foot lands, and ours makes him slower than a man who must catch a feed (.59 s). Soft balls inside 30 ft: two of 100 chances 29.5 (second) and 24.8 (short) for MLB's 42.8 and 39.0.

## Part 1. The rows, MLB and ours (rules in `plan.md` first). No judged row is sorted by what the man did
Runner on first only, under two outs, ground balls had by second or short. **By the ball's feet from second where he had it: under 8, 8 to 15, 15 to 22, 22 to 30, 30 to 45 ft; each man apart and both; all speeds, and under 75 / 75 up:** double plays of 100 chances; gone to second of 100 had; out at second of 100 gone. Read only beside them (sorted by what he did): who takes it himself of 100 gone; the second out of 100 outs at second, himself and fed. **Ours too: the middle and the 10th and 90th of the seconds from pick-up to the ball at second, and from the ball at second to the relay's release, carried and fed, in each band** (this shows the step at 22 ft in seconds).

## Part 2. On paper: the lever table. Each lever, the ONE measure that pins it, where it acts
| Lever | Job | Pinned by |
|---|---|---|
| the carrier's seconds after the bag, second and short (two numbers, in place of `own` in his turn) | race | double plays of 100 chances with the ball under 8 ft and 8 to 15 ft from second, that man's rows |
| the flip's seconds: `g` at the bag rising straight to the ordinary feed's release at 22 ft (one number `g`; no floor of 1.07, no step) | race | double plays of 100 chances at 15 to 22 ft, both men |
| what he believes when he chooses to carry or feed: a number of seconds for each man added to the feed IN HIS CHOICE ONLY (two numbers) | choice | who takes it himself of 100 gone, that man (31.3, 48.1) |
| the bar for going (`bar.at`), only if "gone" under 30 ft moves past two errors from MLB's | choice | gone to second of 100 had under 30 ft |
| NOT levers | | the fed pivot (.59) and `back`; anything past 22 ft; the batter; the runner |
**Fit the race numbers first, on their race rows, with the choice as it is; then the choice numbers; then the race numbers once more; say if they move by more than .03 s (then they aren't separable and the fit isn't to be trusted).** A fitted number outside what a body can do is reported, not mended: a carrier's turn under .10 s or over .70 s; `g` under .30 s or over 1.10 s.

## Part 3. The test: unfitted rows
1. **Near the bag by speed:** second under 75 and 75 up, short the same (MLB 42.8, 60.1, 39.0, 60.8).
2. **The feed's bands:** 22 to 30 and 30 to 45 ft (must not move: nothing there is a lever; if they move, say why); the four's total (43.4) and by speed (24.2, 40.3, 56.3).
3. **Read only:** the second out of 100 outs at second, himself (MLB 83) and fed (65, 56).
4. What cancels, named. What a right model would do here: how often the unfitted rows of part 3.1 would all sit within two errors by chance alone if the paper were right (state the method).

## Part 4. MLB's rows for what the answer says and we haven't tested (in this order, as room allows; counts only)
a. **Lefties** (the four turn 40.5 of 100 chances on them for MLB's 36.5): two of 100 chances by fielder (first, second, third, short, pitcher) by the batter's side, MLB and ours; each fielder's share of the chances by side; the ball's feet from second where second and short had it, by side (middle and spread). b. **The hole side at 30 to 45 ft, 75 mph up:** balls had on the side away from second against the side toward it (from the hit's coordinates and where the man stands on average): two of 100 chances, MLB and ours. c. **The runner's speed:** the second out of 100 outs at second by the speed of the man on first (three bands), at 30 to 45 ft and inside 30, the batter's speed band held.

## Told beforehand (the architect)
1. **The carrier's fitted seconds come out under .45 (second) and under .30 (short):** 3 in 5. 2. **With the paper's numbers, all four rows of part 3.1 within two errors:** 2 in 5. 3. **The race numbers move by less than .03 s when the choice is refitted:** 1 in 2. 4. **More than half of the lefties' surplus sits on balls had by first and second base:** 1 in 2. 5. **MLB's hole side at 30 to 45 ft is lower than its bag side by more than ours is, past two errors:** 1 in 2.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first (the bands, the counting rules, the order of the fit, your own told lines), pushed before any row is read. Show the checksums (`7aa3cff8`, `76d687ef`); the replay must give `t15`'s played rows back before any form is tried. Every reader prints its balls in play a game beside MLB's first. No form beyond this table is fitted; one you think is needed is said in the report. Nothing is played as a new arm. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; name in a `HANDOFF.md` what isn't done.** Report: part 1's table; the fitted numbers with their errors; the unfitted rows; what cancels; told and got; what was chosen after rows were seen.
