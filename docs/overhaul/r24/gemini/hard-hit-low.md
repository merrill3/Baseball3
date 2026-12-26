You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: the hardest-hit balls leave the bat a few degrees too low. I need your web search and your baseball physics, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
For the same bat speed and pitch speed, MLB's hardest contact comes off at 5 to 10 degrees and gets weaker quickly below 0. Mine peaks anywhere from -10 to 5 and hardly gets weaker there, so too many of my 105+ mph balls are low. I found WHERE the gap is (the exit speed lost by launch angle, table C), but not WHY MLB's curve sits higher (table D).

=== DATA ===
MLB: Statcast 2024, 2025, 2026, bunts out. Simulator: three full 162-game seasons. Launch angles in whole degrees for both.

A) Fair balls, % in each launch angle slice, by exit speed
slice starts at        -90  -20  -10    0    5   10   15   20   25   30   40 | mean median SD
90-95 mph     MLB      6.5  8.9 11.3  6.0  6.2  6.4  6.8  7.1  7.1 12.6 21.1 | 17.7  18  25.6
              Sim      6.4  8.9 10.9  5.7  6.1  5.9  6.5  6.8  7.2 13.7 21.9 | 18.1  19  25.0
95-100        MLB      4.1  8.6 13.5  7.7  7.8  8.2  8.3  8.2  8.4 13.3 12.0 | 14.6  15  21.2
              Sim      3.9  8.3 12.8  7.2  7.6  7.9  8.1  8.1  7.9 13.9 14.1 | 15.6  16  21.2
100-105       MLB      3.0  6.6 13.9  9.7 10.7 10.4 10.4 10.3  8.8 11.2  5.1 | 12.3  13  17.3
              Sim      2.1  6.9 14.8  9.6 10.2 10.6 10.1  9.4  8.2 11.3  6.7 | 12.8  12  17.4
105-110       MLB      2.6  5.0 12.2 10.9 12.5 13.6 13.3 11.3  9.0  7.8  1.7 | 11.3  12  14.6
              Sim      1.2  5.9 15.6 11.9 13.2 12.9 11.7  9.3  7.1  7.9  3.3 | 10.9  10  14.9
110+          MLB      0.5  2.4 10.0 11.2 15.6 17.7 15.8 12.6  8.0  5.5  0.7 | 12.2  12  11.6
              Sim      0.7  4.4 16.3 11.3 12.9 14.5 12.7  9.9  7.3  7.3  2.6 | 11.2  11  14.0
So below 100 mph we match. From 105 up, mine are spread too wide: too many at -10 to 5 AND too many above 30, too few at 10 to 25.
Share of all fair balls at 105+: 9.3% MLB, 9.8% mine.

B) Only balls hit 105+ mph: median launch, and % below 5 degrees
                    MLB          Sim
Bat 71-74 mph      11, 32.7%     9, 38.1%
Bat 74-77          13, 27.3%    11, 33.9%
Bat 77-80          14, 24.9%    12, 30.2%
Bat 80+            15, 24.5%    14, 27.2%
Four-seam          14, 25.0%    11, 34.6%
Sinker              7, 43.8%     8, 41.4%
Slider             14, 25.0%    12, 28.0%
Sweeper            17, 15.3%    14, 22.4%
Curveball          15, 23.9%    14, 20.3%
Changeup           12, 27.9%    10, 34.5%
Pitch under 1.8 ft  6, 46.0%     8, 41.8%
1.8-2.2 ft         10, 35.8%     9, 38.0%
2.2-2.6 ft         12, 28.5%    10, 35.5%
2.6-3.0 ft         15, 20.9%    12, 31.6%
over 3.0 ft        17, 15.5%    14, 27.2%
So the gap is on high pitches and four-seamers, not on low pitches or sinkers.

C) Exit speed (mph) by launch angle, bat speed 71-75, pitch 90-96 mph (this is the table that shows where it is)
slice starts at       -30   -20   -10    -5     0     5    10    15    20    25    30    35   40-50
Median      MLB      90.5  94.7  96.9  98.4  99.9 100.4  99.5  99.4  98.3  97.1  95.9  93.9  91.3
            Sim      90.0  95.5  98.6 100.1 100.7 100.8 100.7  99.9  98.8  97.6  96.5  95.3  93.3
90th        MLB     102.9 104.1 105.6 106.3 106.9 107.3 107.1 106.8 106.1 105.3 103.9 102.9  99.7
percentile  Sim     102.5 106.5 108.0 108.1 108.1 108.1 107.9 107.5 106.9 105.9 104.7 103.4 101.6

D) MLB only: the launch angle at which contact is hardest, by the bat's attack angle and by the pitch
("Hardest" = top of a parabola through the 85th percentile, by 5-degree slices, of exit speed / (1.2242 x bat speed + 0.2242 x pitch speed at the plate).)
attack angle      -5..0   0..5  5..10  10..15  15..20  20..25
mean attack        -2.2    2.7    7.6    12.4    17.2    22.0
hardest at launch  -3.1    3.4    9.2    14.6    19.2    24.2
difference         -0.9   +0.6   +1.7    +2.2    +2.0    +2.2
pitch descent (vertical approach) -9.8  -8.1  -6.7  -5.5  -4.5
hardest minus attack              +1.8  +1.0  +1.0  -0.2  +0.1
bat speed          66-70   70-73   73-76   76-80
hardest minus attack +0.5   +0.3    +2.1    +2.4
MLB's mean attack angle: 8.4 on 90-95 mph balls, 8.9 on 100-105, 9.3 on 105-110, 9.6 on 110+. So hard balls do NOT come from much steeper swings.

E) My collision alone (no noise): the launch angle where exit speed is highest, bat 72 mph, ball 83 mph at the plate
bat's climb          -2     2.5     7.5    12.5    17.5     22     (ball falling 6.5 degrees, four-seam backspin)
hardest at launch  -12.6   -4.7     4.4    13.5    22.3    30.2
difference         -10.6   -7.2    -3.1    +1.0    +4.8    +8.2
So in my physics the peak moves 1.8 degrees for each degree of bat climb, in MLB about 1.13. At a normal climb of 7.5 mine sits about 5 degrees lower than MLB's.
Exit speed there at launch -20, -10, 0, 10, 20, 30, 40 for a climb of 7.5: 104.1, 106.3, 107.4, 107.3, 106.1, 103.6, 100.0.

=== HOW THE SIMULATOR WORKS ===
1. Two dimensions, seen from the side: a round bat and a round ball meet along the line between their centers. The ball comes in falling (its vertical approach angle), the bat climbs (attack angle).
2. Along the line of centers: the ball gets (1 + q) times the closing speed, q = 0.2242 + 0.00091 x (160 - closing speed along the line).
3. Along the surfaces: the bat takes away 2/7 (0.2857) of the slip between the two surfaces, at most 0.3 (friction) times the push. The rest of the ball's sideways speed is kept. The pitch's spin counts as surface speed (1.25 mph for each inch of upward break).
4. Off-center distance: a bell curve, SD 1.28 inches, centered near zero.
5. The exit speed is then NOT taken straight from the collision. I take the share the collision loses against a square hit, raise it to the power 0.538 and multiply by 0.498, and take a little more off balls met on their upper half. This was fitted to MLB's average exit speed by off-center distance. It makes the top of the curve narrower, but it keeps the collision's peak, so a peak that is too low stays too low.
6. The bat's climb: 9 degrees for a ball met 30 inches out front, +0.8 per inch farther out, +1.6 per foot of pitch height, plus the hitter's own swing.

=== WHAT I ALREADY RULED OUT ===
- Steeper swings on hard balls: 0.7 degrees more than usual, far too little.
- Bat speed mix or pitch mix: the gap is inside each bat speed and most pitch types (table B).
- Exit speed level: averages and the share of 105+ balls are close. Please don't suggest general recalibration.
- Rounding.

=== QUESTIONS, IN ORDER ===
Q1 (most important). For a real bat and ball, at what launch angle, compared with the attack angle and the pitch's fall, is exit speed highest, and why? My 2D collision says 1.8 degrees of launch per degree of attack and about 3 below the attack angle at a normal swing. MLB says about 1.1 and 1 to 2 ABOVE it. Work through what my collision leaves out or gets wrong, one item at a time, with the size and direction of each in degrees: the share of sideways speed kept (is 2/7 right, or does a gripping ball reverse part of its spin?), the ball squashing, the bat's recoil when hit off its axis, the bat tilted about 30 degrees toward the ground (3D, not 2D), backspin.
Q2. Could the difference partly be in how Statcast defines or measures attack angle? At what moment and at what point on the bat is it taken, how noisy is it, and would noise alone turn a true 1.8 into 1.13?
Q3. Why does exit speed fall faster below 0 degrees in MLB than in the physics? Is a ball hit on its upper half really weaker, and by how much, in lab data?
Q4. Is there published lab or Statcast work on exit speed against launch angle AT A FIXED attack angle, or on the "ideal attack angle" against the pitch's approach angle (Nathan, Kensrud, Smith, Cross, Sawicki/Hubbard/Stronge, or others)? Numbers, please.
Q5. What single change to rules 2 to 5 would you try first, and what should tables C and D look like for my simulator afterward?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For your top two, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
