You are helping me find the true answer to ONE thing: when a baseball hitter gains bat speed, what does it cost in swings and misses? I'm building a physics-based baseball simulator where players train and age, so I must know what a faster bat CAUSES, not only what fast-bat hitters look like. I need your web search (especially minor leagues, training studies and aging) and your knowledge, not code. Everything below is measured, not guessed. Tell me if a number is misleading.

Two things to keep in mind in every answer:
1. The full distribution, not just averages.
2. Survivorship bias: MLB data shows only hitters who made it and kept their jobs.

=== THE PUZZLE IN ONE LINE ===
Between MLB hitters, 1 mph more bat speed goes with about 1.1 points more misses per swing and 1.1 points more strikeouts. But when the SAME hitter gains 1 mph from one season to the next, misses rise by only 0.2 points and strikeouts by about 0, while homers rise by 0.5 points. Which one is the real price of power?

=== DATA ===
MLB Statcast 2024, 2025, 2026: 1,177 hitter-seasons with 300+ swings. "Misses" = % of swings that miss, foul tips included. "Beyond expected" = compared with the league's misses on the same pitch type, location zone and number of strikes. Bat speed is Statcast's average over all measured swings, also compared on the same pitches.

A) Spread of hitters, at the 5/10/25/50/75/90/95th percentile
Bat speed (mph)     66.5  67.6  69.1  70.9  72.6  74.1  75.1
Misses per swing %  14.8  17.1  20.9  25.1  29.6  33.0  35.0

B) Hitters by bat speed, slowest fifth to fastest
mph     misses beyond expected, percentile 10 / 25 / 50 / 75 / 90      K%    HR%   BB%   wOBA
67.1    -11.4   -8.1   -5.4   -0.6   +1.8                            16.6   1.85   7.9   .301
69.5     -7.6   -4.6   -1.5   +1.5   +4.5                            20.7   2.69   8.0   .307
70.9     -7.0   -3.0   +0.5   +4.0   +7.1                            22.1   3.11   8.0   .311
72.2     -4.4   -1.4   +1.7   +5.2   +8.6                            24.2   3.57   8.5   .319
74.5     -2.8    0.0   +3.1   +6.5   +9.8                            25.1   4.31   9.0   .336
So the whole curve shifts, not only the middle.

C) Who is there and who is missing. Number of hitter-seasons, with average wOBA. Rows: slowest to fastest bat. Columns: fewest to most misses. The same cutoffs in both tables.
Regulars (300+ swings)
  120 (.302)   48 (.298)   42 (.279)   16 (.280)   10 (.281)
   51 (.305)   68 (.306)   56 (.298)   38 (.300)   22 (.287)
   42 (.312)   45 (.309)   43 (.301)   56 (.307)   49 (.296)
   16 (.330)   43 (.320)   49 (.316)   61 (.311)   66 (.297)
    7 (.351)   31 (.329)   45 (.334)   64 (.322)   89 (.329)
Little used (60 to 300 swings)
   30 (.259)   27 (.267)   32 (.231)   27 (.272)   25 (.232)
    9 (.282)   18 (.268)   28 (.259)   24 (.261)   34 (.247)
    8 (.249)   12 (.304)   17 (.261)   22 (.265)   39 (.248)
    4 (.293)   10 (.270)   11 (.292)   16 (.300)   54 (.257)
    3 (.204)    7 (.272)    5 (.280)   13 (.261)   56 (.262)
Among slow bats, the "most misses" corner holds 4% of regulars but 18% of the little used. That looks like survivorship: a slow bat that misses a lot loses the job.

D) Does the tie change with playing time? Misses per mph between hitters, by batters faced in the season:
60-150: 1.18 ± .13    150-300: 1.01 ± .11    300-500: 1.32 ± .10    500+: 1.25 ± .08
So it is NOT weaker among bench players. If survivorship makes the tie, most of the choosing happens before MLB, where I can't see it.

E) The same hitter, one season to the next (587 pairs, league changes removed). Change in mph at the 10/25/50/75/90th percentile: -1.3 / -0.7 / 0.0 / +0.6 / +1.3. About 91% of that variation is real, not measurement error; the numbers below are corrected for it. Per mph gained:
Misses per swing    +0.22 ± 0.14 points
Strikeout %         +0.05 ± 0.17
Home run %          +0.50 ± 0.06
Walk %              +0.22 ± 0.11
wOBA                +.009 ± .002
Swing length        +0.07 ± 0.005 ft
Attack angle        +0.40 ± 0.08 degrees
By fifth of change (mph: change in misses at the 10/50/90th percentile; change in K%, HR%):
-1.34: -3.9 / -0.2 / +3.4;  K +0.02, HR -0.45
-0.54: -3.7 / -0.1 / +3.3;  K -0.19, HR -0.50
-0.05: -3.8 / +0.1 / +4.1;  K +0.36, HR -0.02
+0.48: -3.6 / -0.3 / +3.8;  K -0.03, HR +0.21
+1.44: -3.6 / +0.1 / +3.4;  K -0.15, HR +0.75
(Both seasons needed 300+ swings, so this too shows only hitters who kept their jobs.)

F) The same hitter, swing by swing, on the same kind of pitch. Swing speed against the hitter's own average, and misses against the hitter's own average:
under -12 mph: +4.4 | -12 to -8: -3.0 | -8 to -5: -3.4 | -5 to -3: -2.7 | -3 to -1: -1.2 | -1 to +1: +0.1 | +1 to +3: +2.0 | +3 to +5: +3.0 | +5 to +8: +0.9 | over +8: -8.5
(The two ends hold 2% of swings each. Swings with no measured speed miss 39% of the time, against 24%.)

G) Between hitters, with three swing traits together: +1.1 points of misses per mph, +0.8 per degree of attack angle, and about -0.2 per 0.1 ft of swing length.

=== HOW THE SIMULATOR WORKS ===
Every pitch and swing is simulated: the hitter has a timing error and a bat-path error, and misses when the bat doesn't reach the ball. Contact skill sets the size of those errors. A faster bat hits the ball harder and also makes the path error wider, tuned so that hitters differ as in table B. So right now a player who trains up 3 mph pays the full 1.1 points per mph. I suspect I should split that into (a) a small true cost, paid when a player gains speed, and (b) a tie between bat speed and contact skill that exists only when players are created, because of who reaches the big leagues.

=== MY WORKING THEORIES (please attack them) ===
1. Selection before MLB. Slow bats that miss a lot never get called up, so power and misses look tied among those who remain.
2. Choice, not physics. Hitters with fast bats choose bigger, riskier swings because the reward is worth it. Someone who gains speed but keeps the same approach pays little.
3. A hitter who gains speed often gets healthier or better at everything at once, which hides a real cost in table E.
4. The cost is real but slow: misses rise only after pitchers adjust, or a hitter shows both only over several years.

=== QUESTIONS, IN ORDER ===
Q1 (most important). How much of the 1.1 points per mph is caused by speed itself, and how much by selection, choice or type of hitter? Give a range and rank the theories (mine and any I've missed) with a rough probability each. Show how each fits tables B, C, D, E and F TOGETHER.
Q2. The minor leagues and amateurs, where I can't see: is power tied to misses or strikeouts among ALL hitters there, before the choosing? Search for: Triple-A bat tracking or exit speed against whiff or strikeout rate; minor-league strikeout rate and isolated power correlations by level; which hitters get promoted by contact and power; college or draft data. Give correlations, slopes, samples, years and levels.
Q3. Training: when hitters raise bat speed on purpose (weighted bats, strength programs, bat-speed programs), what happens to contact, timing and strikeouts? Separate controlled studies from company claims. How many mph, over how long, and how much do hitters differ in their response?
Q4. Aging and injury: as hitters lose bat speed with age, do their misses fall, stay or rise? Give the curves by age for bat speed, contact rate and strikeouts, and say how each study handled survivors (players who drop out).
Q5. Swing by swing (table F): why do a hitter's harder swings miss a little more in the middle of the range but less at the very top? Is it real, or is it how bat speed is measured on swings that miss? What does the motor-control research on speed against accuracy say, for hitting or similar movements, in numbers?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Give each explanation a probability, and say what result would prove it wrong.
- Give me three tests I can run on public Statcast columns (name the columns) that separate "speed causes misses" from "selection" from "choice of approach", with the numbers you predict for each case. At least one must not depend on who survived.
- End with one small table I could build from: the cost in misses of 1 mph gained (training), lost (aging) and born with (creation), with a range for each, how much players should differ in it, and which table it matches.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 to Q3 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
