# 7b2f18 (683): told before any row was read (Dec 30, 2026)
Brief: `docs/overhaul/r24/07b2f18-pitcher-reach.md`. A part on 7b2f17's scratch copy, base `t3e`; nothing in `js/` or `tools/tests`; seasons 631 to 634, spent. Seeds 687 to 690 are not played. At most two rounds. *Seen before this was written: the brief, 681, 681a, and the copy's `ball.js` (`reachT0`, `sideways`, `hot`, `after`, `infieldStop`, `firstStop`, `playOut`). No row of this step.*

## What the code does (read whole)
- **`firstStop`:** each of six men (pitcher, catcher, four infielders) is walked along the ball's path to the first point where the ball comes no sooner than he does. Seconds he needs: his first step (pitcher .51 s) plus the run less 4.4 ft of glove. **The man who can have it soonest has it.** The pitcher never dives, and neither does the catcher, who stops at 40 ft.
- **`BALL.after.P` = [.05, 1]:** .05 s later off the mark, a foot to the side counts one. It says whether he has a ball, never when: when is by his own legs. So a ball in the glove's reach at the spot he stands is his if it takes .56 s to get there.
- **A ball nobody reaches before it stops** goes to whoever gets there first by his own legs; `after` and `yield` don't act there.
- **`hot`:** a ball he has can still go by the glove, by the seconds he had (at most 17 of 100, .66 of those by). Then whoever is behind may have it.
- **A low liner that lands past 40 ft** goes through `bestCatch` first, with his own legs: `after` and `yield` don't act there, `hot` does.
- **His spot** is scattered 7.5 ft each way (`BALL.spot.inf.P`), a wide scatter for one man who always lands in one place.

## The lever table
| Lever | Pinned by (one measure) | Where it acts |
|---|---|---|
| `BALL.after.P[0]`, seconds later off the mark | hard balls (85 mph up, not chops) he touches first, of 1,000 low balls | which balls he gets to (`firstStop`). Not when, not what happens then, not scoring |
| `BALL.after.P[1]`, what a foot to the side counts | the share of his soft and hard balls that aren't chops met over 6 ft to the side of the mound's line | which balls he gets to |
| `BALL.quick.by.P`, his own balls by the glove | hard balls off him that an outfielder ends with | which balls he gets to, after he had them (`hot`); the ball goes on to the man behind |
| `BALL.way.yield`, seconds he gives way to another man who can have it too (below 0: he takes it though the other is sooner) | soft chops he touches first, of 1,000 low balls | which balls he gets to, by whose ball it is |
| `BALL.misplay.P.at` | level of hits and errors of 100 hard balls, chops in | what happens once he has it (`groundBall`) |
| `BALL.misplay.P.time` | their fall by the batter's seconds | what happens once he has it |
| `BALL.misplay.P.err` 0 | (a rule, kept) | how the play is scored |

**At most two of the first four are used,** chosen on part 1's counts and named here before fitting. The scatter of his spot isn't a lever of the brief's; if part 1 points at it, I say so.
**No conflict seen between the brief's table and what a lever does,** but one limit: none of the four knows a chop from another ball. Hard chops can only come down with the seconds they give him.

## The paper
`firstStop` is run again on the same balls under other lever values, with no draw, so the paper is the game's own rule and not a copy of it. Balls by the glove come from `hot`'s own chance.

## The rulers
- MLB's place is Savant's own (`hc_x`, `hc_y`), good to a few feet; a deflected ball may be marked where it was picked up. Side: feet between the mound's line and where the ball's line passes 55 ft from home, both sides together.
- Zones for soft chops, by where the ball is met: the plate (under 30 ft from home); the middle (past 30 ft, within 22 degrees of the mound's line); the lines (past 30 ft, wider).
- MLB doesn't give the seconds he had. Ours are given; MLB's are read through exit speed only.

## Told by me
1. Ours touches more than MLB's at 105 mph up as a share of balls within 4 ft of the line: 4 in 10. The excess of hard balls sits past 4 ft to the side more than within: 6 in 10.
2. Hard chops: he had over .8 s on most of them, so a later first step can't bring them to MLB's count: 7 in 10.
3. Soft chops he is short of: the catcher has more than MLB's: 5 in 10; third more than MLB's: 6 in 10.
4. A later first step that mends hard balls cuts soft chops by under 1 of 1,000: 7 in 10.
5. `yield` below 0 can bring soft chops to 40.7 on paper: 6 in 10; it also adds soft balls that aren't chops, which are over already: 8 in 10.
6. Two numbers leave at least one of the four kinds over .15 off: 7 in 10.
7. In play, hits and errors of 1,000 low balls 9.8 to 11.8: 5 in 10.
