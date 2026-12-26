You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: hard fly balls that stay in the park. I need your web search and your baseball physics, not code. The numbers below are measured, not guessed. Tell me if you think one is misleading.

=== THE PUZZLE IN ONE LINE ===
In MLB, a hard fly ball (95+ mph, 25 to 50 degrees) that is not a homer still falls for a hit 11.1% of the time. When I put those SAME real batted balls through my simulator's air and outfield, only 8.0% fall. Homers agree (35.0% and 34.6%).

=== DATA ===
MLB: Statcast 2024, 2025, 2026, bunts out. Simulator: the same real balls (exit speed, launch angle, direction), each thrown twice through its flight and average fielders, in 28 invented parks with normal shapes.

A) Hits per ball that stays in, by launch angle
                               25-30   30-35   35-40   40-50 degrees
MLB, all parks                 .268    .097    .041    .016
MLB, without BOS COL SF PIT    .241    .083    .033    .013   (20,180 balls)
MLB, Boston only               .459    .237    .171    .082   (768 balls)
Simulator                      .232    .060    .006    .000
So odd parks explain only part of it. Above 35 degrees my outfielders catch practically everything.

B) MLB hits per ball that stays in, by Statcast distance and launch angle (all parks)
distance ft   25-30   30-35   35-40   40-50   | number of balls
280-320       .200    .059    .013    .007    |   75    68   302  2677
320-340       .220    .086    .025    .020    |  473   464  1071  1521
340-360       .174    .050    .021    .027    | 1319  1409  1680   709
360-370       .155    .044    .029    .065    | 1082  1045   697   124
370-380       .222    .081    .051    .040    | 1208   911   469    50
380-390       .253    .092    .104    .125    |  967   727   240    16
390-400       .272    .141    .130    -       |  694   403    92     2
400-450       .463    .254    .162    -       |  415   201    37     1

C) Simulator: the same balls by how far short of the fence they would land
short of fence   25-30   30-35   35-40   40-50   | number of balls
0-3 ft           .285    .089    .013    .011    |  979   767   390    92
3-6 ft           .201    .043    .002    .000    |  936   767   423   101
6-10 ft          .155    .025    .003    .000    | 1171  1028   622   197
10-20 ft         .090    .011    .001    .000    | 2624  2311  1644   603
20-30 ft         .058    .002    .000    .000    | 1916  1819  1824   845
30-50 ft         .033    .002    .000    .000    | 1391  1672  2751  2520
Balls that reach the wall in the air (14% of those that stay in): 30% are hits, and they make 54% of all these hits. By height at the wall: under 4 ft .28, 4-8 ft .34, 8-10.5 ft .33, 10.5-14 ft .25 (only 49 balls).

D) MLB parks differ a lot: hits per hard fly that stays in run from .054 (San Diego) and .060 (Seattle) to .251 (Boston). The true spread between parks is about .047 (SD, luck removed). In my league's own seasons it is .005, and my parks run .036 to .084.

E) Distance varies more in MLB. For 95-110 mph and 25-40 degrees, with exit speed, launch angle and direction held fixed, the leftover SD of Statcast distance is 14.9 ft (5th to 95th percentile: -24 to +23 ft; parks, weather and tracking error are all in it). In my simulator the same ball varies by about 10 ft (9 to 12).

=== HOW THE SIMULATOR'S OUTFIELD WORKS ===
1. Outfielders start 298 (LF), 325 (CF) and 296 ft (RF) from home on average, and shift with the park's fence.
2. Each has a reaction time and a top speed. Running straight back costs up to 0.56 s more than running sideways, running straight in 0.18 s. Slowing down near the wall costs up to 0.5 s, growing over the last 15 ft.
3. If the fielder gets within 4.4 ft of the ball in time, and it is no higher than 8.3 ft (10.5 ft at the wall), the catch is nearly certain. A dive adds 4 ft.
4. There is NO chance to lose a ball in the sun, lights or roof, NO miscommunication between two fielders, NO fear of the wall beyond that slowing, and NO wind.
5. A ball off the wall keeps 10% of its speed.

=== WHAT I ALREADY KNOW ===
- Overall outfield range is right: MLB's own fly balls and liners give the right number of doubles in total. Please don't suggest making outfielders slower in general.
- Homers are right. Please don't suggest changing the fences' distance.
- Wind and weather come later, but I want to know how much of this they explain.

=== QUESTIONS, IN ORDER ===
Q1 (most important). High, hard flies of 35 to 50 degrees hang for 5 to 6 seconds, yet in ordinary MLB parks 1.3 to 3.3% of them still fall for hits. What are these? Rank the causes (at the wall, off a tall wall, lost in sun or lights or roof, two fielders, misread by wind, bad route) and give a share for each, from evidence if there is any.
Q2. How much less often do MLB outfielders catch a ball at the wall than the same ball in the open? Statcast's Catch Probability has an adjustment for the wall: what is it, in numbers, and how was it found? How high can an outfielder really catch a ball at the wall (standing, and at a full leap), and how often do leaping tries work?
Q3. For the same exit speed, launch angle and direction, how much of the spread in distance comes from wind, temperature and air density, spin, the seams or the ball's own drag, and tracking error? Give SDs in feet with sources (Alan Nathan, Statcast, Weather Applied Metrics, others).
Q4. A table of all 30 parks today: wall height in left, left-center, center, right-center and right. Say which parks changed in 2025 or 2026. Which walls or corners give the most doubles on flies that would be caught elsewhere?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For your top two in Q1, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
