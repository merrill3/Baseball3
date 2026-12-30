# 7b2f25 (694): plan, written before any reading (paper only; no lever, no arm, nothing fitted)
Ours: `t5` (`a75a19bb`) on spent 631 to 634. MLB 2024 to 2026. Low balls: launch under 10 (ours cut at 9.5), no bunts, Denver out. A ball is the man's who ended with it (693's fair ruler). Error: the spread of MLB's three years and our four seasons together, or the count's own if larger.
**Read in the code before this was written (`groundBall`, `firstStop`, `after`, `throwTime`, whole; not a result):** he has the ball at the FIRST point on its line his legs allow, so he can't have it sooner by standing elsewhere on that line. Release = had + a dive's .6 + a misplay's time + hands + `onRun` (.0165 s for each foot he ran past 8, no cap that I saw) less `hurry` (.7 of the batter's edge on the average batter). The throw's speed is a share of arm speed that depends only on feet. The out: a logistic on the margin, sd .07 s. Balls he runs down past his stop never reach `groundBall`: always a hit ("the back door", 665).

## Part 1. Rule
- **Places:** MLB's as `placed()` (693). Ours on the same 15 ft squares, with MLB's share of untracked plays borrowing a like play's place (`p3b.py`'s way), so both are blurred alike. That is the main reading; the unblurred one stands beside it.
- **Cells:** exit speed (under 60, 60, 70, 80, 90, 100 up) x launch (under -30, -30, -10, 0 to 10) x man x feet from home (under 75, 75, 90, 105, 120, 135 up). A cell counts with 20 balls or more on both sides; the share of MLB's balls left out is said.
- **The late cells:** those where OUR median ball takes 2.09 s or more. Our clock only picks which cells to look at; nothing inside them uses it. **Second pick, with no clock at all:** the fifth of MLB's balls with the most feet per mph.
- **Surplus:** ours less MLB, hits of 100 in each cell, on MLB's balls, as hits of 1,000 of MLB's low balls. **693's own:** the same on its 2.09 s band, ours unblurred (its headline). **Real if the like-for-like surplus (first, second, third, short added) is at least half of that and past two errors at two men or more.** Also said against 693's blurred row.
- Then the balls: late cells' share of 1,000 low balls, both sides, by man.

## Part 2. Rule
On the late cells, balls with a play at first tried: each ball's hit chance worked out again with the ball at first d seconds sooner (never sooner than the man covering). d is what makes ours equal MLB's hits, cell by cell weighted as part 1. Hits by the back door can't move. By man, exit speed, feet; error by the years. **Second reading:** bases empty only. **Slope:** hits of 100 by thirds of the batter's seconds to first; ours called steeper if its fast less slow is past MLB's by two errors.

## Part 3. Rule
For each leg, MLB's side where a list gives it. **It could hold the seconds only if moving our leg to MLB's value (or, with no MLB value, to the best value anyone has published or the leg to nothing) takes off at least half of part 2's d.** **Second reading, needed for "cause":** the surplus must grow along that leg's own driver inside the late cells: feet he ran for the stop and release; the throw's feet for the throw; the batter's seconds for the hurry; feet in for the place. "Grow" is the top third less the bottom third past two errors. Both: named the cause. One: could, not shown. None: no.

## Told (mine)
1. Real by the rule: 11 in 20. What would overturn it: third's surplus falling under half when the place, not the seconds, is matched.
2. Ours has more balls in the late cells at third and short: 3 in 5.
3. Third .15 to .35 s, short .10 to .25: 1 in 2.
4. MLB's slope by the batter at third under half of ours: 3 in 5.
5. The leg: the run's cost on the release: 2 in 5. The place: 1 in 5. No cause shown: 2 in 5.
