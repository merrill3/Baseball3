# 7b2f23 (report 692): the plan, written before any row of this step was read
Paper only. Ours: `t5` (`a75a19bb`), seasons 631 to 634, played again with `rec21.js` (the same rows as 690). MLB 2024 to 2026: Savant's search files, sprint pages, tracked infield plays (`fetch23.sh`). Low balls: launch under 10 (ours under 9.5: MLB rounds), no bunts, high parks out. Known before I wrote this: 690, 691, the brief, and the code (`groundBall` read whole).

**What the code says already (so not a finding of the rows):** every ball an infielder has gets a throw or a carry: there is no "no throw" in the engine. The misplay's chance is one number for all four men (x his Hands), rising with exit speed. Release is `his transfer by man plus the run; a misplay takes away the hurry.

## Rules
**Part 1.** Hits by the man who had the ball, of 1,000 low balls. Ours is counted three ways: misplay that cost the out (he'd have beaten the runner clean), misplay on a ball beaten anyway, beaten throw with no misplay. MLB has no such count, so *which is over* is read by shape, over MLB's surplus by the batter's time to first (thirds of MLB's own batters) and by exit speed:
- **misplay over:** the surplus in the slow third is at least two thirds of that in the fast third;
- **race over:** the slow third's surplus is under a third of the fast third's;
- between: both or not settled. Rows with a surplus under two errors aren't used.
- Line 1 of the architect's is scored by ours alone: misplays' share of the man's hits, and by shape for the surplus.
- Third is "under on the same one" if his deficit has the same shape.
**Part 4.** Every size is ours less MLB, of 1,000 low balls, from the same rows; hits moved by who has the ball = our hits with each man's share set to MLB's, less our hits. A cause is "measured" only if a count shows it. Anything from an earlier report is named.
**Part 3.** The brief's rule. Strips from -10 to under +10 (four). Infielders' balls: tracked places, scaled to MLB's full count by man, result, speed and side; pitcher and catcher: written; balls the outfield had: their own places. If the tracked places sit on a coarse grid, each is spread evenly over its grid square.
**Part 2.** Runner on first only, under two outs (so a force out is an out at second). Ours: tried = the man chose second. MLB: tried = double play, force out or fielder's choice. Our lost ones: not tried; tried and late at second; out at second, late at first.

## Told beforehand (mine)
1. Misplays are under half of second's and short's hits on balls they had: 3 in 5.
2. The surplus at second and short is larger with fast batters than slow (the race): 3 in 5.
3. Third's missing double plays: more than half not tried: 3 in 5.
4. Tracked middle strips at 95 up, right-handers: 1.08 to 1.15 (not settled): 1 in 2.
5. The largest open fault in outs is short's lost outs; the double plays are second or third: 1 in 2.
6. Who has the middle-steep chop moves under 1.5 hits of 1,000: 3 in 4.
