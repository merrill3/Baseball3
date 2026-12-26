You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: which direction ground balls go. I need your web search and your baseball physics, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
The average direction and the overall spread of my ground balls match MLB, but the SHAPE doesn't. MLB's have a sharp peak 16 to 40 degrees to the pull side and few up the middle or right on the pull line. Mine are too flat: too many up the middle, too many on the pull line, too few in the peak. About 9.8% of my grounders would have to move. MLB's own seasons differ from each other by only 0.9%.

=== DATA ===
MLB: Statcast 2024, 2025, 2026, balls in play with launch angle under 10 degrees, bunts out (162,894). Simulator: three full seasons (166,001), read by the same script. Direction = atan2(hc_x - 126, 205 - hc_y), 0 = second base and center field, plus = pull side, about 45 = the line. In BOTH, it is where the ball was fielded, not where it left the bat.

A) Shape
            mean   SD    skew   middle   10th   25th   75th   90th percentile
MLB         12.9   21.8  -0.71  18.6    -21.8   -1.7   29.8   37.2
Simulator   12.4   22.1  -0.57  16.0    -20.4   -2.7   30.5   39.0

B) % of grounders in each 8-degree slice, opposite line on the left, pull line on the right
slice starts at    -48  -40  -32  -24  -16   -8    0    8   16   24   32   40
all          MLB   0.9  2.5  4.8  6.1  5.9  6.1  7.7 10.9 16.6 18.4 14.5  5.6
             Sim   1.4  2.6  3.7  5.2  6.5  8.5 10.0 12.1 13.4 14.2 14.1  8.4
righty bats  MLB   1.0  2.9  5.5  6.3  5.5  6.1  7.9 12.9 18.3 17.3 12.3  3.9
             Sim   1.4  2.6  3.8  5.1  6.6  8.6  9.9 12.1 13.3 14.2 14.1  8.2
lefty bats   MLB   0.8  2.0  4.0  5.9  6.5  6.0  7.5  8.3 14.3 19.7 17.3  7.6
             Sim   1.4  2.7  3.6  5.2  6.3  8.4 10.0 12.1 13.4 14.1 14.2  8.6
under 70 mph MLB   1.7  5.3  7.4  7.9  7.4  6.9  7.7 10.8 13.5 15.0 12.1  4.2
             Sim   2.6  5.0  5.5  6.6  7.5  8.2  9.5 10.9 11.3 12.4 12.8  7.6
70-85 mph    MLB   0.7  1.9  3.9  4.9  4.6  4.8  5.7 10.3 17.6 21.3 17.5  6.7
             Sim   1.6  2.8  3.6  4.7  5.8  7.0  9.2 11.3 13.3 15.4 15.8  9.6
95-105 mph   MLB   0.8  2.2  4.8  6.6  6.2  6.7  8.7 11.3 16.6 17.8 13.2  5.1
             Sim   0.9  1.9  3.3  4.9  6.6  9.5 10.8 13.1 13.9 14.1 13.4  7.7
outs only    MLB   0.4  1.9  3.8  5.5  6.6  6.4  5.3 11.3 19.4 18.8 15.7  5.0
             Sim   0.6  2.0  3.5  4.9  7.2  9.0  8.0 11.9 15.4 14.4 15.2  7.9
hits only    MLB   2.5  4.3  7.6  7.9  4.0  5.1 14.5  9.8  8.8 17.3 11.1  7.1
             Sim   3.7  4.4  4.6  6.0  4.3  7.1 15.7 12.6  7.6 13.4 11.0  9.7
The miss is about the same at every exit speed (8 to 12%) and every launch angle (9 to 11%).

C) MLB only: grounders by the bat's direction at contact (Statcast attack_direction, fifths, turned so plus = pull)
bat direction        mean   SD    past 40   between -16 and 8
most opposite       -11.3  18.8    0.3%     35.1%
second                8.2  16.3    0.9%     36.2%
middle (-6 to 0)     19.3  13.1    2.8%     14.2%
fourth (0 to 8)      26.0  12.5    7.6%      4.2%
most pulled          24.6  20.2   16.9%      7.9%
Correlation of attack_direction with ball direction: about .41 for righties, .33 for lefties (probably hurt by some wild readings).

D) Hitters differ more in MLB. Among hitters with 100+ grounders, the true spread (luck removed) of a hitter's average direction is 3.9 degrees in MLB and 1.6 in my simulator. Within one hitter the SD is 21.3 and 22.0.
Shape by hitter (same slices), least pulled fifth, middle fifth and most pulled fifth:
MLB low    1.5  3.8  7.3  8.4  6.9  7.2  8.3 12.3 16.2 14.8 10.0  3.3
MLB mid    0.8  2.3  4.4  5.9  6.1  6.2  8.1 10.9 16.7 18.9 14.5  5.5
MLB high   0.5  1.3  2.7  3.9  4.5  4.9  6.7  9.2 16.1 21.9 19.8  8.5
Sim mid    1.2  2.7  3.7  5.2  6.1  8.6  9.8 12.3 13.5 14.3 14.2  8.2
So even one typical group of hitters has the sharp peak in MLB and not in mine: mixing hitters is not the main cause.

E) By pitch type: mean direction, and % past 40 degrees
            four-seam    sinker      slider       changeup     curve
MLB         7.9, 4.2     9.4, 3.5    16.6, 6.7    16.8, 6.7    18.5, 8.8
Simulator   5.2, 5.0     8.9, 6.6    17.4, 10.4   16.0, 9.3    19.7, 12.0

=== HOW THE SIMULATOR SETS THE DIRECTION ===
1. Each swing meets the ball some inches out front of the hitter (early swings farther out, late swings deeper). The bat points about 3 degrees more to the pull side for each inch farther out front, plus random noise of about 5 degrees.
2. A pitch a foot more inside adds about 12 degrees of pull.
3. The barrel hangs below the hands: the bat's tilt averages 33 degrees (SD 5.5, 7 degrees flatter for each foot higher). A topped ball is therefore pushed to the pull side, by tan(tilt) times how far the collision turned it downward. A ball hit underneath goes the other way.
4. More noise: about 3 degrees, growing with that turn and with the exit speed lost to the mishit. All noise is a plain bell curve.
5. Balls past the foul lines are foul and not in the tables.
6. The infield then fields it. Average spots, nobody on, degrees from center (minus = left field side):
   righty batter: 3B -36.6, SS -18.5, 2B +10.0, 1B +29.6
   lefty batter:  3B -24.1, SS -4.7, 2B +19.6, 1B +37.9
   These come from MLB data. Hits per grounder match (.266 MLB, .260 mine).

=== WHAT I ALREADY KNOW ===
- Average direction, spread, exit speed, launch angle and hits on grounders are close to MLB. Please don't suggest general recalibration.
- Home plate at (126, 205) with 2.375 ft per unit fits MLB's caught balls best. An error of a foot moves infield balls by about a degree.

=== QUESTIONS, IN ORDER ===
Q1 (most important). What makes MLB's direction curve so peaked at 16 to 40 degrees, with so few balls between -16 and 8 and so few past 40? Rank the physical causes: how the bat turns through the hitting zone, bat tilt on topped balls, timing errors that aren't a bell curve, hitters aiming or adjusting the swing to the pitch's location, grounders near the pull line going foul, or something I've missed. For each, say which way it would change my table B.
Q2. How much could be an artifact of hc_x and hc_y? How are these coordinates recorded on infield plays: by a person, or from tracking? Is it where the ball was fielded, where the fielder stood at the start, or a spot on a drawing? Is there evidence that infield points are pulled toward the usual spots of the shortstop, second baseman and others?
Q3. Attack direction: what does Statcast's attack_direction measure exactly, what sign does it use, and how does it relate to the ball's horizontal launch angle in public research? What SD of horizontal launch angle is left when bat direction and bat tilt are known?
Q4. Is there any published HORIZONTAL LAUNCH ANGLE (off the bat, not where it was fielded) distribution for MLB grounders, by exit speed or pitch location?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For your top two in Q1 and for Q2, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
