You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: the launch angle of balls in play. I need your web search and your baseball physics, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
My average and middle launch angles match MLB, but my tails are too thin. Too few FAIR balls are chopped straight down (below -40 degrees) or popped almost straight up (above 60), and too many leave at 40 to 50 and at -30 to 0. About 4.5% of my balls in play would have to move. MLB's own seasons differ from each other by only 0.7%. I now think a big part of it isn't the launch angle at all, but WHICH mishit balls stay fair (table B). I want to know the physics behind that.

=== DATA ===
MLB: Statcast 2024, 2025, 2026, bunts out. Simulator: three full 162-game seasons of today's version, read by the same script, launch angles rounded to whole degrees like Statcast's.

A) Balls in play, % in each launch angle slice
slice starts at  -90 -60 -50 -40 -30 -20  -10    0   10   20   30   40   50   60+  mean   SD
All        MLB   1.3 1.1 1.6 2.5 4.5 7.7 11.1 13.9 14.7 14.0 10.5  6.5  4.4  6.0  13.2  28.9
           Sim   0.3 0.4 1.1 2.5 5.0 8.4 11.8 14.3 14.5 13.5 11.2  7.9  4.5  4.6  14.1  26.6
Four-seam  MLB   0.7 0.6 0.9 1.5 3.0 5.7  9.0 12.8 15.2 15.8 12.3  8.0  6.0  8.3  19.6  27.6
           Sim   0.1 0.2 0.6 1.6 3.3 5.9  9.2 12.3 14.2 14.8 13.5 10.2  6.5  7.7  21.2  26.6
Sinker     MLB   1.8 1.8 2.5 3.7 6.9 11.0 13.9 15.1 14.5 11.7 7.3  4.0  2.6  3.2   4.7  28.1
           Sim   0.4 0.6 1.6 3.6 6.7 10.4 13.4 15.1 14.5 12.1 9.3  6.2  3.2  3.0   8.9  26.2
Slider     MLB   1.4 1.1 1.6 2.5 4.2 7.6 11.0 13.8 14.6 14.1 11.1  6.7  4.5  6.0  13.6  29.0
           Sim   0.4 0.4 1.0 2.4 5.1 8.8 12.6 15.0 14.8 13.6 10.9  7.5  4.2  3.5  12.8  25.6
Changeup   MLB   1.9 1.6 2.1 3.2 5.3 9.1 12.8 14.6 14.4 12.9  8.9  5.0  3.4  4.8   8.6  29.3
           Sim   0.5 0.7 1.6 3.6 6.7 11.1 13.9 16.1 14.5 11.8 9.0  5.5  2.8  2.2   7.3  25.5
Curveball  MLB   1.4 1.3 2.1 3.0 5.0 8.0 11.9 15.0 15.0 13.6 10.6  6.4  3.1  3.6  10.0  28.0
           Sim   0.5 0.5 1.0 2.4 5.6 9.5 13.5 15.9 14.7 12.9 10.0  6.9  3.6  3.0  11.0  25.5

B) Fair AND foul contact, per 100 swings (this is the table that worries me)
slice starts at  -90  -60  -50  -40  -30  -20  -10    0   10   20   30   40   50   60   70   80
Fair       MLB   .47  .42  .60  .93 1.67 2.84 4.07 5.09 5.41 5.15 3.86 2.38 1.61 1.19  .75  .26
           Sim   .11  .15  .38  .89 1.80 3.01 4.20 5.10 5.17 4.80 3.99 2.82 1.62  .88  .47  .29
Foul       MLB   .31  .57 1.11 1.84 2.13 1.45 1.02 1.47 3.08 3.42 3.93 4.27 3.93 2.84 1.52  .46
           Sim  2.14 1.18 1.49 1.76 1.80 1.61 1.44 1.58 2.08 2.71 3.37 3.92 4.12 3.86 3.18 2.88
Fair share MLB   .60  .42  .35  .34  .44  .66  .80  .78  .64  .60  .50  .36  .29  .30  .33  .36
           Sim   .05  .11  .20  .34  .50  .65  .75  .76  .71  .64  .54  .42  .28  .19  .13  .09
Totals: fair 36.7 MLB, 35.7 mine; foul 37.9 and 39.2. CAREFUL: another 4.6 MLB fouls per 100 swings have NO launch angle in Statcast (12% of all fouls), so they aren't in the slices. Mine all have one. If those 4.6 are mostly balls straight down or straight up and back, MLB's fair share at the ends is overstated.
Median exit speed (mph) of fair balls at -90, -60, -50, -40, -30: MLB 55 63 69 77 86, mine 49 57 67 76 84. Of fouls there: MLB 59 62 66 72 77, mine 47 51 58 67 75.
Median exit speed of fouls at 10, 20, 30, 40, 50 degrees: MLB 79 77 76 75 75, mine 91 88 85 84 82. So MLB's middle-angle fouls are much softer than mine too.

C) The tails belong to softly hit balls. % of ALL balls in play
                       under -40      above 60
exit speed (mph)       MLB   Sim      MLB   Sim
under 60               1.75  0.90     0.29  0.33
60 to 75               1.41  0.58     1.36  0.97
75 to 85               0.61  0.24     2.04  1.53
85 to 95               0.20  0.06     1.97  1.51
over 95                0.04  0.01     0.34  0.25
And balls hit 105+ mph: at 10 to 20 degrees MLB 28.0% of them, mine 24.5; at -10 to 0, MLB 11.9%, mine 15.7. So MLB's hardest balls peak at 10 to 20, mine at 0 to 10.

D) By pitch height, mean launch angle and % above 60 degrees
height (ft)    under 1.5    1.5-2.2     2.2-2.8     2.8-3.4      over 3.4
MLB            1.7, 2.2     7.8, 3.5    14.4, 5.9   20.5, 9.8    24.2, 13.7
Sim            6.0, 2.1    10.2, 3.0    14.2, 4.5   18.8, 6.5    23.6, 9.0

E) By hitter (150+ balls in play, luck removed): true SD of a hitter's average launch 4.3 degrees MLB, 3.5 mine. Average SD inside one hitter 28.5 and 26.4. True SD of that inside spread, from hitter to hitter: 1.7 degrees MLB, 0.75 mine. So MLB hitters differ in how WILD their launch angles are, mine hardly do.

F) MLB only: launch angle by the bat's attack angle at contact (2024 to 2026)
attack angle     under -5  -5-0   0-5  5-10  10-15  15-20  20-25  over 25
mean launch        -9.8     2.7   9.5  15.1   19.2   21.3   20.8   12.3
SD                 25.9    24.5  25.6  26.7   27.7   29.1   32.1   38.8
% above 40          1.8     4.7  10.2  16.0   21.3   24.5   26.8   24.0
% below -20        30.1    15.8  11.5   8.6    7.1    7.2    9.4   19.0
Launch angle minus attack angle: mean 5.1, SD 27.7, skew -0.32. Correlation of the two only .26.

=== HOW THE SIMULATOR WORKS ===
1. Off-center distance: how far the bat's center passes over or under the ball's, square to the line on which they close. A plain bell curve, SD 1.28 inches, cut off at 2.7 inches (the two radii together are about 2.75). Beyond that it is a miss. Past 1 inch the draw is squeezed a little for good contact hitters.
2. The bat's climb: 9 degrees for a ball met 30 inches out front, +0.8 per inch farther out, +1.6 per foot of pitch height, plus the hitter's own swing, plus noise with SD 3.6.
3. The bounce: bat and ball meet along the line between their centers. Speed given back is about 0.22 plus a little more at low closing speed. Along the bat's surface the bat takes away up to 2/7 of the slip, limited by friction of 0.3 times the push. The pitch's own spin counts a little. Launch angle and exit speed come out of this.
4. Fair or foul, step one: a ball met x inches off center stays in front of the hitter with chance 1 / (1 + (|x| / 1.43)^3.9), so half are gone at 1.4 inches. The rest become fouls back, straight down or away, whatever their launch angle. This was fitted to how many of MLB's swings go foul, NOT to fouls by launch angle.
5. Fair or foul, step two: the ones that stay in front get a horizontal direction from the bat's direction, the bat's tilt and noise. Past the lines they are foul.
So a steep chop needs a big miss, and big misses are almost always sent foul in step 4.

=== WHAT I ALREADY KNOW ===
- The spread of the off-center distance was read from MLB's fair balls and gives back their middle and spread, but I have not checked its tails.
- Exit speed, homers, runs, whiffs and total fouls are close to MLB. Please don't suggest general recalibration.
- Rounding of launch angles is not the cause (4.5 against 4.2).

=== QUESTIONS, IN ORDER ===
Q1 (most important). For a ball met far off center, what decides whether it stays fair, goes foul off the ground or feet, or goes straight back? Give the geometry for a bat over the ball (chops) and under it (pop-ups): bat tilt about 30 degrees, attack angle 5 to 15, ball coming in at -5 to -10. Is a big topped ball really more likely fair than a middling one, as MLB's .60 at -90 to -60 against .34 at -40 suggests? Or is that an artifact of missing fouls?
Q2. Which fouls have no launch angle or exit speed in Statcast? Is there documentation or research on what Hawk-Eye loses: balls straight down, off the foot, straight back into the screen, foul tips? How are missing FAIR readings filled in, and are some of MLB's extreme fair angles (very soft chops and high pop-ups) estimated values, not measured ones? Which exact values repeat?
Q3. Once Q1 is settled, what else would make MLB's tails fatter: an off-center distance that isn't a bell curve, timing mistakes that change the bat's angle, contact off the end or the handle, or hitters with different spreads? Rank them, and say which row or column of my tables shows each.
Q4. Why do MLB's hardest balls (105+) peak at 10 to 20 degrees and mine at 0 to 10? Is it that the best exit speed comes when the attack angle is above the pitch's path, or the way hard swings climb more?
Q5. Is there any published measurement of off-center distance (vertical offset) in real games, with its shape, or of launch angle against offset in the lab at game speeds (Nathan, Kensrud, Smith, Cross or others)? Numbers, please.

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For Q1, Q2 and your top one in Q3, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
