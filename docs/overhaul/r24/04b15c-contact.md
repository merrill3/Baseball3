# R2.4 step 4b15c: balls met off the centre, measured (the brief)

*Dec 25, 2026; the architect, session 3; Claude's default. It measures and plans; nothing goes into `js/`.*

**The question:** can one collision, MLB's own misses by height and a chance of fair that fades with the distance off the centre give launch angle, exit speed, spin, fouls and pop-ups together, in place of our separate rules?

**Starts from:** `g7` (`tools/lib/audit/r24-04b18b/arms/g7.json`; 508 part 8 has the commands). **Read:** 507e, 507f, 508 and 508a, 506g part 1, 507 part 2 (spin), 506e, the map's loose ends for 4b15c. Tools in `r24arch/`: `offset.py` (the collision, `out()`), `window.py`, `underover.py`, `heightslope.py`, `highcurve.py`, `data/timing/`.

**Known**
- MLB's bat drifts from over a low ball to under a high one by 1.25 to 2.0 in a foot, spread 1.5 to 2.0 in at every height (507f's table). Ours fits fastballs; curves are too steep (2.26, MLB 1.58), changeups and splitters too flat, sliders and sweepers a little.
- Launch by height is 1.5 to 5 times too steep in ours (curves 33 degrees a foot, MLB 7). With MLB's misses, a collision and a hard fair window of 1.4 in, all eight types come near MLB. But a hard window makes no pop-ups, and a plain bell-shaped fade makes some and steepens the slope again, most on curves.
- MLB's in-play balls met more than 2 in off: 0 to 6 %. Fouls: Savant gives over and under by height and type (`h-*-4.csv`).
- Our curves need almost no loss off the centre (x .39): a patch.
- The collision's exit speed has not been checked against MLB's. Do that first.

## Do (branch `claude/r24-04b15c-1`, report **509**)
1. **The collision against MLB,** by launch and offset: exit speed, launch, spin (507's). How far off is it past 1.5 in? State which constants are published and which fitted.
2. **What goes foul,** by arithmetic on MLB: chance of fair by distance off the centre, over and under apart, by timing if the data shows it. Fit fouls by over and under, launch by height, and pop-ups (50+ degrees) **together**, for all types with one set of numbers. **Expected numbers first.** If no single shape does it, say which two targets can't both hold, and stop there.
3. **Our misses to MLB's drift** by type from the Savant page. Misses by height and type must stay inside 505's gates.
4. **Put it in a copy** in place of `launchK`, the launch curves, `heightLA`, `offLoss`, `offPow`, `offUnder` and `near.loss` as far as it can. Count numbers before and after.
5. **Play it** on 901 to 904, then on 905 to 908 unseen.
6. **We swing at 46 % of curves at 3.2 to 3.6 ft (MLB 20).** Measure how much of the high-curve gap it makes. Mend it only if it is one number; else say what it needs.

**Gates for the arm:** 508's, none looser (`gates18b.py`); launch by height, each type within 3 degrees a foot of MLB; balls at 50+ degrees 9.8 to 10.8 % of balls in play (MLB 2025 10.3, `g7` 10.5: the number is right, the place is wrong), and within 5 points of MLB at each height of `highcurve.py`'s table for four-seamers, sliders, curves and changeups; fair balls under 60 mph under 5.0 % (MLB 2025 3.7, 2024 to 2026 4.3; `g7` 6.6); fouls hit over or under, off MLB by less than `r11`'s 8.0 (as in 506's reading); exit speed's average and its 95+ mph share within `rule2-1.json`. **Whole spreads, not only averages** (owner's rule): launch at the 10th, 25th, 50th, 75th and 90th by type and height.
**Not in this step:** which way weak grounders go (4b15d), the direction refit, game time, ratings' worth.
**Seasons:** loose leagues 901 up only. 353 to 400, 425 to 472 and everything from 505 up stay unplayed. Never Montreal's park.
**The report:** the verdict first, what failed next, defaults, what isn't verified, the next session's prompt. No model names. Commit and push after every part. Write to the architect early if two targets can't both hold.
