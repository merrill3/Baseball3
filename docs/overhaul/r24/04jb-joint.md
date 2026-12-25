# R2.4, the joint build, packet 1: one contact, one flight, on a copy (the brief)

*Dec 25, 2026; the architect, session 3; Claude's defaults under the owner's choices in 510c. Packet 1 finds the point on a copy; nothing goes into `js/`. Report 512. Packet 2 puts it into the game.*

**The question:** with pop-ups' speed mended and balls carrying as MLB's do, does one point hold the season's totals *and* the whole curves?
**Starts from:** `tools/lib/audit/r24-04b15e/arms/p4.json` (511b; it was `p3`) and its copy chain (`lever15e.py`, then `lever15f.py`). **Read:** `state.md` 511a, 511, 510c, 510b, 510a point 4, 507 and 508 (the bend and the fielders).

## Do, in this order (branch `claude/r24-04jb-1`)
1. **Speed kept near the edge.** Pop-ups past 60 degrees come off at 60 to 75 mph, MLB's at 80 to 84 (`r24arch/evbylaunch.py`). Refit the loss with how far off the center the ball is met, on MLB's exit speed by launch less the bat's angle: the 5th, 25th, 50th, 75th and 95th, not the average. One curve for all types. **Look at how far a glancing ball turns too** (511 part 3, 511b): MLB's soft fouls at 10 to 50 degrees leave at .70 to .86 of the pitch's speed, ours under .70 and mostly at 50 to 90. See whether the chance can shrink, and whether `over` or `near.loss` can then go.
2. **The law of flight** (`r24arch/flightlaw.py`, `flightlaw.js`), with the bend in: drag falling with speed by a power of about .3 to .4, lift by speed to the power 1.5 and not 2. Fit on MLB's flies *and* liners (10 degrees up; 507's cells), on two years, tested on the third.
   - a mile an hour worth MLB's 4.5 to 5.0 ft by side; carry at 100 mph and 28 degrees by five sides, other line to pull line: 351, 367, 385, 386, 373 (corrected: the pull gap is level with center).
   - like balls' spread: the game's part stays (4.9 ft). The ball's own part grows with exit speed (11.3, 12.2, 13.6, 15.5 ft from 88 mph up by sixes) and toward the pull line (11 to 15). Split it between backspin and the ball's own drag, so that both hold.
   - **The fences (added, 511c):** every park's gaps in by about 7 ft at 26 degrees, easing to nothing by 12 and 38; center about 2 ft out. On the copy, before the first played arm.
3. **Told first:** homers and doubles for 100 fair balls, by side. Expected numbers in `plan.md` before each arm is played. Then 901 to 904.
4. **One refit each, only if needed:** the infield (`hot`, `onRun`), then outfielders' spots for doubles. Then 905 to 908 once.

## Gates
- **Totals:** runs 4.35 to 4.54, homers 1.104 to 1.185, doubles 1.516 to 1.642, triples .1225 to .1513, hits on grounders .2633 to .2741.
- **Whole curves** on 104 to 106 (`r24arch/ec.sh`, then `whole.py --where`, beside today's game and `g7`): typical x 2.1 or less; 12 or fewer over 4 x; none worse than today's game by more than 1 x. Pop-ups' exit speed under 4 x.
- **Homers for 100 balls at 20 to 35 degrees** by four sides, each within 15 % of what MLB's own balls give through the same flight and field (511c), with MLB's numbers shown beside them (7.5, 10.8, 31.2, 42.5).
- **Carry:** the four numbers in item 2, each within 1 ft (a mile an hour: within .3).
- **What 511 holds stays:** the miss by inch and type, both 50+ gates, launch by height, direction's gap.
- **Shown, not gates:** strikeouts and misses by type (unless clearly worse than today's game), BABIP by kind, doubles by line, balls under 60 mph, hard flies pulled, direction by thirds of the plate (my own fit says 12.3 degrees a foot inside, the rule 7.7), game time, fouls by exit speed (511 part 3).

**Stop and write to me early** if items 1 and 2 are fitted and doubles or homers told can't reach their gates, or if two gates can't both hold. Say which side of the choice is right on the whole curves. Don't take a point between two arms to hit a total.
**Not here:** aim, swings by height, whiffs, Velocity, ratings, `js/`.
**Seasons:** 353 to 400, 425 to 472 and 505 up stay unplayed. Never Montreal's park.
**The report:** verdict first, with the whole-curve table in it; what failed; numbers in and out; defaults; what isn't verified; the next prompt. Short and plain. No model names.
