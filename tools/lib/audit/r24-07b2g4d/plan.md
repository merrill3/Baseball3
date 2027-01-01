# 7b2g4d (report 737): plan, written before any new row was read. Measuring and a bench, NO VERDICT, no arm, nothing fitted, nothing in `js/`
**Arm:** `joined` (`6f906e00`, "all checks passed", shown) beside levers off (`7aa3cff8`, the same). Seasons 631 to 634 (spent), played again on a scratch copy (726's `reccopy.sh`, 728's and 731's recorder lines, then mine, `see737.sh`): recorder lines only, no draw, both checksums shown on it first. MLB 2024 to 2026: 731's balls in play, 734's fouls (Colorado out); MLB's pitches, swings and misses a game from the league's own team totals.

## Every route by which our swing can end in a foul (read whole: `pitch.js` resolve, `ball.js` inPlay, `game.js`)
| # | Route | Where |
|---|---|---|
| 1 | **Glanced:** a draw, by how far off center alone: fair with 1 / (1 + (miss / K)^p); K 1.53 inches, p 2.68 with the bat under; 1.68, 1.84 with it over | `hit.keep` |
| 2 | Leaves backward: the collision's launch is 90 degrees or more | `met.la` |
| 3 | Beaten down behind the plate: launch under 10, aimed over 90 degrees from center | `foulLine` |
| 4 | Uncaught in foul ground, or touched there first | `B3.ball.inPlay` |
| 5 | A foul fly dropped (an error; still a foul) | the same, `err` |
Not fouls: a foul fly caught is a ball in play (an out), in MLB's file too. We have no foul tips (MLB counts them as misses). A dropped bunt or a bunt foul, if the log has any, is counted apart.
**734's 80.3 and 29.7 are a game of `gametest.js 1000 7`, whose six kinds of game include quick games of 3 innings and 1: (4 x 9 + 3 + 1) / 6 = 6.7 innings a game.** So they can't be set beside MLB's 103.6. *Read in the code before any new row; part 0 counts it on whole seasons, by the log and by routes, which must agree.*

## The collision's terms, in order, and which read the depth
1. **Bat speed:** usual + swing's own draw, less what late, early, reaching and two strikes cost (`SWING.slow`). *Reads depth only through the timing (late = deep).* A swing 2 mph or more over usual pays .9 of the extra (`hard`).
2. **Depth:** from the timing (`depthMap`), by type, inside, height. `out0` feeds the place along; `meets` the bat's climb, direction and the pass over.
3. **Along the bat:** `spot` = 35.6 + .376 x (`out0` - 30) - 10.6 x feet inside - .6 x height + 5.9 x draw. **Near the hands** loses .117 x ((37.7 - spot) / 10)^1.82; **at the end** up to .384, a slope at 46.6 inches. *Reads depth.*
4. **Across the bat:** `place`: from the swing's own *where* miss, moved by the pass over: .19 at the end, .177 an inch past 42 out, and + .011 an inch; wider at the end. *Reads depth weakly.* Costs: `hit.off` .59 of what the collision loses against a square hit (^.73), and the topped ball's slip.
5. **The bat's climb:** .89 degree an inch. *Reads depth:* steeper out front, so the launch group a ball falls in and the line the two close on.
6. Not by depth: squareness of the hitter, the barrel's price, the noise (.5 mph).
7. **Which balls stay fair:** the glance (not depth) and the direction rule (depth, through the bat's direction).

## The bench (`coll737.js`)
The engine's own lines, **lifted from the copy's `pitch.js` by position, never retyped** (from `vb` to `evOf`), and its own `place`, called on the recorded inputs of each touched ball with its own draws. **Proof:** launch and exit speed given back ball for ball (largest gap .1 mph, .1 degree), and share 95 up and mean lost by band the same. If it fails, nothing of part 2 is read.
**Bands:** MLB's 10th, 30th, 50th, 70th, 90th depth of **fair low balls** (734's cuts), six bands, used for every launch group; deepest first. Under 10, 10 to 25, 25 up. Fair only (734's table) first; then fair and foul. Lost = 1 - exit speed / (1.23 bat speed + .2116 pitch speed), 0 to .7.
**Terms, one at a time** (the ball's foul or fair, and its depth, held; launch group read again):
| Variant | What is changed |
|---|---|
| A hands | the loss near the hands off |
| B end | the loss at the end off |
| C along by depth | `per` 0: the spot no longer moves with depth |
| D across by depth | the pass over and the wider bell off |
| E bat speed by timing | late and early cost off |
| F bat speed at MLB's | each ball's bat speed moved by MLB's less ours at its depth (inch by inch, all touched) |
| G climb by depth | `climb` at its value 30 inches out |
| H climb at MLB's | moved by MLB's less ours at its depth |
| I off center | `hit.off` 0; J slip off |
**How a miss is shared out:** the deep side's miss = mean of bands 2 and 3 less the middle-to-front (4 and 5), ours less MLB's; each term's share is how much of that slope it makes by itself. A term switched off moves the level too, so the **slope** counts, not the level. Terms needn't add up; the rest is printed.
**Is it the mix of pitches?** The same table, ours and MLB's, within fastballs of 90 up over the middle of the plate (within .5 foot side to side).

## Part 3
Bat speed by band: 10th, 50th, 90th; mph an inch over the middle three bands, all together and inside hitters (150 touched or more). Lost by band at held bat speed, pitch speed and turn (attack less launch, 5 degree bins): MLB and ours. The **squared-up** part is 1 - lost; exit speed's move by depth is split into the bat's speed and the rest.
## Part 1
Of 100 touched, foul, by exit speed (under 65, 65 to 75, 75 to 85, 85 to 95, 95 up) x launch group, and by depth band. Ours has an exit speed for every foul (a glanced ball's by the collision, without the noise); MLB's lack it on 12 of 100: printed without them, and with them spread as MLB's other fouls are. Ours low at 95 to 105 beside MLB's.
**Errors:** the larger of the count's and the seasons' (years').

## Told by me (before any row)
1. By the log our fouls are within 3 a game of MLB's: 7 in 10. 2. The bench gives every ball back: 9 in 10. 3. Ours falls out front because of the bat's end (B over half of the front side's miss): 1 in 2. 4. No single term carries half the deep side: 6 in 10. 5. In MLB, at a held bat speed and turn, most of depth's effect is gone: 1 in 2. 6. F (the bat's speed) moves the slope by under a quarter: 6 in 10.
