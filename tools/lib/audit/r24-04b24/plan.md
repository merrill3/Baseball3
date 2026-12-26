# 4b24: contact's leftovers: the plan and the numbers I expect
*Dec 26, 2026; Claude's defaults. Report: `state.md` 520. Copy: this commit's `js/` with `lever24.py`; levers off it plays `js/` ball for ball (104 to 107), only a glanced foul also carries a launch angle.*

**The recorder (item 1), today's game on 104 to 107, now counted as MLB counts:** level fouls 16.7 in 100 swings (MLB 19.1; soft ones 6.0 against 11.6), over 50 degrees 14.2 (8.3), under -20 8.5 (6.0); MLB's other 4.6 have no angle. For 5 points fewer misses level fouls **+1.08, already MLB's +1.02**; the others +1.19 (MLB +.16). So what is wrong with saved misses is only the steep fouls.

**The edge (item 2), `SWING.hit.draw`:** past `from` inches off centre, the way to the rim is squeezed by the hitter's own Contact spread against the average's, to a power. By arithmetic on 87,000 kept swings (`capture.js`, `bench.js`, Contact 10 points up and down, same draws): from .6 in overpays (exit speed's low end +1.5 mph), from 1.2 in it doesn't.

**Harder swings (item 3), `SWING.hard`:** MLB pays in full to about 2 mph over a hitter's own usual, then almost nothing (`hard24.py`: the 75th percentile from +4 to +7 mph gains .3 mph, ours 3.5). So a soft ceiling, and the top speed 1.4 % up to hold the average.

## Arm c1, told before playing (104 to 107)
| | Today | Gate | I expect |
|---|---|---|---|
| Saved misses put in play | 55 % | 70-84 | 79 |
| Level fouls; others, for 5 fewer misses | +1.08; +1.19 | .6-1.4; -.3-.6 | +1.3; -.2 |
| Best fifth's strikeouts | 16.6 % | 13.3-15.0 | 15.4: out |
| Exit speed for 5 fewer misses, bat speed held; 95th | +.06; -.02 | -.4-.1; .1 | -.15; 0 |
| Swinging harder | 1.25 | .88-1.10 | 1.04 |
| Homers a team and game | 1.17 | 1.104-1.185 | 1.14 |
| Doubles | 1.535 | 1.516-1.642 | 1.53 |

**c1 played:** saved misses in play 71 %, level +1.03, others +.42, exit speed -.07, 95th -.06, harder swings 1.04: all in. **The best fifth strikes out 16.1 %: out** (told 15.4). And ten points of Contact add only .0038 to the average (`worth.sh`, 114,000 plate appearances; today .0063; MLB's exchange rate .0058): the saved balls are too poor.
**Where the best fifth's 2.2 points sit** (`kparts.py`, one part at a time given MLB's): their own misses 1.2, what they put in play 1.3, two-strike swings and takes .35. The edge owns only the second.

## Arm f1 (the edge from .8 in, power 1.5), told before playing
From four edges played on the same plate appearances (power falls as the start moves in): average +.0038 (1.2 in), +.0047 (.9), +.0077 (.6), +.0112 (.3). f1 sits where MLB's rate is.
In play 74 % (bench 76 less what seasons took off c1), level +1.25, others 0 to +.2, exit speed -.05 to +.05, 95th -.05, harder swings 1.04, the best fifth 15.9 to 16.1 % (out), ten points of Contact +.0058; homers 1.15, doubles 1.53, hits on grounders .260.

**f1 played:** in play 73 %, others -.15, harder swings 1.05: in. **Out: level fouls +1.49 (1.4), homers 1.089 (1.104), hits on grounders .2630 (.2633), the best fifth 16.3 %.** The exit-speed curve is .5 x MLB's own spread (today 1.3), 15 curves over 4 x (today 14 on these seasons). Cause of the homers: hitters' Contact spreads average 1.06 times the 50's, so a squeeze set at 50 loosens the league: more fouls, fewer balls in play.
So the squeeze gets the league's own middle (`draw.mid`), and the ceiling starts at 2.0 mph.

## Arm i1 (from .8, power 1.3, middle 1.055; ceiling from 2.0; top 1.036), told before playing
In play 72 %, level +1.35, others 0, exit speed for the bat speed +.05, 95th 0, harder swings 1.07, the best fifth 16.0 % (out), ten points of Contact +.0055; homers 1.13, doubles 1.56, triples .148, hits on grounders .264, strikeouts 22.6, 13 or 14 curves over 4 x.

**i1 played:** on 104 to 107 everything in but the best fifth (16.2 %); 12 of 66 curves over 4 x; ten points of Contact +.0075. **On 333 to 340 exit speed +.15 (gate +.1) and triples .1521 (.1513) are out by a hair;** in play 74 %, level +1.36, others -.04, homers 1.141, doubles 1.582.

## Arm k1 (from 1.0, power 1.9, middle 1.055; ceiling from 2.1; top 1.033), told before playing (333 to 340)
In play 74 %, level +1.35, others 0, exit speed +.05, 95th -.05, harder swings 1.06, the best fifth 15.9 % (out), ten points of Contact +.005 to +.006; homers 1.12, doubles 1.56, triples .149, hits on grounders .265. It is the last arm unless it misses something it can mend.

**k1 played (333 to 340):** in play 71 %, level +1.40 (on the gate's edge), others +.03, exit speed +.06, 95th -.07, harder swings 1.06, the best fifth 15.9 % (out); doubles 1.562, triples .148, hits on grounders .2644. **Homers 1.094 are out** (1.104): the top speed went .3 % too low. Ten points of Contact: average +.0057 (MLB +.0058), hits a ball hit -.0038 (-.0043), strikeouts -2.34 (-2.44): MLB's exchange rate on all three.

## Arm m1, the last: k1 with the top at 1.035; whole curves on 104 to 106, then judged ONCE on 341 to 344
Told: homers 1.12 (four seasons: give or take .02), doubles 1.57, triples .149 to .151, hits on grounders .265, MLB's hitters on our balls 32.2, runs 4.40; in play 72 %, level +1.35 to +1.45 (could fall either side of 1.4), others 0, exit speed +.05, 95th -.07, harder swings 1.06, the best fifth 15.9 % (out); 12 to 14 curves over 4 x. Nothing is fitted after 341 to 344.

**m1 played.** Whole curves (104 to 106): typical 2.0 x, 13 of 66 over 4 x (today's game on the same seasons 2.1, 14). **Judged on 341 to 344:** in as told, except triples .1521 (told .149 to .151; gate .1513), level fouls +1.43 (gate 1.4) and the best fifth 15.8 % (told out). Homers 1.144 (told 1.12), doubles 1.595 (1.57), exit speed -.04 (+.05).
**Corrected:** "MLB's exchange rate on all three" was k1's luck. m1's edge is the same and read +.0041, and +.0046 on a second sample (MLB +.0058, today +.0056 to +.0063).
**Also tried:** giving glanced fouls the collision's own speed (`foulspeed.js`): the level ones get faster (middle 94 at 30 to 50 degrees, MLB 75), so no.
