# Step 7b2y3b (report 730): errors on hits, built behind one lever, off. The plan, pushed before `js/` is touched (Jan 1, 2027)
A build, first try. NO VERDICT. Seasons 631 to 634 (spent). Base `7aa3cff8` off, `6f906e00` joined; both must hold with the lever null.

## The code as it is (read whole)
- **`ball.js` `hit()`**: after the runners' and the batter's plans, one draw at `ERR.adv` x Hands if an outfielder has the ball and the batter isn't going home. It adds one base to the batter and every runner, drops the throw, keeps the hit's code. No infielder, no second base, no look at who is on.
- **`groundBall()`**: `1B` comes when the throw doesn't get the batter. No error can follow it. `knocked()` (today's game only) is the other infield hit, and `hit()` itself when an infielder or the pitcher picks up a low ball.
- **The relay and the failed feed** carry `err` too, on a fielder's choice. Not touched; `ERR.adv` stays the relay's chance.
- **`game.js`**: `finishPlay` copies `err { pos, bases, adv, scored }` into the log as `{ pos, bases, r }`; runs in `scored` drive in nobody; `earnedStep` takes `bases` off every runner named, one number for all.
- **`gamecheck.js` 120 to 145**: refuses an infielder on a hit, `bases` not 1, nobody moved, a batter not one base past the hit.

## The form
`ERR.onHit`, null by default. With it set, `ERR.adv` no longer speaks on hits.
1. **Outfielder, one draw a hit:** misplay by hit and nobody or somebody on (`miss`); throw by hit and outs, only with somebody on (`toss`). x Hands, as every error is (the mean Hands by position on hits is 1.00 to 1.04, so it doesn't move the level).
2. **Infielder, pitcher, catcher** (`inf`, `on`): after an infield hit on the ground (launch under 10 degrees, as MLB's count), a chance by man x one factor with somebody on. The two margins are held together by raking MLB's own twelve cells. *A chance per infield hit, not per throw: nobody has measured how often MLB's man throws.*
3. **The bases** (`bat`, `run`): first how many the batter takes past the hit (0 to 3), by kind, hit, and whether a runner could still move; if the batter stays, a runner must have moved. Then each runner from the last to the first: none, one or two past where the play left them, by kind and by whether the batter went. Nobody passes: a man behind pushes the one ahead. Each mover's own bases go into the log (`n`), and the earned-run rule takes off each man's own.
4. **Charged** to the man who had the ball. The hit stands. An error drops any throw for an out on the play, as today.
5. **The checker:** anyone on the field may be charged on a hit; one to three bases a man; the batter may stay or take more than one. It still refuses an error that moved nobody, a charge to no fielder, and bases that don't match where men ended. With no `n` in the log the old rules stand.

## The shares and where each comes from (`shares.py`, `out/shares.txt`; the arm is written by the script, no number typed)
729's tables hold the margins. **Four things weren't there, so MLB's plays were counted again the same way** (729's fetch made afresh; its `mlb729.txt` came out the same, line for line): misplays by hit AND who is on; throws by hit AND outs; the catcher's (16 of 103; the brief's list has five men); who moves and how far.
- **Batter:** seen exactly (end less the hit).
- **Runner:** the code doesn't say where a runner would have stopped. So: where men end on error plays beside where men end on the same hit, bases and outs with no error, matched in order. *This is a reading, not a count:* it is the least movement that turns one into the other.
- **Found on the way, and built in as conditions:** the batter stays on 7 of 100 throws after a single but 49 after a double; and can only stay if somebody else could move.
- **With nobody on, MLB has .7 throws of 1,000** (11 a season). The brief says only with a man on, so they are left out. **Said, not hidden.**

## Not built
The 46 a season by infielders, pitcher and catcher that aren't their own throw on a ground-ball hit (39 of all 222 are on balls an outfielder had first); those 11 throws.

## Told beforehand (mine)
1. Off and joined hold at the first full try: 9 in 10. 2. y1's errors on hits by kind come within two errors of MLB's rate at every input margin: 2 in 3 (the infield's by man is the likely miss). 3. Bases beyond the hit within .15 of 1.38, 1.81 and 1.37: 3 in 5; misplays likeliest off. 4. Infield errors a season land under MLB's 176 (our ground-ball infield hits are 3,328 for 3,828): 3 in 4. 5. Runs a team-game move by under .02: 4 in 5 (four seasons' luck is about .03 by itself).
