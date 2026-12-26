You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: what happens when a hitter gets better at not missing. I need your web search and your physics, not code. Everything below is measured, not guessed. Please use the numbers and tell me if you think one is misleading.

=== THE PUZZLE IN ONE LINE ===
In MLB, when a better bat-to-ball hitter avoids a miss, about 77% of those saved swings become balls in play and 23% become fouls. In my simulator it is 56% and 44%. So my best contact hitters foul too many pitches off, strike out too often and get too few hits.

=== DATA ===
MLB: every pitch of 2024, 2025, 2026 (Statcast, about 2.1 million), bunts out. Simulator: three full 162-game seasons, 30 teams, read by the same script.

A) Effect of 5 points FEWER misses per swing. Skill is measured in half of a hitter's games and results in the other half, so shared luck is out. A miss is judged against the league's for the same pitch type, location and two-strike state. Bat speed, chase rate and average launch angle are held fixed. (Standard error in brackets.)
                              MLB            Simulator
fouls, % of swings           +1.13 (.14)    +2.21 (.08)
in play, % of swings         +3.87 (.14)    +2.79 (.08)
strikeouts, % of PA          -4.62 (.14)    -3.86 (.11)
walks, % of PA               -0.30 (.07)    -0.12 (.06)
batting average, points      +11.1 (1.2)    +12.4 (0.9)
hits per batted ball, points  -8.3 (1.4)     -2.4 (1.1)
avg on balls in play, points  -4.1 (1.3)     +0.2 (1.0)
average exit speed, mph      -0.02 (.10)    -0.04 (.06)
95+ mph, % of balls in play  -0.80 (.25)    -0.47 (.14)
under 70 mph, %              -0.17 (.15)    -0.28 (.10)
launch 8 to 32 degrees, %    -0.47 (.16)    +0.16 (.11)
launch over 50, %            +0.22 (.11)    -0.34 (.07)
launch under -10, %          +0.43 (.13)    +0.49 (.09)

B) Hitters in fifths by misses per swing, fewest misses first.
MLB (300+ PA)
miss%  foul%  inplay% | K%   BB%  HR%  | AVG  BABIP  chase%
15.6   40.2   44.2    | 14.0 8.1  2.25 | .265 .293   26.3
21.2   39.2   39.6    | 18.6 8.3  2.92 | .256 .294   27.4
24.3   38.6   37.0    | 21.6 8.3  3.29 | .251 .296   27.7
27.8   37.6   34.6    | 24.5 8.3  3.61 | .248 .302   28.7
32.5   35.7   31.8    | 28.5 9.0  4.32 | .242 .306   28.8
Simulator
16.9   42.5   40.5    | 16.4 9.3  2.34 | .246 .278   26.1
21.1   41.4   37.6    | 19.7 9.2  2.75 | .240 .280   27.3
24.1   39.8   36.1    | 21.6 9.2  3.01 | .237 .281   27.4
27.2   38.5   34.3    | 24.6 8.3  3.46 | .233 .283   29.3
34.0   35.2   30.8    | 29.5 9.2  3.84 | .223 .287   27.7
Fouls as a share of all touched balls, same fifths (500+ swings):
MLB        48.0  49.8  51.3  51.9  53.1 %
Simulator  51.2  52.4  52.5  53.0  53.5 %

C) MLB fouls by launch angle, per 100 swings, same fifths (Statcast has an angle for 88% of fouls):
                    fewest misses ........ most
over 50 degrees     8.8  8.6  8.8  8.0  7.7
-20 to 50           21.9 19.9 19.0 18.5 17.1
  of these 80+ mph  8.7  8.0  7.5  7.3  6.7
under -20           5.7  6.1  6.1  6.0  6.0
no angle recorded   4.0  4.6  4.8  4.7  4.7
So MLB's better contact hitters hit more LEVEL fouls, not more chopped ones.
In the simulator 69% of fouls are glanced straight back or away (no angle kept). Glanced fouls per 100 swings, same fifths: 29.4 28.6 27.3 26.3 23.9. Level fouls: 10.0 9.8 9.7 9.5 8.9. Nearly all of its extra fouls are glanced.

D) Spread of hitters (5th, 25th, 50th, 75th, 95th percentile, 300+ PA):
misses per swing   MLB 14.2 20.3 24.3 28.8 33.8   Sim 15.4 20.4 24.0 28.0 36.0
batting average    MLB .207 .232 .250 .268 .293   Sim .195 .218 .235 .253 .277

E) By strike count, misses / fouls / in play, % of swings:
           0 strikes          1 strike           2 strikes
MLB        25.8 37.4 36.8     25.8 37.5 36.7     24.4 38.7 36.8
Simulator  25.5 38.7 35.9     25.1 39.0 35.9     24.3 40.5 35.3

F) Is missing one skill or several? Misses per swing on four kinds of pitch, true spread between hitters (points) and correlations with noise removed.
True spread                MLB    Sim
fastball in the zone       5.5    6.1
fastball off the plate     8.0    6.6
slower pitch in the zone   4.9    6.7
slower pitch off the plate 10.6   8.7
Correlations               MLB    Sim
fastball zone / fastball off    .74   .97
slow zone / slow off            .88   .87
fastball zone / slow zone       .60   .61
fastball off / slow off         .70   .59
fastball zone / slow off        .47   .51

=== HOW THE SIMULATOR HITS A BALL ===
1. Every swing has two random errors. WHERE = vertical inches between the bat's and ball's centers, a bell curve. WHEN = milliseconds early or late, a bell curve (about 20 ms for an average hitter).
2. Spread of WHERE = base(contact skill, count) combined with pitch break and distance off the plate, times factors for velocity and bat speed. Contact skill narrows WHERE a lot (about 12% per step of its rating) and WHEN only a little (about 2%).
3. MISS if |WHERE| is over about 2.75 in (a little less when mistimed, different by pitch type), or |WHEN| is over 80 ms.
4. If touched, WHERE is converted, rank for rank, into a real offset between the two centers. The offsets follow a bell curve (SD about 1.28 in, cut at 2.7 in) that was fitted to MLB's launch angles. ITS WIDTH DOES NOT DEPEND ON CONTACT SKILL. I believe this is my main fault: a better contact hitter touches more balls but is no more centered on the ones that are touched.
5. The offset, bat speed, pitch speed, attack angle and spin go through a two-body collision with friction, giving launch angle and exit speed. Large offsets (around 1.4 in and up, by a smooth curve) become glanced fouls.
6. WHEN sets how far out front the ball is met, then where along the barrel (sweet spot, handle, end), then the direction. Balls outside the lines are foul.

=== WHAT I ALREADY KNOW ===
- Average launch, exit speed, runs, homers, doubles and the league's miss rate are close to MLB's. Please don't suggest general recalibration.
- Batting average is about .015 too low in EVERY fifth of table B. That is a separate problem (fly balls between 25 and 50 degrees fall for .224, MLB .260). Please leave it out.
- Statcast "miss_distance" exists for misses. No public column gives the vertical offset on touched balls.

=== QUESTIONS, IN ORDER ===
Q1 (most important). The paradox: if better contact hitters were simply more CENTERED on touched balls, they should foul fewer balls but also hit them harder. MLB says they foul a smaller share, yet with bat speed held their exit speed does not rise (-0.02 mph), hard-hit rate falls a little, and hits per batted ball fall. What mechanism gives fewer fouls per touch with NO gain in exit speed? Consider at least: (a) better timing, so fewer balls leave outside the lines; (b) a flatter bat path or longer time in the zone; (c) saved swings being the hardest pitches, so the extra balls are weak and hide a gain on the others; (d) slower or shorter swings on tough pitches; (e) barrel position along the bat. For each, say what tables A, B and C support or contradict.
Q2. Do better contact hitters differ mostly in the vertical error, the timing error, or both? Is there published evidence (bat tracking, motion capture, lab tee or machine studies, Statcast research) that gives sizes, such as the SD of vertical offset or timing in ms by skill level?
Q3. Table F: in MLB, covering fastballs off the plate is partly its own skill (.74), while my simulator treats it as the same one (.97), and MLB hitters differ more off the plate and less inside the zone. What is behind it: reach, swing adjustability, swing decisions, or something else?

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For your top two in Q1, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 fully before moving on. If you run out of room, stop after Q1 and I'll ask for the rest.
