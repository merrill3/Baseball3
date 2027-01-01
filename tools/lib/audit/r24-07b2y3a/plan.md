# Step 7b2y3a (report 729): the errors' rest, on paper. The plan, pushed before any row is read (Jan 1, 2027)
Measuring only. NO VERDICT, no lever, no fit, no new arm. Seasons 631 to 634 (spent). Checksums shown on the repository and on the scratch copy with the recorder writing: off `7aa3cff8`, joined `6f906e00`, all checks passed.

## What was known before (read for this plan, so my told lines lean on it)
645 and 645a counted MLB's errors by the official codes and ours on an older arm; 707 and 716 on low balls by Savant's words. What is new here: the joined arm, today's game beside it, one table of every kind with bunts and the plays without a ball in play, the gap in reached on error by kind, the cost split, and the 176 against 256.

## Where the code makes an error (read whole)
| Kind | Where | Chance | What it gives |
|---|---|---|---|
| Fumble, levers off | `groundBall`, `E.ground` | x Hands, x `hard` on a dive | `errorPlay`: the batter first, second 25 of 100; every runner exactly one base |
| Fumble, joined | `groundBall`, `BALL.misplay` | the ball is held up; if the batter beats the late throw and would have been out, an error by a share, else a single | the play's own ends; no extra base |
| Wild throw | `groundBall`, `wildAt` | by length (`ERR.far` on joined), Hands, pitcher near home | `errorPlay`, as above |
| The feed to second (joined only) | `BALL.two.fail`, `two.err` | shares; the man's own or the bag's | everyone safe; runner past second and batter to second by shares |
| The relay | the turn, `ERR.adv` x `advIn` x Hands | one chance | the first out stands; all others one base more |
| The throw behind (first base, then second: `back1`) | none | **no error possible** | |
| Drop in the air | `caughtBall`, `E.fly` x Hands, only if he has .35 s or more to spare | one chance for everyone | `droppedBall`: outfield, batter to second 35 of 100, runners two from second or third; over foul ground a foul |
| On a hit | `hit`, `E.adv` x Hands, **outfielders only** | one chance for every hit, nobody on or not | all exactly one base more, any throw dropped |
| Steal throw, pickoff throw, interference | `game.js` | flat chances | one base |
The play checker (`gamecheck.js` 124 to 140) refuses: an error on a hit by anyone but an outfielder; an advance-only error of more than one base or that moved nobody; one on a hit whose batter isn't exactly one base past it (but at a walk-off); one on any play but a hit or a force.

## The ruler, both sides alike
- **Error of record:** MLB's official codes (Retrosheet's mirror) joined to Savant's balls in play by 645's join; ours from the play's own marks. One play counts once, by its first error.
- **Lost the out** = an error, not a hit, nobody out on the play. **On a hit**, **on an out** (the relay, other) = the rest. **Reached** = the batter charged as on by the error (ours: code E).
- **The ball:** launch angle under 10 ground, to 25 line, to 50 fly, above pop; no angle, the code's letter. Bunts apart (ours has none).
- **What it was:** fumble, wild throw, missed catch, drop (an F code at 10 degrees up), feed to second (ours; MLB's first-out errors on a man ahead of the batter stand beside it), on a hit, relay, pickoff, steal throw, foul drop.
- **Bases:** moved beyond the least an error must give (batter to first, forced men one base, others none).
- **Year error:** the larger of the plays' own and the years' spread over root of their number.
## Readers
| Part | Script | Source |
|---|---|---|
| proof, 1 | `part1.py` | `lib729.py`: 645's `parse`, bunts kept; `retro.pkl` for the plays without a ball in play |
| 176 and 256 | `part1.py` | the same rows cut step by step: all, bunts out, catcher out, low only, Coors out, then 707's word count for the feed |
| 2 | `part2.py` | 645's join to Savant's tracked plays (feet, catch chance); ours from the recorder; hang: ours only if Savant's file has none |
| 3, 4 | `part3.py` | codes by kind, by man, who was on, bases |
| 5 | `part5.py` | the same MLB run table for both sides; baseline an out on the same kind of ball with the same bases and outs. Split: who is on (MLB's price at ours' bases and outs with the least bases), bases given (the rest of the state), what follows (runs in fact to the half's end less the table) |
Nothing is fitted; the sizes in part 6 are sums of counts.
Proof printed first by every reader: balls in play a game, ours and MLB's. Output only in this folder's `out/`. Counts only; no play text, name or raw row.

## Told beforehand (mine, each with odds)
1. 176 and 256 are the same plays through different doors: cut by cut they meet within 15 a season. 3 in 5.
2. Drops in the air are under a third of the gap in reached on error (against the architect's line 1). 7 in 10.
3. The wild throw and missed catch together are the largest piece of that gap. 1 in 2.
4. Our outfielders' errors on hits are at least 1.6 times MLB's count (against the architect's line 2). 3 in 4.
5. In the cost gap, bases given are over half; what follows is under .05 runs either way. 3 in 5.
6. Our relay errors are within 20 a season of MLB's turn. 1 in 2.
