# Step 7b2f15: the infield's fourth try, part 1: the door shut and a misplay that costs time (a part on a scratch copy)
*The architect's brief, Dec 30, 2026. Opus, medium. The report's section number is given at dispatch. The owner allowed the fourth try ("Go for it", `state.md` 675b). **Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634 only (the build seeds); the judged seeds 687 to 690 are NOT played. At most three rounds.** Three parts; `plan.md` first with your own told lines; commit and push after each part.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 675, 675a and 675b only (grep the headings); `tools/lib/audit/r24-07b2f14/` (its `plan.md` and tools: how the seasons are played on scatter `mlb3`, the lever word that shuts the back door, the readers); `tools/lib/audit/r24arch/racecurve.py` and `out/racecurve.txt` (MLB's curve: reuse the code). In `js/core/ball.js`, whole before saying what they do: the pickup (`BALL.quick`, `knocked`, the fumble), the seconds from the stop to the release, the throw, the race at first, and what the double play does with the same pickup.

## What is known (675, 675a)
On a ball an infielder has, MLB's hits fall steadily with the batter's own time to first (hard, not a chop: 12.0 of 100 for the fastest to 7.1 for the slowest, no knee; steeper at third and short, flatter at second and first); errors rise with speed the same way. In ours a knock-down is a hit whoever runs, a fumble an error whoever runs, and no pickup is merely slow. With the door shut ours is short 20.3 hits of 1,000 low balls and over 16.3 outs, by who ended with the ball.

## Part 1. The aims, on paper
MLB: of 100 balls first touched by an infielder, hits, errors, and the two together, by the batter's home-to-first time (the eight bins of `racecurve.py`) for hard and soft balls that aren't chops, all men and by the man (the pitcher apart), each with its error (the larger of sampling and the years'). Ours on the same table (our runners' own seconds to first), today's game and the door shut. **The gap, bin by bin.**

## Part 2. The part `t1` (a new patch on the scratch copy; with its lever off every old checksum comes back)
- **The door shut.**
- **A misplay costs time:** today's knock-down and fumble no longer settle the play. With a chance that may go with how he got there and with exit speed, the ball costs him a drawn time before the throw; then the play at first is run as any other and the runner's legs decide it. If nobody is out, the scorer calls a hit or an error. **At most four new numbers** (a chance, one slope for it, the time's size, the scorer's split); the time's shape is chosen in `plan.md` before any played row is seen.
- **Fitted on part 1's curve** (hits and errors together by the runner's time; hard and soft, not chops; third, short, second, first), and on the split of hits and errors in all. **Not fitted on** hits, outs and through by who ended with the ball, nor on the infield's 55 rows: they judge.
- Not in this part: balls off the pitcher, soft chops at third, where the fielder meets the ball.

## Part 3. Read `t1` beside today's game and the door shut alone
1. The curve, ours beside MLB's, by the man: level and fall, bin by bin.
2. By who ended with it, of 1,000 low balls, by exit speed: hits, outs, through (675's table).
3. Errors in all and by the man; double plays turned and their chances (the same pickup feeds them: say what the new time does there); the 55 rows as 667 read them (read, not judged); runs.
4. **The clean clock:** our seconds from stop to release and the margin at first on clean plays, 10th 50th 90th by how he got there. *Nothing measured says our clock is MLB's: a time fitted on our clock carries its error. Say how far the fitted time would move for each tenth of a second our clean clock is off.*

## Told by the architect (each with what would overturn it)
1. The fall from the fastest to the slowest on hard balls that aren't chops comes within 1.5 of MLB's 4.9 of 100: 7 in 10.
2. By who ended with it, hits come from -20.3 to within 6 of 1,000 and outs from +16.3 to within 6: 1 in 2 each. *If hits stay 12 or more short, the missing play is not a misplay's time (the pitcher and the soft chop are about 8 of it).*
3. The chance of a ball that costs time is 8 to 20 of 100 hard balls reached, and its time's middle .6 to 1.6 s: 1 in 2. *Under 5 of 100 would mean our clean races are closer than 675 read.*
4. Errors in all stay within 3 of 1,000 low balls of MLB's: 3 in 5.
5. Double plays turned move by under 2 of 100 chances: 1 in 2.

## Report
Lead with part 3's curve and the who-ended table (ours, MLB, error), then the numbers fitted. Spread and percentiles throughout. What cancels. Told and got. What was chosen after rows were seen. Counts only: no names, no play's words, no raw rows, even to your own screen. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md**). Never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
