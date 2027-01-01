# Step 7b2f39: first base with a man on first: what MLB's first baseman does with a ground ball, and what ours does (measuring only; no lever, no arm)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 706b and 706c, 704 (part 3), 700 (first's rows), 696 (the step-on-first count); `tools/lib/audit/r24-07b2f37/` (HANDOFF, `dp37.py`, `read37.py`); in the copy's `js/core/ball.js`, whole: where the first baseman stands with first taken, his choice (`BALL.two.pick.at`, `askAt`), his feed and who covers first and second after it. Report as `state.md` section **708**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634, arm `t12b` (`3cf0d972`); no unplayed seed. **Nothing is fitted.** First only taken, under two outs, launch under 10, unless said.

## What is known
- First's double plays with first only: 706b's count says ours is 5.3 of 100 chances over MLB's; 700's count (by who ended with the ball) said 33.6 to 35.2 for 37.5, under. **The two disagree.**
- He went to second 63.4, 73.3, 64.2 of 100 (under 75, 75 to 90, 90 mph up) for MLB's 57.0, 69.6, 73.5 (700); with balls caught in the air out, 77.3 for 71.1 at 90 up (704). His bar is .45 s with a spread of .3; he is given neither the feet's bar nor "knows a quarter of the runner".
- A quarter of MLB's first-baseman double plays are step on first, then throw to second (696). Ours can't make that play. With first and second taken ours turns 26 to 31 of 100 for MLB's 10.8.

## Part 1. The two counts
Say exactly what each counts (whose chance; who started, who ended), why they differ, and which is right for a fielder's own row. Give first's double plays of 100 chances both ways, MLB and ours, with errors.

## Part 2. What MLB's first baseman does, and ours (sorted by the ball: exit speed in three bands; where he has it, feet from first's bag and from the line, on MLB's 15 ft squares on both sides)
Of 100 balls he has: the out at first himself only; a feed to the pitcher or second baseman covering first; to second first (then how often two); first himself and then to second (then how often two); nobody out; an error. MLB with its years and errors, ours beside it. Where the two differ most, in balls of 100.

## Part 3. Where he stands
With first taken and second empty, where does ours stand before the pitch (read in the code), and where does the ball reach him (feet from the bag: the spread at 10, 25, 50, 75, 90 of 100), MLB beside it. Is ours holding the runner?

## Part 4. For a build (on paper only; nothing played)
Name what is missing (a play the code can't make) and what is only a number (his bar), each with its size in double plays and in went of 100, and the measure that would pin it. Say what a build must not touch.

## Told beforehand (the architect)
1. **The two counts differ by what they count (who started against who ended), not by a fault in a reader:** 7 in 10. 2. **MLB's step-on-first-first plays are mostly balls he has within 15 ft of his bag:** 3 in 5. 3. **Ours does not hold the runner: he stands deeper and farther from the bag than MLB's balls show:** 1 in 2.

## Rules
Own branch `claude/r24-07b2f39` only; never `main`; no pull request. **Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen.** `plan.md` first (your own told lines; each reading's rule before you look). Show that the checksums come back (`7aa3cff8`, `56ff8118`, `3cf0d972`). Every reader prints its balls in play a game beside MLB's before any row is read. No row sorted by what a man did is judged. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: parts 1, 2, 4, 3.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
