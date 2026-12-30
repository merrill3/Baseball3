# Step 7b2f16: the infield's fourth try, part 1, third round: `BALL.adapt` refitted with the misplay (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 677 and 677a; `tools/lib/audit/r24-07b2f15/HANDOFF.md`, `plan.md`, `copy15.sh` and `fit15.py`; DESIGN.md's one line on `BALL.adapt` (grep it). Report as `state.md` section **679**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 are NOT played. One round** (a second only if a lever lands on a bound; say why first).

## What is known
The misplay that costs time works (677). `BALL.adapt` (.7) was set in Session 20 so that infield hits by the runner's speed came out as MLB's, in a game where every infield hit was a race after a clean pickup. With the misplay in, MLB's curve asks for about none of it (`t1b`, played at 0). It is to be **fitted, not set**.

## Part 1. Three short MLB reads on paper (the downloads of 7b2f15; counts only)
1. **`adapt`'s first measure, read again on 2024 to 2026:** infield hits of 100 balls in play by the batter's sprint speed (a line: points for each ft/s, with its error). DESIGN.md has .34.
2. **Double plays by the batter's time to first:** grounders with a man on first and under two out, first touched by an infielder: of 100, how many are double plays, in the eight bins of time, with errors; and a line (a second's worth).
3. **Hits of 100 low balls (all, through included) by the batter's time,** the eight bins and a line.
Ours beside each, for today's game, `t1a` and `t1b` (their seasons exist or replay in minutes).

## Part 2. The fit and the round (`t1c`)
| Lever | | Pinned by |
|---|---|---|
| `BALL.misplay` `at`, `ev`, `time`, `err` | free | MLB's curve by the batter's time (the 64 cells), as 677 |
| `BALL.adapt` | free, 0 to .7 | the same curve's fall at the four infielders, hard and soft balls that aren't chops; then checked on read 1 |
| everything else | not moved | |
- The rule "no hurry after a misplay" stays.
- **Not fitted on:** who ended with the ball (the judge), chops, the pitcher, errors by man, double plays, the 55 rows, read 1.
- The pivot man's hurry uses the same number. If double plays by speed (read 2) ask for a different value than plays at first do, **say so and don't split the lever**: that is a ruling.

## Part 3. The read
The curve by man and class (677's tables, `t1c` beside `t1a`, `t1b`, MLB); who ended with the ball, in all and by exit speed; reads 1 to 3; errors' level, by man, and by the runner's time (MLB -.7 (.4) a second); double plays of 100 chances; the rows by feet from the man's spot (677's last table, read only); runs (read only). The fitted numbers with what they trade against.

## Told beforehand (the architect; each with what would overturn it)
1. **`adapt` lands 0 to .2:** 7 in 10. *Over .35: the soft balls or the errors pull it, and the hurry is real time.*
2. **The four's fall on hard balls within 1.5 of MLB's 5.7, and on soft ones within 2 of 8.1:** 3 in 5; 1 in 2.
3. **Who ended with it: outs and hits each within 5 of MLB:** 7 in 10. **Through within 5:** 1 in 2.
4. **Double plays by speed: today's game is flatter than MLB's by more than two errors:** 7 in 10; **`t1c` within two:** 1 in 2.
5. **Errors by the runner's time within two errors of MLB's -.7:** 1 in 2. *If not, a hurry that costs errors but little time is the next thing to measure.*
6. **Soft chops at third stay too steep, past two errors:** 7 in 10 (part 4's).
7. **Read 1 (infield hits by sprint speed) within two errors of MLB's with `t1c`:** 3 in 5.

## Rules
Own branch `claude/r24-07b2f16` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. Stop at 150,000 tokens of context, counted generously; check before the round. Commit and push after each part. `plan.md` first with your own told lines. Report: the measure first, then rows, levers, what cancels, told and got, what was chosen after rows were seen, checksums (lever off: `39096a04`, `7aa3cff8`).
