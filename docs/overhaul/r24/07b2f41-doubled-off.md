# Step 7b2f41: runners doubled off on a caught ball, by man; and every double-play row counted the same way on both sides (measuring only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 708 (part 1) and 708a, 706b (its double-play rows), 704 (part 3); `tools/lib/audit/r24-07b2f39/` (HANDOFF, its readers) and `tools/lib/audit/r24-07b2f37/dp37.py`; `node tools/docs-index.js state.md --grep="doubled"` for what earlier steps said of runners doubled off, and read only those lines; in the copy's `js/core/ball.js`, whole: `caughtBall` and what it does with runners after a catch by an infielder. Report as `state.md` section **710**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634, arm `t12b` (`3cf0d972`) and the game as it is (levers off); no unplayed seed. **Nothing is fitted.**

## Part 1. Ours, counted from the game's own log
A recorder that marks a runner doubled off after a catch (the result's code stays a lineout's). Caught balls by an infielder or the pitcher with a man on base, under two outs: **runners doubled off of 100 catches, by who caught it, by which base the runner was on, and by launch (under 10; 10 to 25; 25 up).** MLB beside each, with its years and errors. The game as it is, and `t12b`.

## Part 2. The rule in the code
What decides that a runner is doubled off (read the whole function): his lead, where the catch is, the throw. Say what MLB's rows ask that the code can't give.

## Part 3. The double-play rows again, both ways
With first only, under two outs, by man (first, second, third, short, pitcher): double plays of 100 chances **with caught balls out of both sides**, and **with caught balls in and our doubled-off runners counted**, MLB and `t12b` and `t11`. Say which earlier rows in `state.md` 700 to 706c were counted unevenly, by how much each moves.

## Told beforehand (the architect)
1. **Ours doubles a runner off far less often than MLB after an infielder's catch at launch under 10 (under half MLB's rate):** 3 in 5. 2. **With caught balls out of both sides, short's double plays with first only rose from `t11` to `t12b` by 3 of 100 chances or more:** 7 in 10. 3. **With both sides counted alike and catches in, no man's row is more than 3 of 100 from where the catches-out row puts him:** 1 in 2.

## Rules
Own branch `claude/r24-07b2f41` only; never `main`; no pull request. **Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen.** `plan.md` first (your own told lines; each reading's rule before you look). Show that the checksums come back (`7aa3cff8`, `56ff8118`, `3cf0d972`), also with your recorder loaded. Every reader prints its balls in play a game beside MLB's before any row is read. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: parts 1, 3, 2.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
