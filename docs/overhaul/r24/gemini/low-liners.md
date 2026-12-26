You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: low, firm balls hit at 0 to 6 degrees that bounce once in front of the infielders. I need your web search and your knowledge of ball-and-ground physics and of infield play, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
In MLB, the chance of a hit climbs steadily with launch angle from -25 to +10 degrees. In mine it is right up to about 0, then stays flat until about 4, so balls at 0 to 6 degrees become hits 4 to 6 times too seldom per 100, most of all at 88 to 95 mph.

=== DATA ===
MLB: Statcast 2025, 69,980 balls in play from -40 to 20 degrees, bunts out (home runs count as hits). Simulator: about 27,000 balls between average teams. "+-" is my simulator's one-sigma error.

A) Hits per 100 balls in play, by launch angle slice and exit speed
slice starts at      -25  -15  -10   -6   -3    0    2    4    6    8   10   13
70-80 mph    MLB       5    5    5   10   11   15   16   28   28   31   39   63
             Sim      11    7    6    6   11   12   12   19   17   29   56   64   (+-4)
80-88        MLB       6   11   10   15   19   24   29   34   43   40   61   92
             Sim       4    5    8   13   17   17   28   29   36   51   60   91   (+-4)
88-95        MLB      10   16   20   21   29   42   44   48   54   56   80   93
             Sim       5    5   12   21   33   42   35   37   53   64   84   94   (+-3.4)
95-102       MLB      14   21   26   32   38   46   48   55   61   70   90   78
             Sim       6    8   17   31   41   49   41   51   64   71   90   78   (+-2.6)
102+         MLB      14   30   32   38   44   54   58   62   68   79   91   68
             Sim      13   16   29   40   48   51   52   60   70   79   93   70   (+-2.4)
All, weighed to the simulator's exit speeds:
             MLB     8.3 15.7 20.2 25.3 30.7 39.1 42.2 50.4 53.7 60.8 76.2 75.3
             Sim     9.9  8.4 15.5 23.8 33.4 38.6 36.7 43.6 53.3 62.7 79.9 76.6
Share of balls in each slice: the same within half a point, so the mix of balls is not the cause.
Second gap, maybe related: hard balls hit straight into the ground (-15 to -10 degrees, 88+ mph) are hits 5 to 16 per 100 in mine, 16 to 30 in MLB.

B) Balls at 0 to 7 degrees: who gets them (per 100 such balls; MLB 2024-25, 27,189 balls; simulator before the two fixes below, 14,978 balls)
                        P    1B    2B    3B    SS | LF    CF    RF
Fielded for an out MLB  1.7  7.8  17.2  11.1  17.4
                   Sim  2.3  9.6  16.2  12.5  17.6
Hit, first touched MLB  0.9  0.8   1.3   1.5   2.1 | 13.1  11.0  14.1
                   Sim  0.2  0.8   1.8   1.3   2.2 | 12.5  12.1  10.9
Errors: MLB 1.3, Sim 1.4. Caught on the fly by infielders: MLB 4.1, Sim 5.0. Extra-base hits, share of hits: 12.3 and 11.9.

C) The same balls by feet from home to the first bounce (computed the same way for both)
feet            0-60  60-75  75-90 90-100 100-110 110-120 120-130 130-145 145-165 165+
hits MLB        21.1   36.8   40.0   43.0    44.4    49.4    52.7    58.0    61.8  65.2
hits Sim        14.3   31.0   36.0   35.2    39.5    43.9    48.8    57.3    64.3  68.4
So every ball that bounces in front of the infielders is fielded too often, and it isn't special to short hops at their feet. Balls that bounce behind them are about right.

D) Where the first bounce is (median feet, MLB = Statcast's hit_distance_sc; mine = my flight on the same balls, each from its own contact height)
launch            -13   -9   -5   -2    0    2    4    6    8   10
88-95 mph  MLB     10   14   21   33   45   55   77  100  128  156
           Sim     11   16   23   36   46   55   76   99  126  155
102+       MLB      9   14   22   35   51   65   90  120  154  194
           Sim     12   15   24   38   51   62   87  119  153  191
So the ball in the air is right. The gap begins at the first bounce.

E) My ball when it reaches 130 feet from home (where infielders stand): seconds after contact / mph over the ground / height in feet
launch       -12          -8          -4          0           2           4           6           8
84 mph   2.10 27 0    2.00 30 0   1.70 39 0   1.55 44 0   1.50 44 0   1.45 44 0   1.35 42 0   1.26 47 .7
92       1.85 33 0    1.75 37 0   1.45 48 0   1.35 53 0   1.30 52 0   1.25 50 0   1.20 54 .2  1.16 58 .3
100      1.65 39 0    1.55 43 0   1.30 55 0   1.20 60 0   1.20 58 0   1.15 56 0   1.06 60 .6  1.06 77 2.3
108      1.45 44 0    1.40 50 0   1.20 61 0   1.10 66 0   1.05 65 0   1.00 68 .1  0.96 71 .2  0.96 84 5.1
Height 0 means it is already ROLLING: after one hop my ball stays on the ground. From 0 to 6 degrees it arrives barely sooner and no faster, because a ball falling from higher loses more speed at the bounce.

=== HOW THE SIMULATOR WORKS ===
1. Flight: gravity, drag, and lift from spin. A ball hit at 2 degrees carries topspin that pulls it down (this fits table D).
2. Bounce: the ball keeps 33% of its downward speed as upward speed. Its forward speed drops by 1.07 x 1.33 x the downward speed, but never by more than 28% in one bounce. Spin is NOT used at the bounce. One ground for all (no dirt against grass, no turf).
   Example, 100 mph at 4 degrees: falls at about 20 ft/s, loses about 27 ft/s of 135.
3. When the upward speed after a bounce is under 4 ft/s, it rolls, slowing by 17 ft/s each second.
   The 1.07 is a fitted number, not a measured one. It was fitted before topspin was added to the flight.
4. Infielders stand at MLB's average spots (about 114-153 ft from home), with 7.5 ft of random spread. They react after 0.22-0.28 s, then run. They get a ball within 4.4 ft of their body, or 4 ft more with a dive.
5. A ball that reaches a glove gets by or is knocked down with chance 0.285 x (mph at the glove / 80) squared, half by, half down. How it hops doesn't matter: a short hop, an in-between hop and a roller are equally easy.
6. The pitcher stands in the middle and can field, but a ball rarely glances off the pitcher.

=== WHAT I ALREADY RULED OUT OR FIXED ===
- Flight and contact height: fixed, table D. (Table A already includes the fix.)
- Topspin was missing below 0 degrees: fixed; it brought -6 to 0 degrees from 27 and 35 hits to 24 and 33 (MLB 25 and 31), but didn't help 0 to 6.
- Less friction at every bounce (1.07 to 0.8): 0 to 6 degrees rises by about 4 to 5, but -10 to 0 becomes far too good (22, 32, 37). One friction for all doesn't work.
- The fielders' overall quality: -10 to 0 degrees is close to right.
- Batted-ball direction: Statcast's hit coordinates show where the ball was picked up, so I can't check the true spray angle of low balls.

=== QUESTIONS, IN ORDER ===
Q1 (most important). What really happens to a baseball that lands at a shallow angle (5 to 15 degrees) at 80 to 140 ft/s on infield grass and on infield dirt? I want published numbers: share of the downward speed returned, forward speed lost, and how both change with the angle, the speed and incoming topspin (about 500 to 2,500 rpm). Does topspin cut the loss, and by how much? If baseball has no data, use cricket, golf, tennis or softball ground-impact studies, and say how far they carry over.
Q2. Is it realistic that such a ball rolls right after its first bounce? How high and how many hops does a 95 mph, 3 degree ball make before an infielder at 130 to 150 feet? What does it do on grass, and then at the edge of the dirt?
Q3. How much harder are hops for infielders? Look for data or good coaching and scouting work on clean-fielding rates for short hops, in-between hops, long hops and rollers, and by speed at the glove (Statcast infield Outs Above Average inputs, Sports Info Solutions, academic work).
Q4. How often does a ball at 0 to 7 degrees glance off the pitcher, and how often is it a hit then?
Q5. Do the hits at -15 to -10 degrees (hard choppers) have the same cause, or another one?
Q6. Rank the explanations for table A: (a) too much speed lost at the first bounce of a flat ball with topspin, (b) hops that infielders don't handle, (c) grass against dirt, (d) deflections off the pitcher, (e) positioning or reading the ball late, (f) something I missed. Which single rule would you change first, and what should tables A and E look like afterward?

=== HOW TO ANSWER ===
- Mark each claim SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Give each explanation a rough probability.
- For your top two, give a test on public Statcast columns (name them) with the result you predict in numbers and the result that would prove you wrong.
- Think in whole distributions, not averages: say which cells of table A your explanation moves, and which it must NOT move.
- Watch for selection effects: Statcast shows only balls put in play by players good enough to be there, and hit_location only says who touched the ball first.
- If nobody has measured something, say so plainly. That helps me.
- Don't write code. Answer Q1 and Q2 fully first. If you run out of room, stop there and I'll ask for the rest.
