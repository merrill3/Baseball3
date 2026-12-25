# R2.4 step 4b23: out in front, and contact refitted on the new flight (the brief)

*Dec 25, 2026; the architect, session 3; Claude's defaults. On the copy only; nothing in `js/`. Report 516. The second port (517) takes it together with 514 and 515.*

**The question:** does one cause, what happens when a hitter is early or late, give MLB's launch and exit speed by how far out front the ball is met, and with it the hits our batted balls lack?
**Read:** `state.md` 515 and 515a, 513a, 512, 511; `r24arch/laevdepth.py` and `out/laevdepth.txt`, `evbydepth.py`. **Starts from:** `r24-04jb4/arms/h2.json` on its copy (flight and field stay as they are).

**What is wrong,** in one table (fair balls; the tenth met farthest out front, MLB / ours):
| | Median launch | Under -10 degrees | Over 50 | Exit speed, 10th, 50th, 90th |
|---|---|---|---|---|
| Fastballs | 25 / 32 | 9 / 7 % | 23 / 24 | 74 94 107 / 73 95 107 |
| Breaking | 15 / 28 | 22 / 13 | 15 / 21 | 56 77 99 / 59 90 104 |
| Changeups, splitters | 9 / 23 | 26 / 15 | 13 / 15 | 55 76 97 / 61 90 104 |

In MLB an early swing at a slow pitch rolls over it: softer, and lower again. Ours keeps lifting it and hits it hard. The deepest fifth is off the other way: fastballs met late pop up 6.2 % of the time, MLB 1.6.

## Do, in this order (branch `claude/r24-04b23-1`)
1. **The cause, on MLB's own swings.** The bat is as fast as ever there, so what is lost? Try: the miss over or under the ball and its spread (4b15e's measure) by depth; how far along the bat; the bat's own angle and direction; where the pitch is; two strikes. Read whole spreads. *Mind the ruler:* MLB's depth is inches from the hitter's body, ours the swing's time. Compare by ranks, inside one hitter where you can.
2. **One mechanism, few numbers,** for early and late together and for every pitch type: a type differs only through how early hitters are on it. It must work through timing, since mind games (10b) will fool hitters by timing.
3. **Then one refit of contact's launch and exit speed on the new flight,** all of it once. Totals told first, `plan.md`, then 901 to 904, then 104 to 106 for the whole curves, then **329 to 332** once (fitting seasons no arm of this chain has seen; 905 to 908 are spent).

## Gates
- By pitch kind and fifths of depth, tenths at the far end: median exit speed within 2 mph and median launch within 3 degrees; exit speed's 10th and 90th within 4; share pulled past 15 within 5 points.
- Launch as a whole, by eight bands, within .7 points; each type's average exit speed and launch as good as now.
- Hits MLB's hitters would get on our balls (`r24-04jb4/balls.py`) within .4 for 100 of MLB's 32.5.
- 512's totals (homers, doubles, triples, hits on grounders); whole curves: typical 2.1 x or less, 12 or fewer over 4 x, hitters' averages and hits on balls in play better than `q3`'s.
- The miss by inch and type (511) stays. Strikeouts read, not gated.
**Stop and write to me** if the cause needs a hitter's expectation to work (that is 10b's), or if launch by depth and direction can't both hold. Don't slow the fielders and don't touch the flight to reach a total.
**Not here:** whiffs, aim, what hitters expect, ratings. Seasons 353 to 400, 425 to 472 and 505 up stay unplayed; never Montreal's park.
**The report:** verdict first; the lever as a patch for the port; what failed; defaults; what isn't verified; next prompt. Short and plain. No model names.
