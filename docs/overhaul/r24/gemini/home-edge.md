You are helping me find the cause of ONE thing: home advantage in Major League Baseball, so I can build it into a physics-based baseball simulator for the right reason. I need your web search and your knowledge of sports science and baseball, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
MLB's home edge is mostly fewer strikeouts by home hitters, and about 40% of it sits in the FIRST INNING: against the first few batters the visiting starter gets far fewer swings and misses than the home starter, then the gap fades. I can't tell whether the visiting pitcher is worse, the home hitter is better, or the visiting hitter is worse.

=== DATA ===
MLB: Statcast 2024, 2025, 2026 (2.14 million pitches, 547,614 plate appearances). My simulator: four full 162-game seasons (738,000 plate appearances).
Every number is HOME HITTERS (facing visiting pitchers) minus VISITING HITTERS (facing home pitchers), in the same parks, so parks cancel out. "±" is one standard error. wOBA is in points (thousandths).

A) The whole edge, per 100 plate appearances
                 MLB home   MLB away   MLB difference    My simulator
wOBA (points)     314.3      306.6      +7.6 ± 1.4        +0.4 ± 1.2
Strikeouts        21.89      22.85      -0.96 ± 0.11      -0.04 ± 0.10
Walks              8.43       8.02      +0.41 ± 0.07      -0.02 ± 0.07
Hit by pitch       1.10       1.11      -0.01 ± 0.03      -0.05 ± 0.03
Singles           14.31      14.23      +0.08 ± 0.09      +0.07 ± 0.08
Doubles            4.26       4.14      +0.12 ± 0.05       0.00 ± 0.05
Triples            0.39       0.34      +0.05 ± 0.02       0.00 ± 0.01
Home runs          3.09       3.00      +0.09 ± 0.05      +0.01 ± 0.04
BABIP              .2910      .2891     +.0019 ± .0015    +.0006 ± .0013
By year, strikeouts: -0.77, -1.02, -1.08. wOBA: +6.4, +7.9, +8.6. Walks: +0.51, +0.40, +0.31.

B) By inning (MLB)
inning      wOBA points     strikeouts        walks
1           +30.5 ± 4.2     -3.42 ± 0.34     +0.54 ± 0.23
2-3         +11.0 ± 2.9     -1.67 ± 0.24     +0.71 ± 0.15
4-6          +2.6 ± 2.4     -0.39 ± 0.19     +0.34 ± 0.13
7-8          +4.0 ± 2.8     -0.55 ± 0.24     +0.36 ± 0.16
9 and later  -9.0 ± 4.5     +1.52 ± 0.39     -0.05 ± 0.25
(The 9th is distorted: the home side only bats when it isn't winning, often against a closer.)
In innings 1 to 8, the 1st inning alone gives 45% of the wOBA edge and 38% of the strikeout edge.

C) Starters only, by how many batters they have faced
batter faced   K% of visiting starter   K% of home starter   K difference     wOBA difference (points)
1                19.9                     24.2                -4.3 ± 0.7        +42 ± 9
2-3              21.8                     25.7                -3.9 ± 0.5        +30 ± 6
4-5              23.1                     25.4                -2.3 ± 0.5        +23 ± 6
6-9              23.5                     25.1                -1.7 ± 0.4         +8 ± 4
10-18            20.6                     21.5                -0.8 ± 0.2         +2 ± 3
19-27            19.5                     19.7                -0.2 ± 0.3         +3 ± 4
Relievers, first batter: K -0.7 ± 0.4. Second and third: -0.3 ± 0.3. Later: -0.2 ± 0.3. So a reliever coming in shows little of this.

D) Starters, by the pitcher's own pitch number that day (visiting starter minus home starter)
pitch     misses per 100 swings,     difference      four-seam      hitter's bat     pitches in
          visiting | home starter                    speed, mph     speed, mph       the zone, %
1-5         21.1 | 25.0              -3.9 ± 0.5     -0.29 ± .03    +0.05 ± .07      -0.3 ± 0.4
6-10        24.3 | 27.2              -2.8 ± 0.5     -0.15 ± .03    +0.20 ± .06      -0.6 ± 0.4
11-15       24.9 | 27.5              -2.5 ± 0.5     +0.02 ± .03    +0.14 ± .06      -0.7 ± 0.4
16-25       25.1 | 26.5              -1.4 ± 0.3     +0.09 ± .02    +0.14 ± .04      -0.2 ± 0.3
26-50       24.2 | 24.9              -0.6 ± 0.2     +0.08 ± .01    +0.08 ± .03      -0.4 ± 0.2
Four-seam speed against the same pitcher's own innings 2 and 3 that day: visiting starter -0.32 on pitches 1-5, then +0.28, +0.45, +0.57. Home starter +0.05, then +0.51, +0.59, +0.63.
BUT speed explains little: in my data a four-seamer 1 mph slower is missed only about 1.2 points less per 100 swings (same height and rise). So 0.3 mph gives about 0.4 points of the 3.9. And at pitches 11 to 15 the speed is equal, while the gap is still 2.5.

E) The first inning in more detail (visiting starter minus home starter)
Misses per 100 swings: pitches in the zone -2.6 ± 0.3, outside it -3.1 ± 0.6. Swings at pitches in the zone -0.3 ± 0.3, outside it -1.0 ± 0.3 (home hitters chase a bit less). Bat speed +0.16 ± 0.03 mph for home hitters. Exit speed +0.4 ± 0.14 mph. Fastball rise -0.04 in, extension -0.1 in, share of fastballs -0.3 ± 0.2.
Innings 4 to 6: misses only -0.5 ± 0.2, bat speed +0.02, exit speed -0.15.

F) Waiting doesn't seem to be the answer, at least not its length. Home hitters in the bottom of the 1st, by how many pitches the top of the 1st took (the visiting starter's wait):
pitches in the top     under 12    12-15    16-20    21-27    28+
strikeout %              21.4       21.6     21.8     23.0    22.2
walk %                    8.5        9.0      8.7      8.9    10.5
wOBA points              337        333      342      335     344
And the HOME starter also waits, before the 2nd inning; the length of that wait changes nothing either (K% 24.1, 24.2, 24.6, 25.1, 24.1; walks 6.8, 7.4, 7.6, 7.8, 8.5).

G) Command. I joined Statcast to a public dataset of catcher targets (Open Command, computer vision on broadcast video, 1.8 million pitches). The same pitcher misses the target by less at home: 0.80% ± 0.14 less along his arm's line and 0.70% ± 0.14 less across it. Real, but small. It is about 1% in every stretch of a start, so it isn't what makes the 1st inning special.
Visiting pitchers also throw in the zone less: -0.36 ± 0.07 points overall.

H) Umpires: called strikes on taken pitches, home hitters minus visitors, by distance from the zone's edge
4 to 2 in inside -0.5 ± 0.2 | 2 to 1 in inside -0.8 ± 0.35 | 1 to 0 in inside -0.6 ± 0.4 | 0 to 1 in outside -0.1 ± 0.35 | 1 to 2 in outside -0.6 ± 0.3 | 2 to 4 in outside -0.2 ± 0.1
By year, within 2 inches of the edge: 2024 -0.8, 2025 -0.5, 2026 (with the ball-strike challenge system) -0.55, each ± 0.35. A small help for home hitters.

I) Misses per 100 swings by pitch type, all innings: four-seam -0.6 ± 0.14, sinker -0.3 ± 0.2, slider -1.0 ± 0.25, sweeper +0.3 ± 0.3, curve -0.5 ± 0.35, changeup -1.5 ± 0.3, splitter -2.2 ± 0.5. By strikes in the count: 0 strikes -0.4, 1 strike -0.7, 2 strikes -0.9. Breakers and changeups fool home hitters less, sweepers don't.

J) Contact and defense: once the ball is hit there is almost nothing. Exit speed +0.03 ± 0.05 mph, 95+ mph share +0.05 ± 0.16 points, exit speed 10th to 90th percentile the same within 0.1 mph. Hits beyond what exit speed and launch angle predict: +0.16 ± 0.12 points per 100. Grounders +0.1 ± 0.2.

K) Travel. Visitors' first game in a new city, by time zones crossed:
                       K difference      wOBA difference (points)
moved east 2-3 zones   -2.7 ± 0.6         +9 ± 8
moved east 1           -1.1 ± 0.5         +8 ± 6
same zone              -1.1 ± 0.3        +10 ± 4
moved west 1           -1.8 ± 0.5        +15 ± 6
moved west 2-3         +0.2 ± 0.6        -16 ± 8
second game there      -0.8 ± 0.2         +6 ± 2
later games            -0.8 ± 0.2         +8 ± 2
(Team strength isn't taken out here, so be careful: clubs on the coasts take most of the long trips.)

L) By club, with team strength taken out (home and road games averaged): the strikeout edge averages -0.98 with a spread of 0.58, of which luck gives 0.44. The wOBA edge averages +7.8 with a spread of 5.6, of which luck gives 5.4. So nearly every club has about the same edge. Colorado is the most natural exception (K -1.9, wOBA +18).

M) Starters give more of it than relievers: K -1.4 ± 0.15 against -0.3 ± 0.2. Walks are the same (+0.42 and +0.43). Same-handed and opposite-handed matchups: K -0.8 and -1.1.

=== HOW THE SIMULATOR WORKS ===
Every pitch is simulated: the pitcher picks a target and misses it by a random amount, the ball gets its speed and break, the hitter reads the pitch, decides to swing, then has a timing error and a bat-path error. Fielders and umpires (with their own errors by location) follow. Pitchers tire as they throw. NOTHING knows which side is at home, and nobody ever has to "warm up" or "get used to" anything: the first pitch is thrown like the fiftieth, and the hitter reads it as well as any other. So I can add a cause to: the pitcher's speed, his break or his miss; the hitter's read, timing or bat path; the umpire. I want to add it where it truly happens.

=== WHAT I ALREADY RULED OUT ===
- Parks and dimensions: both sides bat in the same park.
- Harder contact or better defense at home (J).
- The length of the wait (F), and speed as the main path (D).
- Umpires as the main cause (H): real but small, and not tied to the 1st inning.
- A few special clubs (L).

=== MY WORKING THEORIES (please attack them) ===
1. The visiting starter's warm-up ends earlier than his first pitch, and he sits while his team bats. The home starter goes straight from the bullpen to the mound. The first pitches are then below his best. Against it: the length of the wait doesn't matter (F), and relievers and 2nd innings don't show it.
2. Visiting hitters bat cold at the very start of the game, while home hitters have already played half an inning in the field and seen the light. Against it: I don't know how to separate it from 1.
3. The visiting starter needs a few batters to get used to a strange mound, sight lines and catcher setup. For it: the gap fades over about 9 batters. Against it: his command is only 1% worse, in every stretch.
4. Home hitters know their batter's eye (the background behind the pitcher). Against it: that should last all game, but the gap nearly vanishes by the 4th inning.

=== QUESTIONS, IN ORDER ===
Q1 (most important). What makes the first inning special? Rank the explanations (mine and any I've missed) with a rough probability each. For each, say whose performance changes (visiting pitcher, home hitter, visiting hitter), by which path (speed, break, command, reading the pitch, timing), and how it fits tables C, D, E and F TOGETHER. An explanation that fits only one table isn't enough.
Q2. What has been published on this? Please search for: home advantage by inning in baseball; first-inning scoring and the visiting starter; warm-up timing, rest between warm-up and first pitch, and pitch speed, spin or command; "warm-up decrement" in motor skills; how quickly hitters adapt at the start of a game; pitchers' and hitters' home and road splits in swinging strikes. Give the size of each effect, the years and the level.
Q3. Which side is the abnormal one in the 1st inning? Give me a way to tell with public data. For example: how should the same lineup spots do later in the game, and what should happen in games at neutral sites, in doubleheaders (second games), after long rain delays, for openers, or when the top of the 1st is very long?
Q4. What carries the smaller edge that lasts all game (about -0.4 strikeouts and +0.35 walks per 100 in innings 4 to 8)? How would you split it among command (G), umpires (H), the hitter's view, sleep and travel (K), and crowd?
Q5. Travel: does the published work on jet lag in MLB (direction, zones crossed, home and road teams) agree with table K? Which side of the ball does it hit, pitching or hitting? How long does it last?
Q6. Did the edge change with empty stadiums in 2020, with the pitch clock in 2023 or with the challenge system in 2026? What does that say about crowds and umpires?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Give each explanation a rough probability, and say what result would prove it wrong.
- Give me three tests I can run on public Statcast columns (name the columns) that separate "the visiting pitcher is worse" from "the home hitter is better" from "the visiting hitter is worse", with the result you predict in numbers for each case.
- End with one small table I could build from: each cause, who it changes, by how much, and how it fades (by batter faced, pitch number or inning).
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 to Q3 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
