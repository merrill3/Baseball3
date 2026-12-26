You are helping me find the cause of ONE thing: why pitchers' walk rates differ so much more from each other in my physics-based baseball simulator than in Major League Baseball. I need your web search and your knowledge of baseball, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
My league's average walk rate is close to MLB's (9.0% against 8.2%), but the TRUE spread between pitchers is far too wide, and only among pitchers who are used a lot. In MLB, the more a pitcher is used, the narrower the spread gets. In my league it stays wide.

=== DATA ===
MLB: Statcast 2024, 2025, 2026 (2.14 million pitches). My simulator: two full 162-game seasons, 30 teams. A "pitcher" is one pitcher in one season. "True sd" = the spread after removing luck. Units are percentage points.

A) By how much a pitcher is used (batters faced in the season). THE MAIN TABLE
                   ------ MLB ------                          ---- My simulator ----
Batters faced   n    BB%   true sd   K%   true sd      n    BB%   true sd   K%   true sd
30-100         559   10.4   2.74    19.8   4.2         72   10.1   2.72    22.2   4.4
100-200        497    9.3   2.17    21.7   4.5        330    9.9   2.75    23.9   4.8
200-350        585    8.4   1.90    24.0   5.0        455    9.3   2.88    24.3   4.7
350-500        151    8.0   1.59    21.5   3.7        122    9.5   3.01    22.1   4.3
500+           320    7.4   1.46    22.1   4.3        222    8.3   2.79    24.1   4.1
wOBA allowed, 500+ batters: MLB .307 with a true sd of .021; mine .300 with .021. So the spread in overall quality is right. Only the walks are too wide.
Balls per 100 pitches, true sd, 500+ batters: MLB 1.87, mine 3.17.

B) Walk % of pitchers with 200+ batters, by percentile (luck included)
           5th   10th   25th   50th   75th   90th   95th
MLB        4.6    5.3    6.3    7.8    9.6   11.3   12.4
Mine       4.3    5.1    6.7    8.8   11.1   13.6   15.4
So my wild end is too long. My sharp end is about right.

C) Who gets used. MLB uses 818 pitchers a season, mine 606. The most used 100/200/300/400 pitchers face 37/58/73/84% of batters in MLB and 36/58/73/84% in mine.

D) Do clubs stop using a pitcher after a bad start? Pitchers sorted into fifths by their first 40% of the season (best fifth first). First number: batters faced afterwards per batter faced before. In brackets: % who almost disappear afterwards.
Relievers by walk %, MLB       1.26 (5)   1.36 (2)   1.39 (9)   1.22 (6)   1.13 (12)
Relievers by walk %, mine      1.36 (4)   1.47 (1)   1.39 (1)   1.48 (1)   1.38 (3)
Relievers by wOBA, MLB         1.42 (1)   1.40 (1)   1.34 (4)   1.21 (9)   0.98 (18)
Relievers by wOBA, mine        1.63 (1)   1.36 (3)   1.34 (3)   1.35 (1)   1.48 (3)
Starters by walk %, MLB        1.40 (5)   1.36 (1)   1.26 (5)   1.22 (13)  1.24 (12)
Starters by walk %, mine       1.26 (8)   1.39 (0)   1.36 (3)   1.37 (0)   1.34 (3)
MLB, next season, by walk % fifths (200+ batters): batters faced go from 433 to 369, 437 to 338, 387 to 279, 434 to 332, 313 to 215.
MLB walk % from one year to the next: r = 0.55 (445 pitchers with 200+ batters in both).

E) Where the spread sits. Each pitch gets the chance MLB umpires and hitters turn that spot into a ball, minus the average for its pitch type, count and batter side. True sd between pitchers, in balls per 100 pitches:
                 First pitch   Behind   Even or 0-1   Two strikes   Three balls
MLB                 3.2         3.1        3.2           3.8           3.2
Mine                3.2         3.5        3.3           4.0           3.1
                 Fastballs   Breaking   Changeups/splitters
MLB                 3.4         4.0           5.3
Mine                3.8         4.4           6.8

F) How tied those parts are WITHIN a pitcher (true correlation between pitchers)
                                       MLB      Mine
First pitch with even or 0-1           .61      .80
First pitch with two strikes           .31      .52
First pitch with three balls           .65      .98
Behind with two strikes                .29      .51
Behind with even or 0-1                .58      .84
Even or 0-1 with three balls           .33      .64
Two strikes with three balls           .19      .34
Even or 0-1 with two strikes           .82      .67
Fastballs with breaking balls          .16      .06
Fastballs with changeups/splitters     .10      .00
Same-handed with opposite-handed       .71      .63
So in MLB a pitcher who throws off the plate on the first pitch often isn't the one who does it with two strikes or three balls. In mine it is more often the same pitcher in every count.

G) Sharpest, middle and wildest third (sorted on half the games, read on the other half)
                                   MLB                    Mine
Balls per 100 pitches       34.3 / 35.7 / 37.3     33.6 / 36.2 / 38.9
Walk %                       7.0 /  7.9 /  9.2      6.9 /  9.0 / 11.6
Zone %, two strikes         39.9 / 37.9 / 35.0     40.2 / 37.6 / 33.8
Zone %, three balls         61.9 / 59.6 / 56.9     60.7 / 58.2 / 54.9
Zone %, first pitch         55.8 / 53.2 / 50.4     56.1 / 52.6 / 49.3
Chase % off the plate       30.2 / 29.6 / 29.4     30.9 / 29.1 / 28.7

H) How far throws scatter around each pitcher's own middle for a pitch: the variance differs between pitchers by about 20% sideways and 25% up and down in MLB, and 20% and 20% in mine. So my scatter is not too different from pitcher to pitcher.

I) K% and BB% across pitchers with 200+ batters: correlation +.10 in MLB, -.05 in mine.

=== HOW THE SIMULATOR WORKS ===
Every pitch is simulated: the pitcher picks a target for the pitch type, batter side and count, then misses it by a random amount (long along the arm's path, short across it). The hitter decides to swing from where the pitch seems to be going, and the umpire calls the rest. These match MLB by location on average.
Pitchers differ by: a Command rating (size of the miss; sharp pitchers also aim farther off the middle), a hidden tendency to nibble or attack, and their own favorite spots by pitch type, batter side and count group. Command is drawn as a bell curve, leaning slightly against stuff (correlation -.2: better stuff, a bit worse command).
Pitchers are created as starters or relievers. Starters get a better Command on average, but the spread is the same for both and nobody is cut for being too wild. So a wild pitcher can still throw a full starter's season. Rosters hold about 40 players. Clubs hardly react to results during a season (table D), and there are no minor leagues yet.

=== WHAT I ALREADY TRIED ===
One simulated season each; true sd of balls per 100 pitches (now 2.87, MLB 2.2, all pitchers with 400+ pitches). One season's number is uncertain by about 0.1.
- No nibble or attack tendency: 2.75
- No favorite spot for all of a pitcher's pitches: 2.65
- Sharp pitchers aim twice as far off as now: 2.79. If they don't aim farther off at all: 3.32
None of these alone is enough.

=== MY WORKING THEORIES (please attack them) ===
1. Selection. MLB clubs weed out wild pitchers before and during a career, so regulars are alike in walks. For it: table A. Against it: in-season cuts are mild (table D), and in table A strikeouts do NOT narrow with use the way walks do.
2. Starting takes strikes. Wild pitchers run up pitch counts, so MLB makes them relievers or sends them down, whatever their stuff.
3. MLB pitchers adjust by count. Someone wild early in the count throws more strikes when it matters, so walks spread less than balls do. For it: table F.
4. My Command ratings simply spread too widely when pitchers are created, and MLB's fringe looks wide for another reason (injury, rust, callups).

=== QUESTIONS, IN ORDER ===
Q1 (most important). Why does the true spread of walk rates in MLB shrink from 2.7 to 1.5 points as use goes up, while strikeouts' spread doesn't? Rank the explanations (mine and any I've missed) with a rough probability each, and show how each fits tables A, B, D, F and G TOGETHER. Is some of the narrowing a trick of the method (for example, bad luck in walks causing low use)?
Q2. How do clubs really treat wild pitchers? Search for: walk rate and the move from starter to reliever; walk rates in Triple-A against MLB and what happens after a callup; how much walk rate counts beside strikeout rate in promotions, demotions and pitcher aging or survival studies; survivorship bias among MLB pitchers. Give sizes, years and levels.
Q3. Is there a walk rate above which almost nobody keeps a starting job? Is it a sharp line or a slope, and does great stuff move it? Name real examples and their numbers.
Q4. Table F: why is a pitcher's first-pitch wildness only weakly tied to two strikes (.31) in MLB? Is it a choice (waste pitches, chasing strikeouts), a skill, or different pitch types? What has been published on pitchers changing their aim with three balls, by how good their command is?
Q5. How is command spread among professional pitchers, by level? Is it a bell curve, or does it have a long wild tail that MLB cuts off? Any measured numbers (miss distance from the catcher's target, Command+, Location+), with their spread and year-to-year correlation?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Give each explanation a probability, and say what result would prove it wrong.
- Give me three tests I can run on public Statcast columns (name the columns) that separate "clubs select on walks" from "pitchers adjust by count" from "talent is simply narrower", with the numbers you predict for each case.
- End with one small table I could build from: what to change (how pitchers are created, how clubs pick roles, how clubs react to walks, how pitchers aim by count), by how much, and which row of tables A and F it should fix.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 to Q3 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
