# Step 7b2f52: where the infielders stand and where they have the ball (measuring only; no lever, no arm, no unplayed seed; NO VERDICT)
**Arms: the game as it is (levers off, `7aa3cff8`) and `t16f` (`d367397a`), on the copy made by `tools/lib/audit/r24-07b2f49/copy49.sh` after the chain its HANDOFF names; seasons 631 to 634, spent. Your branch: `claude/r24-07b2f52`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 717a, 718a, 719 ("For you to rule on" and part 1) and 719a; 712a (what was queued about standing); `tools/lib/audit/r24-07b2f51/HANDOFF.md` and `tools/lib/audit/r24-07b2f49/HANDOFF.md` (its traps on written and tracked places); `tools/lib/audit/r24-07b2f24/lib24.py` (`spots()`); in the copy's `js/core/ball.js`, whole: where each infielder stands before the pitch (the `spots` block and anything that moves a man for the batter, the base state or the outs) and how he runs to a ground ball (the meeting point). Report as `state.md` section **720**. Nothing in `js/` or `tools/tests`.

## Why
Three readings point at where our infielders stand or meet the ball, not at any play they make: ours has about twice MLB's share of ground balls had inside 15 ft of second (719); our third baseman throws from 135 ft up on 19 of 100 throws for MLB's 41 (718); short gives up too many hits (19.8 of 1,000 low balls for 16.7) and third too few (18.2 for 19.8), with too many hits through the middle (717). **This step measures; it builds nothing.**

## Part 1. Where they have the ball (rules in `plan.md` first)
Ground balls (launch under 10, no bunts) had by each of the four and the pitcher. MLB's place: the tracked one where there is one, and say what share has it (718's trap: written places run short). For each man: **the ball's feet from home and its bearing where he had it: the 10th, 25th, 50th, 75th, 90th; and for second and short the feet from second base in 719's bands.** Each by the base state (nobody on; first only, under two outs), by the batter's side, by exit speed (under 75, 75 to 95, 95 up). MLB with each year, today's game, `t16f`.
**Then tell the bat from the fielders:** re-weight our balls to MLB's mix of the ball's direction (5-degree strips) by exit speed (three bands) by launch (three bands), and read the same rows again. What stays different after that is the fielders; what goes away was the bat.

## Part 2. Where they stand
MLB: Savant's public positioning (each position's mean starting depth and bearing; say exactly which page, which filters it offers: batter's side, men on, outs, and what it can't give). Ours: the standing spots from the code, by the same states, read from the code and checked on recorded plays. **Each man: depth from home and bearing, MLB and ours, nobody on and first only (or the nearest state Savant gives), by the batter's side.** If Savant gives a spread between clubs or players, give it: it says how far from the mean a right spot may be.

## Part 3. How he meets it
For balls hit within 5 degrees of where the man stands: the feet between where he stood and where he had the ball, along the line to home (does he come in?), by exit speed; MLB (mean standing spot to the tracked place) and ours. This tells a man who stands deeper from one who charges less.

## Part 4. 719's part 4, a and b (as room allows)
a. **Lefties:** two of 100 chances (first only, under two outs) by fielder by the batter's side, MLB and `t16f`; each fielder's share of the chances by side. b. **The hole side at 30 to 45 ft from second, 75 mph up:** balls had on the side away from second against the side toward it: two of 100 chances and gone of 100, MLB and ours.

## What the report must say plainly
1. For each of the three readings above: is it the bat's mix, where the man stands, or how he meets the ball, with the numbers; or "not told apart".
2. Whether MLB's own data gives the standing spots by state well enough to be set as data (not fitted), and what it can't give.
3. What you did NOT look at.

## Told beforehand (the architect)
1. **After the re-weighting our share of balls had inside 15 ft of second is still over 1.3 times MLB's:** 1 in 2. 2. **With first only, all four of ours stand within 5 ft of MLB's mean spot:** 1 in 3. 3. **MLB's third baseman has the ball deeper than ours by more than 8 ft in the middle, nobody on:** 3 in 5. 4. **More than half of the lefties' surplus in double plays sits on balls had by first and second base:** 1 in 2.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen; a positioning page's per-player rows are read into numbers and never printed or committed. A generic User-Agent, one request at a time, stop if a site refuses or shows a robot check; downloaded data stays outside the repository. `plan.md` first (the bands, the re-weighting's rule, your own told lines), pushed before any row is read. Show the checksums (`7aa3cff8`, `d367397a`). Every reader prints its balls in play a game beside MLB's first. Nothing is fitted; no lever; no arm. Long jobs in the background. Commit and push after each part. **Write every table to a file under `out/` and print only its totals and the rows this brief names. Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: parts 1, 2, 3, then 4a, 4b; name in a `HANDOFF.md` what isn't done.**
