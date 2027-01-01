# Step 7b2f48: the pass rule's ruler for the ground ball's judged play (measuring only; no lever, no arm, no unplayed seed; NO VERDICT)
**Arms: the game as it is (levers off, `7aa3cff8`) and `t14` (`6b9d2de7`), on the copy made by `tools/lib/audit/r24-07b2f40/copy40.sh` after the chain its HANDOFF names; seasons 631 to 634, all spent. Your branch: `claude/r24-07b2f48`.** *(A build, step 7b2f47, is changing each man's share of misplays scored an error beside you; your error rows are made on `t14` and will be read again on its arm.)*
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 693 and 693a (the fair ruler), 705b (the owner's choice this ruler serves), 709a, 710a, 712a, 714a, 715a (the known misses), 684a (how the steal's 30 rows and their pass rate were set); the readers named below. Report as `state.md` section **717**. Nothing in `js/` or `tools/tests`. **Seeds 687 to 690 are NOT played, by anyone, in this step.**

## Why
The infield's fourth try ends in ONE judged play on seeds 687 to 690. Its pass rule must be written before that play, with one ruler, and must be one a right model passes 9 times in 10 and MLB's own single seasons would mostly pass (the owner, Dec 29). And the owner's choice 705b needs a second ruler: **is the new ground ball nearer MLB than today's game on every group of rows?** This step makes both rulers' numbers. The architect writes the rule from them.

## Part 1. The rows, in groups (each row: MLB 2024 to 2026 with each year; its error = the larger of sampling and the years' spread; today's game; `t14`; our four seasons' own error)
Use the readers that exist; name the one used for each row; don't write a new count where one exists. First only means a man on first only, under two outs.
- **A. Hits by the bat alone** (the fair ruler, 693): hits of 1,000 low balls (launch under 9.5, no bunts) on MLB's mix, by exit speed (three bands) by launch (three bands), and by direction (five strips). Infield hits of 100 ground balls by the batter's sprint speed (four bands).
- **B. Each man's balls by the bat alone** (fair ruler): hits given up of 1,000 low balls, first, second, third, short, pitcher.
- **C. Second or first** (first only): gone to second of 100 balls had, by man, by exit speed, by the runner's speed (three bands each); out at second of 100 gone; failed plays to second of 100 gone and the runner's extra base (707b).
- **D. Double plays** (first only, ground balls, caught balls out of both sides): two of 100 chances by man and for the four; by exit speed (three bands); who takes it himself of 100 gone (second, short); first base's five plays of 100 balls (709).
- **E. The pitcher and catcher** (703): went, out at second, the relay after his feed, double plays he starts.
- **F. Errors** of 100 low balls had by man: own glove; throws; the words' errors of kinds ours makes (707).
- **G. Read only, never judged:** runs a team-game; balls in play a game; the other states (a second man on).
- **Known misses, listed with their numbers and NOT in any group:** who has the chop under -35 degrees by speed, the pitcher's slow level balls, the pick-up feet's 90th (712a); the double play on soft balls inside 30 ft of second and the feed at 30 to 45 ft (714a); first base's "himself" by speed and his feed from past 22 ft (709a); double plays with caught balls in (715a); errors on hits and "other" (707). **Say for each which rows of A to F it touches, so a row isn't both judged and excused.**

## Part 2. How often a right model passes
For each group: the number of rows; for each row, errors off = (ours less MLB) / sqrt(MLB's error squared + ours squared). Then by simulation (state the method and the seed): a right model is MLB's value plus noise of both errors, rows within a group drawn together where they share balls (say how you allowed for it: the same balls in several bands aren't independent).
1. For candidate rules of the form "no more than k rows of the group past two errors and none past three" (k = 0, 1, 2, ...), the share of right models that pass each group, and all groups together. **Find the k per group for which all of A to F together pass 9 in 10 or a little more.**
2. MLB's own single seasons against the other two years' mean, on the same rows: how many rows past two errors in each group, each year.
3. Our null pair (two sets of seasons of the same arm, as earlier steps made them): the same.

## Part 3. The "nearer MLB" ruler (705b)
For each group, one number for an arm: the mean of squared errors off over the group's rows. Today's game and `t14` on 631 to 634, and the null pair's spread of that number, so it is known how big a difference between two arms is real. **Say, for the spent seasons only and as a read, not a verdict, which is nearer in each group.**

## Told beforehand (the architect)
1. **On the spent seasons `t14` is nearer MLB than today's game in every group A to F:** 1 in 2 (A and B are the doubt: the bat's direction isn't mended). 2. **A right model passes "no row past three errors and at most one in ten past two" in every group together under 9 in 10:** 3 in 5 (so the k's must be set by group). 3. **MLB's single seasons have a group with a row past three errors against the other two years:** 2 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first (the rows of each group by name, fixed before any is read on `t14`; your simulation's method; your own told lines), pushed before any row is read. **No row is added or dropped after rows are seen; a row you think is wrongly in or out is said in the report, not acted on.** Show the checksums (`7aa3cff8`, `6b9d2de7`). Every reader prints its balls in play a game beside MLB's first. No row sorted by what a man did is in a judged group (who takes it himself is a share of balls gone, which is allowed; "who turned it" is not). Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: part 1 groups C, D, F, B, A, E; then part 2; then part 3; name in a `HANDOFF.md` what isn't done.** Report: the groups' tables (rows past two errors marked); the k's; MLB's own years; the nearer-MLB numbers; told and got; what was chosen after rows were seen.
