# 7b2f41 (710): plan, written before any row was read
**Seen before this was written:** the brief; 708's part 1, 708a, 706b, 644 (MLB's rates per man on liners, and the code as it was for arm `hbfw`); the repo's `caughtBall`, whole. No row of this step.

## Chance and count (both sides)
- **Chance:** a ball in play caught in the air (an out on the fly) by P, 1B, 2B, 3B or SS, a man on base, under two outs; no bunts, no fouls by our side's count of balls in play; Coors' games out, and ours at the high parks, as the earlier readers do. MLB's catch: the words say lines, flies or pops out (or into), event not a hit or an error. Who caught it: Savant's hit location; ours the result's fielder.
- **Caught fouls:** MLB's file counts them as balls in play. Ours are kept only if our count of balls in play keeps them; the proof line says which. They matter at 25 degrees up only.
- **Doubled off:** a runner out on that play at the base he held when the ball was pitched. Ours: the recorder reads the runner's 0 in the result (after `caughtBall`, before any tag-up). MLB: an event or words that make it two outs or more, less outs at a base ahead. "Of 100 catches" = plays with at least one man doubled off.
- **By base:** of 100 catches with a man on THAT base, that man doubled off.
- **Launch:** under 10, 10 to 25, 25 up, by launch angle on both sides.
- **Error:** the larger of the binomial one and the spread between the years (or seasons) over root n. \* past two errors of the difference.
- **MLB:** 2024, 2025, 2026 in brackets beside every number.

## Rules, each before its reading
1. **Part 1.** Ours is "far less" where it is under half MLB's rate and the gap is past two errors. Cells under 30 chances on either side are printed but not ruled on. I also split the all-launch gap into mix (who catches, at what launch) and rate (within a cell), weights MLB's.
2. **Part 2.** Words from the code only; then three counts from the recorder on caught balls under 10 degrees: runners the code looked at, runners who were going, runners doubled off. If no runner who wasn't going is ever out there, the cause is the condition on `bb`, not a race he wins.
3. **Part 3.** First only, under two outs, launch under 9.5 (the old readers' line), no bunts, by `end` (who has it first) as `dp37.py`. Row A: catches out of both. Row B: catches in, ours = code DP or a runner doubled off on a catch. Row C: as it was printed (catches in, MLB's double plays against our code DP only). "Moves" = C's gap less B's gap. An earlier row was counted unevenly if its reader was `dp`-with-catches-in; found by reading which reader printed it, not by its value.
4. **What cancels:** in Part 3, A's gap and the catches' gap with opposite signs, past one error each.

## My own told lines
1. Under 10 degrees ours doubles off under a fifth of MLB's rate, both versions: 9 in 10.
2. At 10 to 25 degrees ours is low, but at half MLB's or more: 3 in 5.
3. At 25 up ours is higher than MLB's: 4 in 5.
4. The biggest gap by man is first base's (under 25 degrees): 9 in 10.
5. `t12b` and the game as it is are within two errors of each other in rate on every launch band: 4 in 5.
6. Row B: first base's surplus (+5.3, catches out) falls to within two errors of nothing: 3 in 5. Short's, second's and third's B gap stays within 2 of 100 of A's: 3 in 5.
