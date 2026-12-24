# 4b9, part 1: misses and fouls by place, MLB's and ours (no season played for this, nothing fitted yet)

**Verdict: the reach check says yes for both layers.** Misses: with room. Fouls: yes by type groups, tight on swings put in play; not by the pitch's speed and height alone.

## How it is read
- **MLB:** cache v2 (2024-26) and v3 (2021-23), hashes checked. `surf9.py` learns MLB's chance of a miss, and of a foul once met, from place, count, type, speed and movement, on 2024-25. **"At like places"** = ours less what MLB does with the very same pitch and count.
- **Is that ruler straight?** On MLB games it never saw it is off by at most 0.7 of a point on misses at every near place (far bands 2.1), 1.1 on fouls (`out/steady.txt`).
- **Which years, chosen before ours was looked at:** 2024-25. 2022-23 agree within 1 to 2 points a place; 2021 misses run about 1 higher; **2026 is another strike zone** (misses 2.6 lower everywhere), so it is left out. More years would add drift, not certainty.
- **Ours:** seeds 104 to 115, today's engine, 4.2 million swings, replayed with a hook that only writes down what each swing rested on. Seed 281 replayed that way equals the stored season in all 1,850 values.

## The table (ours less MLB, points; `out/ours.txt`)
| place | misses a swing: ours, MLB, gap | fouls of contact: ours, MLB, gap |
|---|---|---|
| inside, just off | 34.0, 18.7, **+15.3** | 61.4, 63.2, -1.7 |
| inside, just in | 20.1, 11.7, **+8.4** | 55.5, 52.8, +2.6 |
| outside, just off | 36.8, 30.9, **+5.9** | 53.4, 50.0, +3.4 |
| outside, just in | 21.2, 21.2, +0.1 | 50.3, 48.5, +1.9 |
| low, just off | 38.2, 39.6, -1.3 | 56.1, 51.6, +4.5 |
| low, just in | 21.3, 22.1, -0.8 | 51.8, 45.4, **+6.4** |
| high, just off | 34.4, 38.9, -4.5 | 56.7, 67.3, **-10.6** |
| high, just in | 20.9, 27.8, **-7.0** | 52.9, 61.6, **-8.8** |
| off two edges | 55.6, 68.0, **-12.4** | 60.5, 66.3, -5.8 |
| just inside a corner | 22.6, 29.7, **-7.2** | 53.2, 55.7, -2.5 |
| the middle | 13.1, 14.5, -1.4 | 48.2, 47.0, +1.2 |

By type, fouls of contact in the zone: four-seamers -3.3, sinkers +3.5, cutters +3.0, sliders +5.4, sweepers +1.9, curves +0.7, changeups +4.2, splitters +3.6. By strikes: fouls +2.2, +1.2, -1.1; misses -0.3, +0.1, +0.5.

(486 had the inside edge at +12 and low at -4 over wider bands and pitches not alike; the shape is the same.)

## The cause, and what only covers it
**Misses.**
- *Cause:* the engine reads one number, how far the ball is off the zone, the larger of the side's and the height's. So inside equals outside equals high, and a ball off two edges counts as off one. MLB's bats reach inside far better than outside, and lose most at the corners.
- *Only covers:* `reach` by type and the spread by strikes. They move every place together: `reach` at 0.9 and 1.1 leaves inside +20 and +11, off two edges -9 and -16.
- *Not reached by any lever here:* type by strikes. Our four-seamers are missed too often with no strikes and too seldom with two (+2.4, -2.1); breaking balls the other way (sliders -2.8, +4.1). Right on average only. Printed, for a later step.

**Fouls.**
- *Cause:* the share of the bat that sends the ball fair knows only the type's usual speed. In MLB, once place and count are known, the types still differ by 2.5 points on average; add the pitch's speed 2.0, its rise as well 1.0, its run as well 0.45, and little is left for the type's name (0.35). `out/why.txt`.
- *So the cause is speed, rise and run together,* and that is three numbers before strikes. Tried in the arithmetic, they bring the types only to 63 % of today's gap, not half: our core is one straight rule, MLB's bend. Groups of types do better with as many numbers, so the groups are a cover for rise and run. I say so rather than call them the cause.

## Can the engine get there? (`out/ends.txt`, `out/reach.txt`)
The arithmetic behind each swing is exact: played 24.85 % misses, worked out 24.90; fouls 51.48 and 51.54; every place within a few tenths.

**W, yes.** Each lever at its ends goes past MLB's on both sides: 0.4 ft nearer inside takes the inside edge from +15 to -1; a rounder corner takes two edges from -12 to 0. Best together (four edges, one corner radius): the average gap by place **4.08 to 1.26 to 1.75**, and no place farther than today by more than 1.3 points. A second shape (weights by direction, four numbers) reaches 1.68, but leaves the inside edge 3 to 5 points high.

**F, yes but tight.** Four numbers (three type groups, one for two strikes):
- fouls by type and zone **3.24 to 1.05**; swings in play by type and zone **2.38 to 1.10** (half is 1.19); by strikes 1.38 to 0.46.
- Cutters have no number of their own and stay 2 to 4 points off, no farther than today by more than half a point.

**Both together:** fouls by type 1.37, by strikes 0.48; in play by type **1.20**: right at the limit, because W moves misses on sinkers and cutters off the zone the wrong way.

## Two things the brief holds still that must move, or that clash
1. **The spread with none and one strike must move with two.** A nearer inside edge means fewer misses. To hold the total, either `reach` falls about 8 % (which changes how well every ball is hit: 1 % of reach was worth .0012 of BABIP in 4b8) or the spread rises in all three counts by about a tenth. The second leaves the hitting alone. The brief frees only `twoStrike`.
2. **Sinkers and cutters off the zone** (+0.1 and -2.7 today) go to about -3 and -5.5 when the places are mended: their right totals rest on wrong places. No lever in this packet frees that (it would take movement in the miss).
