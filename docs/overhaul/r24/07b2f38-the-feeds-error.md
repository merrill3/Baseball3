# Step 7b2f38: the feed to second that gets nobody is an error, and the runner may take a base on it (a part on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 702b, 703 (its counts "for the later step") and 703a, 700 (the failure as built) and 699c; `tools/lib/audit/r24-07b2f37/HANDOFF.md` (the copy chain to `t12b`) and `tools/lib/audit/r24-07b2f34/` (where MLB's failures were read from the plays' words); in the copy's `js/core/ball.js` and `js/core/game.js`, whole: the flat failure (`BALL.two.fail`, `failP`), the code's own wild feed, how an error is charged to a man and scored, `checkPlay`, and what runners do after an error on a throw. Report as `state.md` section **707**. Nothing in `js/` or `tools/tests`. **Spent seasons 631 to 634 only; seeds 687 to 690 and 561 to 566 are NOT played. At most two rounds.** Base: arm `t12b` (`3cf0d972`).

## What is known (MLB 2024 to 2026, first only taken, under two outs)
- Of 100 balls gone to second: an error on the throw, on the catch at the bag, another glove, none: **the pitcher 7.1, .8, .4, 1.2; the four 1.2, 1.7, .8, .3.** With an error the runner reaches third or home 50 (the pitcher's) and 28 (the four's) of 100, the batter second 10 and 9.
- Ours: the failure is .0448 of the four's fed balls and .093 of the pitcher's, scored a fielder's choice with nobody out: no error charged, no extra base. The code's own wild feed (an error, .29 and .41 of 100 gone) lies beside it.
- Our errors by man were matched to MLB's counted from the event column (693, 695), which leaves these plays out on both sides.

## Part 0. MLB's rows first, on paper (`plan.md` holds each reading's rule before it is read)
1. The counts above again, by who fed the ball (first, second, third, short, pitcher) as the counts allow, and in every state with a force at second beside first only.
2. Errors of 100 balls had, by man, counted two ways: from the event column (as 693), and with the errors in the plays' words added. **Say how many errors a season the event column misses, and of what kinds** (the feed to second; the relay to first after an out at second; others).
3. The relay to first after the out at second is made: errors of 100 relays, and what the code does there. Read only.

## Part 1. The settings (MLB's counts set directly; nothing is fitted but one number)
| Setting | From |
|---|---|
| a failed feed is an error charged to the thrower or to the man at the bag, by MLB's shares for the four and for the pitcher; the "none" share stays a plain fielder's choice | part 0, item 1 |
| with an error, the runner takes third (or home) and the batter second as often as MLB's, for the four and for the pitcher | the same counts |
| the code's own wild feed to second is folded in: one wild feed, not two | the code |
| `fail` and `failP` pinned again, so the out at second of 100 gone stays at MLB's (96.0; 90.5) | as 700 and 703 |
Write the table with a third column, "acts in", read from the code. If the scorer's play can't be written without touching more than `ball.js` and `game.js`'s play check, tell the architect before any season is read.

## Part 2. The part (`t13`), played once on 631 to 634. A second round only if a pinned row is past two errors on pooled balls.

## Part 3. The read (`t13` beside `t12b` and a null pair; MLB with its years). Unfitted rows are the test
1. **Unfitted:** errors of 100 balls had by man with the words' errors in on both sides (part 0, item 2); the runner on third or home after a failed feed, of 100; first and third, nobody out, how often it follows a ground ball to the four.
2. Not to move past the null: out at second of 100 gone by man, by feet and by the runner's third; went; double plays with first only by man; who takes it himself (706b); the pitcher's three rows; infield hits.
3. Read only: errors a game beside MLB's scorer total; runs.
4. What cancels, named.

## Told beforehand (the architect; each with what would overturn it)
1. **Errors of 100 balls had, the words' errors in on both sides: within two errors of MLB's for all four men:** 1 in 2.
2. **None of item 2's rows moves past the null pair:** 4 in 5.
3. **Runs a game rise by under .02:** 7 in 10.

## Rules
Own branch `claude/r24-07b2f38` only; never `main`; no pull request. **Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen** (you read plays' words here: print counts of patterns, never a play). Levers off, the old checksums must come back (`7aa3cff8`, `56ff8118`, `3cf0d972`). Every reader prints its balls in play a game beside MLB's before any row is read. No row sorted by what a man did is fitted or judged. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000; part 3 items 1 and 2 come before 3 and 4.** Report: the measure first; the spread; settings and what they trade against; what cancels; told and got; what was chosen after rows were seen; checksums.
