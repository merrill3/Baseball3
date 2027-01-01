# 7b2f45 (714): told first. Written and pushed before any row was read (columns' names and the code only had been looked at)
**Copy** c40, arm `t14`, seasons 631 to 634, `../r24-07b2f40/play40.sh`. No new recorder: rec26's relay row (every relay), rec36's and rec37's (both ways near the bag), rec40's (first base) hold every time needed. So "the hook loaded and idle" is `rec40.js`, loaded in the checksums. Ground balls only (caught balls out on both sides), first only, under two outs, unless a line says otherwise. MLB 2024, 2025, 2026 beside ours. Errors: the larger of the count's and the seasons' spread. No null pair was played: a shift is set against those errors only.

## What the code does (read whole)
- **The pivot man's arrival at second doesn't enter his turn.** The ball is there at max(throw lands, he arrives); the turn is then `pivot + back x (feet, by the angle) + sd x luck`, less his release. If he waits at the bag, he gains nothing; if he's late, the ball waits and he still turns as if set. So form (c) is new, not a re-pin.
- The flip (1.07 s) is a floor on second's and short's feed from within 22 ft of second; where pick-up and run already take longer it does nothing. `own` acts only when he carries. The relay floor is .2 s after the ball.
- The wild throw isn't drawn on a flat feed with `BALL.two.err` on; the failed feed (.0418) is.

## Part 0. Bands
Two of 100 balls gone, and of 100 chances: by man (1B, 2B, 3B, SS, P); feet from second under 15, 15 to 30, 30 to 45, 45 up (written places; ours put on MLB's grid); speed under 75, 75 to 90, 90 up; batter's side; each of second and short by speed inside 30 ft and at 30 to 45. By who turned it: of 100 outs at second (elsewhere MLB names no receiver): second, short, himself. Ours: margin at first (batter less ball, seconds), 10th, 50th, 90th.
**The spread:** turned of 100 outs at second on a feed, against the batter's seconds to first: a probit's slope, as the seconds of spread it stands for, both sides. MLB's batter's time is his season's, so its error makes MLB look wider than it is. Read only.

## Part 1. Rule
For each band: ball at second, turn, flight, batter's time, by mean. The seconds to take off every relay (feeds and carries alike) for the band to read MLB's two of 100 chances, going held as it is; beside it what going alone gives. Nothing fitted into a lever.

## Part 2. Fitted rows (two of 100 CHANCES), eight
1 to 4: second and short inside 30 ft, under 75 and 75 up. 5, 6: second and short at 30 to 45 ft, 75 up. 7: first base at 75 to 90, second first then the batter. 8: first base at 90 up, the same.
**Forms** (misfit plus 2 a number; the lowest wins; on a tie within 2 the fewer numbers). Each acts on every feed by anybody, the carrier's `own` untouched:
- 0: today. a: a flip for each man (2). b: `near` seconds for each 10 ft the feed is shorter than 30 (1). b+: with a level for every feed (2). c: less `k` x the seconds he waited at the bag, at most 1 s counted (1). c+: with a level (2). a+b, a+c (3). b+c (2). b+c+level (3).
**Unfitted:** the rest of part 0's speed and feet rows; himself of 100 gone inside 30 ft; gone by speed; the four's double plays; third's double plays; the pitcher's relay (two of his outs at second). A form that moves "himself" past two errors is marked and isn't advised, whatever its misfit.
**Check first:** the replay at today's numbers gives back `t14`'s played rows within two counting errors.

## Told by me
1. (c)'s number comes out above 0 (a wait makes him quicker), but c alone doesn't bring the two soft rows within two errors: 3 in 5. 2. The soft balls near the bag need more than .2 s off the relay: 3 in 5. 3. No form of three numbers brings all three open rows within two errors: 7 in 10. 4. a+c wins on misfit: 2 in 5 (the likeliest of ten). 5. Second at 30 to 45 ft asks for a later relay, the soft balls near the bag for an earlier one, so one level for all does nothing: 4 in 5. 6. Part of the soft miss is going too seldom, no more than a third: 3 in 5.
