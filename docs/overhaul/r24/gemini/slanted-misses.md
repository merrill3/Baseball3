You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: the shape of where pitches miss. I need your web search and your knowledge of pitching biomechanics and statistics, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
In MLB one pitcher's locations form a tilted oval: high ones drift to his arm side, low ones to his glove side. In my simulator they form an upright, nearly round cloud. I think I know what the tilt is (the arm, table B). What I can't measure is HOW MUCH of a pitch's spread is the arm missing and how much is the pitcher aiming at different spots, and I need that split to build it right.

=== DATA ===
MLB: Statcast 2024, 2025, 2026 (1.46 million pitches). Simulator: three full 162-game seasons (1.51 million). Every number compares a pitch with the SAME pitcher's average for the same pitch type, same ball-strike count and same batter side that year (groups of 15 or more, corrected for group size). Feet at the plate. Left-handers are mirrored, so "side" is always + toward the pitcher's arm side.
Axis angle: 90 = the long axis is straight up and down, 0 = flat; between them it leans high toward the arm side.

A) The oval, by pitch type
                corr of side   SD     SD      axis    SD along   SD across
                and height     side   height  angle   long axis  long axis
Four-seam  MLB     .27        0.69   0.77     56       0.83       0.62
           Sim     .00        0.73   0.75     --       0.75       0.73
Sinker     MLB     .30        0.73   0.70     41       0.82       0.60
           Sim     .00        0.77   0.71     --       0.77       0.71
Cutter     MLB     .35        0.70   0.78     53       0.86       0.59
           Sim     .00        0.72   0.75     --       0.75       0.72
Slider     MLB     .47        0.71   0.83     54       0.95       0.56
           Sim    -.03        0.75   0.77     --       0.77       0.75
Sweeper    MLB     .50        0.83   0.78     41       0.99       0.56
           Sim    -.02        0.88   0.70     --       0.88       0.70
Curveball  MLB     .54        0.77   0.93     55       1.07       0.57
           Sim    -.01        0.79   0.89     --       0.89       0.79
Changeup   MLB     .46        0.71   0.82     54       0.94       0.55
           Sim     .04        0.76   0.81     --       0.82       0.76
Splitter   MLB     .49        0.71   0.88     57       0.99       0.56
           Sim     .02        0.79   0.87     --       0.87       0.79
The correlation hardly moves by year (four-seam .27 .27 .28, slider .47 .46 .47, curve .54 .54 .54).
Notice: the spread ACROSS the long axis is almost the same for every MLB pitch (0.55 to 0.62). Only the spread ALONG it changes, from 0.82 to 1.07.
Tails are close to a normal curve on both axes, MLB and mine: 4.7 to 4.8% past 2 SD, 0.4 to 0.5% past 3 SD (a normal curve: 4.6 and 0.3).

B) MLB: the axis follows the arm slot (Statcast arm_angle: 0 = sidearm, 90 = straight over the top)
arm angle        under 20   20-30   30-40   40-50   over 50
Four-seam axis      31        42      51      59      70
   correlation     .29       .31     .32     .27     .20
Sinker axis         23        35      41      51      66
   correlation     .27       .32     .34     .29     .24
Slider axis         26        42      50      59      69
   correlation     .43       .54     .53     .46     .38
Curveball axis      29        37      48      55      66
   correlation     .58       .54     .57     .58     .49
Changeup axis       30        42      52      60      72
   correlation     .44       .51     .51     .46     .35
SD along / across, sliders: .95/.54, .94/.51, .96/.53, .95/.54, .98/.55. So the size of the oval doesn't change with the slot, only its lean.

C) MLB: the correlation by count (0-0 | 2-0, 3-0, 3-1 | 0-2, 1-2 | 3-2)
Four-seam .28 .26 .28 .29    Sinker .33 .34 .23 .33    Cutter .36 .30 .35 .35    Slider .47 .47 .46 .47
Sweeper .51 .54 .50 .54      Curveball .54 .46 .53 .53    Changeup .48 .44 .45 .46
Mine is within .10 of zero nearly everywhere.

D) MLB: average height (ft from his own average) for each slice of the side miss
side miss (ft)   under -1.2  -1.2   -.8    -.4     0     .4     .8   over 1.2
Four-seam          -.45      -.29   -.18   -.06   .06    .18    .30    .46
Slider             -.81      -.54   -.33   -.11   .11    .32    .53    .85
Curveball          -.99      -.64   -.40   -.13   .14    .38    .65   1.03
Changeup           -.79      -.52   -.31   -.11   .10    .31    .53    .84
A straight line all the way out. Mine is flat (under .05 in the middle, .02 to .20 at the ends).

E) Two pitches in a row, same type, same batter: how alike are their distances from his average?
              correlation, side   correlation, height   share of the tilt that both pitches have in common
Four-seam          .13                 .13                 11%
Sinker             .16                 .15                 18%
Slider             .11                 .09                  8%
Sweeper            .11                 .09                  9%
Curveball          .09                 .05                  5%
Changeup           .10                 .06                  5%
Mine: 0. If the tilt came from aiming (up and in, then down and away), I would expect a larger shared part. But aiming at a NEW spot on purpose every pitch would also give a low number, so this doesn't settle it.

F) Pitcher to pitcher (400+ of that type in a year, luck removed): true SD of the correlation .11 for four-seam, slider, curve and changeup alike; 10th to 90th percentile .13 to .41 (four-seam), .30 to .60 (slider), .42 to .67 (curve). Mine: none.

G) Not caused by the pitch's own movement: taking out how much each pitch broke against the pitcher's usual changes the correlation by .01 or less (four-seam .27 to .28, slider .47 to .47, curve .54 to .55).

H) Where two-strike pitches go, % of that type
             in the zone   under 1.5 ft,     under 1.5 ft,   beside the zone,   above 3.4 ft
                           over the plate    off the plate   at zone height
Four-seam MLB   47              2                1               15                 35
          Sim   47              2                1               20                 30
Slider    MLB   35             25               23               15                  3
          Sim   40             22               10               26                  1
Sweeper   MLB   34             13               26               24                  3
          Sim   38             13               10               38                  1
Curveball MLB   32             34               19               12                  3
          Sim   36             32               11               20                  2
Changeup  MLB   29             33               12               23                  3
          Sim   34             27               11               25                  3
So MLB pitchers bury two-strike sliders low AND away. Mine miss beside the plate at its own height.

I) Hit batters: MLB pitchers hit same-side batters about 1.4 times as often as opposite-side ones. Mine hit opposite-side batters 1.75 times as often. I suspect the missing tilt is part of it.

=== HOW THE SIMULATOR WORKS ===
1. Before each pitch the pitcher picks a target. Targets depend on type, count, batter side and the batter's weak spots, and vary on purpose from pitch to pitch.
2. The pitch then misses the target by two separate random draws, side and height, each a normal curve with SD 0.48 ft for an average pitcher. Better command makes both smaller, tiredness makes both bigger. A few wild pitchers sometimes miss by much more.
3. The same 0.48 is used for every pitch type and every arm slot, and the two draws are independent. That is why there is no tilt.
4. So in my game the total spread (about 0.75) is roughly 0.48 of missing and 0.57 of aiming at different spots. THAT SPLIT IS A GUESS. I never had MLB data for it.

=== WHAT I ALREADY RULED OUT ===
- A trick of mixing pitchers, counts or batter sides: all are held fixed.
- Pitch movement (G), and a pattern that comes from the count (C).
- Fat tails: neither has them.

=== MY WORKING THEORY (please attack it) ===
Letting go a little early or late sends the ball along the direction the hand is moving, so misses stretch along the arm's path: early is high and arm side, late is low and glove side. That would explain why the axis follows the slot. Breaking balls and changeups are slower, so the same timing error moves them farther. The 0.55 to 0.62 across the axis would then be everything else: aim, posture, wrist, stride.

=== QUESTIONS, IN ORDER ===
Q1 (most important). How big is the MISS for MLB pitchers, apart from the aim? Find every published measurement of actual location against the intended target: catcher's glove tracking (the old COMMANDf/x work, anything since with Hawk-Eye or video), bullpen studies with a set target (Driveline's intended zones and others), academic work on pitching accuracy. For each: the typical miss in inches or feet, the SD side and height, the level (MLB, minors, college, bullpen or game), by pitch type if given. Then your best estimate, with a range, of how my 0.75 splits into missing and aiming.
Q2. Do published studies show that misses against a KNOWN target form a tilted oval that follows the arm slot? With what tilt and what ratio of long to short axis, by pitch type?
Q3. Is release timing the right cause? Work the size out: how many milliseconds of timing error, or degrees of release angle, up and down and sideways, give 0.83 ft along the axis for a four-seamer and 1.07 for a curve? Do measured release-angle spreads in MLB agree? Why do breaking balls stretch along the axis but NOT across it?
Q4. My axis angles aren't equal to the arm angles: 31 to 70 degrees for slots of about 10 to 55. Should they match in theory? What bends the relation: trunk tilt, the forearm still turning, the pitch's fall, or how Statcast defines arm_angle?
Q5. What does better command look like: a shorter long axis, a narrower oval, or both? What does tiredness change? Any evidence that pitchers differ in the tilt itself (F)?
Q6. How do MLB pitchers choose targets, side and height together, when they are ahead, even and behind? Is there evidence that they aim on the same diagonal (four-seam up and arm side, breaking ball down and glove side), so that aim adds to the tilt?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- Give me two tests I can run on public Statcast columns (name the columns) that would separate missing from aiming, with the result you predict in numbers and the result that would prove you wrong.
- End Q1 to Q3 with one small table I could build from: for each pitch type, the SD of the MISS along the axis and across it, and how the axis should follow the arm angle.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.

=== EXTRA DATA (measured after the question was first sent) ===
J) The axis is the arm angle plus about 15 degrees, for all eight pitch types (slope .92 to 1.01). Please explain the 15 (Q4).
K) MLB walk rate by the pitcher's own oval, shortest fifth to longest, then narrowest fifth to widest: four-seam 6.6 7.2 8.1 8.7 9.8 | 7.3 7.7 8.6 8.3 8.5. Sinker 6.0 6.9 7.5 8.1 8.8 | 6.9 7.0 7.8 7.6 7.9. Slider 6.9 7.7 8.1 8.7 9.4 | 7.7 7.7 7.7 8.8 9.1. Changeup 7.1 7.5 7.9 7.9 8.5 | 7.0 7.5 7.5 8.2 8.5. So for fastballs the LENGTH goes with walks far more than the width (correlation .68 against .25). Does that fit command being mostly release timing (Q5)?
L) About Table E: my simulator's pairs also share nothing, although most of its spread is aim, because it picks a new target every pitch. So Table E can't separate missing from aiming. Do MLB pitchers and catchers repeat targets, or move them every pitch?
