# Outside question 37: why a hitter's slower-than-usual swing is less exact (written Jan 2, 2027; NOT SENT: question 36 is still with the owner, and one goes at a time)

*For us, not for the prompt. Written by the architect from `state.md` 755 and 755a (every number is 755's as reproduced by two independent checkers, `tools/lib/audit/r24-q755/`), 754, 752a and 750a. The chop's speed and the pick-up times become question 38 (not written).*

**What this adds.** Measured, not explained: at the same pitch, contact depth and count, an MLB hitter's faster-than-usual swing meets the ball with 15 to 18 of 100 less vertical scatter than their slower-than-usual one, and trades high fouls for fair balls. Our engine draws a swing's speed and its exactness apart. Before we tie them, we want to know what the tie is.

```
I work on a physics-based baseball simulator. Its swings are compared with MLB's public Statcast data for 2024 to 2026, bat tracking included (about 976,000 tracked swings). We have measured a pattern in MLB that our model lacks, and we do not know its cause. Please search the web, and keep three things apart in your answer: (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back wherever our framing looks wrong or a number looks misleading. "Nobody has published this" is a useful answer. Please do not quote numbers from a paper you could not open; say so instead.

THE PUZZLE, IN ONE PARAGRAPH
Take one hitter and look at how fast each swing is compared with that hitter's own average swing. At the same pitch type, pitch location, count and contact depth, the hitter's faster-than-usual swings put the ball in play more often and foul it off less often, and the fouls they lose are the ones popped up and back (launched 25 degrees up or more). The vertical scatter of contact is 15 to 18 percent smaller on a swing 4 mph over the hitter's average than on one 4 mph under. It is not that the slow swing gets under the ball: the average does not move, both tails grow. In our simulator a swing's speed and how exactly the bat meets the ball are independent draws, so none of this happens. We can make it happen by tying them, but we do not know what the real tie is, and we do not want to fit a cover.

WORDS
- d = the swing's bat speed (Statcast bat_speed) minus that hitter's own mean bat speed over all tracked swings of 50 mph or more. Steps of 2 mph from -8 to +8.
- Touched = the bat touched the ball (fair or foul). Missed swings are separate.
- Depth = how far in front of the hitter's body the ball was met (from Statcast's intercept columns), in 3-inch steps.
- The turn = launch angle minus attack angle (Statcast attack_angle, the bat's climb at contact). It says how far above or below the bat's own path the ball left: a big positive turn is a ball met well under its center, a big negative one a ball topped.
- "Held" means compared inside cells of pitch kind (fastball, breaking, off-speed) x 3-inch depth x two strikes or not x the pitch's height (sixths) x side (thirds), with one fixed mix of cells for every step of d.
- About 12 of 100 MLB fouls carry no launch angle or exit speed. They are kept as their own class and every result was bounded both ways about them.
- "Ours" = our simulator, four simulated seasons, every swing recorded, read with the same code.

TABLE 1. Of 100 touched balls, by d (held depth, pitch kind, strikes)
d:                    -8    -6    -4    -2     0    +2    +4    +6    +8
MLB fair             46.0  43.6  43.5  44.7  48.0  51.3  54.3  56.3  57.8
Ours fair            48.6  48.3  48.7  48.3  48.3  48.5  48.3  48.0  49.6
MLB foul, launch under -20    9.6   9.8  10.3   9.8   8.6   7.3   6.6   6.4   6.8
Ours                         11.6  11.2  11.0  10.4  10.1   9.7   9.5   9.1   8.8
MLB foul, -20 to 25           9.3   9.8   9.3   9.7  10.6  11.7  12.2  11.6  10.4
Ours                         13.0  12.9  12.7  13.1  13.3  13.2  13.0  13.3  13.1
MLB foul, 25 to 50           14.3  15.0  14.7  14.4  13.7  12.0  10.3   9.4   9.4
Ours                         16.0  16.1  16.5  16.9  17.1  17.2  17.5  17.4  17.3
MLB foul, 50 up              16.2  17.1  16.9  15.3  12.7  10.4   9.3   9.3  11.0
Ours                         10.8  11.5  11.2  11.4  11.3  11.4  11.6  12.3  11.2
MLB foul, no reading          4.6   4.7   5.4   6.0   6.4   7.3   7.3   7.1   4.5
With the pitch's height and side held too: MLB fouls launched 25 up go 31.3 to 20.1 from d = -4 to +4, fair 43.4 to 53.6 (1.24 points per mph). Ours 27.6 to 27.9 and 49.5 to 49.7.
The same by pitch kind, fair share from -4 to +4: fastballs 41.2 to 52.2, breaking 46.4 to 56.9, off-speed 48.0 to 58.9. MLB's three seasons agree within about 1 point at every step.
MLB fair share's slope in points per mph: raw 1.90; same depth 1.43; same depth and same bat direction 1.40. So depth explains a quarter and the bat's horizontal direction nothing more.

TABLE 2. The turn (launch angle minus attack angle), all balls with a reading, by d
d:                    -8    -6    -4    -2     0    +2    +4    +6    +8
MLB SD (degrees)     40.0  39.7  39.2  37.4  35.1  32.9  31.9  31.9  33.3
Ours SD              36.3  35.9  35.6  35.3  34.9  34.7  34.4  34.3  33.7
MLB 10th / 50th / 90th percentile: at -4: -49, 18, 57; at 0: -43, 14, 53; at +4: -37, 10, 50
Ours: at -4: -42, 12, 51; at 0: -41, 12, 50; at +4: -40, 13, 50
Ratio of the SD at +4 to the SD at -4: MLB 0.814 (each season 0.818, 0.818, 0.810). Ours 0.968.
How the MLB ratio holds up:
- inside the cells only (no spread of cell means): 0.837; with the pitch's height and side held: 0.826
- within each hitter (539 hitters with 300 or more balls), inside depth x strikes: 0.840
- by the width of the middle half of the balls (interquartile range): 0.76 (58 degrees to 44)
- by the 90th minus 10th percentile: 0.82 (106 degrees to 87)
- pitches in the strike zone 0.81; out of the zone 0.86; under two strikes 0.80; two strikes 0.85
- pitch height low, middle, high third: 0.82, 0.79, 0.89
- fastballs, breaking, off-speed: 0.83, 0.82, 0.83
- only swings of 60 mph or more: 0.81; 65 or more: 0.81
- by contact depth (pitch held), from deep to far out front: 0.85, 0.84, 0.80, 0.80, 0.83, 0.86
- launch angle alone (no bat reading used except to sort the swings): 0.85
- fair balls alone 0.84; fouls alone 0.87
- unread fouls filled five plausible ways: 0.81 to 0.85; an adverse fill at each step's own 5th and 95th percentile: 0.93
Share of turns more than 30 degrees off the bat's path, either way, of 100 balls with a reading: MLB 56.0 at d = -4, 40.1 at +4. Over +30: 37.3 and 28.0. Under -30: 18.9 and 13.0. So about four fifths of what leaves the middle goes out both ways equally.
The turn's MEAN does not move once the pitch's height is held (9.9 to 9.5). Without holding height it seems to fall (11.4 to 8.3), because MLB's slower swings are on high pitches far more often (41.5 of 100 in the top third of height at d = -4, 23.8 at +4). By height the mean moves opposite ways: on high pitches the slow swing is 5 degrees farther under the ball, on low pitches 3 degrees farther over it.
One thing we cannot tell apart: Statcast's attack angle itself scatters more on slow swings (on MISSED swings its SD is 15.1, 14.7, 13.9, 13.1, 12.0, 11.0, 10.0, 9.1, 8.6 from d = -8 to +8). Tracker or swing?

TABLE 3. Bat speed itself
Spread of d inside cells (pitch kind x depth x strikes), touched balls: MLB SD 4.18 (seasons 4.26, 4.16, 4.12); 10th, 25th, 50th, 75th, 90th percentile -5.16, -2.31, 0.30, 2.65, 4.76. Ours SD 4.57; -5.97, -2.49, 0.47, 3.03, 5.31.
The median MLB hitter's own SD inside the cells: 4.05 mph (10th to 90th hitter 3.48 to 4.58). By pitch kind: fastballs 3.91, breaking 4.63, off-speed 4.46. Two strikes 4.45, fewer 4.01.
With no 50 mph floor MLB's SD is 5.01: it has very slow part-swings (7.5 of 100 of its misses are under 50 mph).
We assumed the tracker's bat-speed error is 1.0 to 1.5 mph per swing. We have found no published figure.

TABLE 4. Bat speed, timing and misses (fastballs)
By where the bat points at contact (Statcast attack_direction), nine steps of 10 degrees from far to the pull side to far to the opposite field:
mean d (mph):        +1.9  +3.1  +3.5  +3.1  +2.2  +0.8  -1.0  -3.2  -6.9
missed of 100 swings:  69    42    22    13    11    14    20    31    47
Direction and contact depth correlate -0.85 on touched fastballs, so direction here is a stand-in for timing: a bat pointing to the opposite field is a late swing.
Points of misses per mph of d: +1.27 at the same pitch and count; +2.80 once the bat's direction is also held (that is, at the same timing); by contact depth from deepest (latest) to farthest out front: 4.00, 4.75, 3.69, 2.60, 1.53, 1.03, 0.56. Slow pitches: +0.5 and +1.2.
MLB's missed fastball swings average 0.35 mph under the hitter's mean.
Bat speed gained per inch of contact depth farther out front: 0.26 mph overall, 0.39 on inside pitches.

WHAT OUR SIMULATOR DOES (so you can see what is missing)
- Each swing draws a timing error, a speed of its own (a normal draw, SD about 3.4 mph), and a vertical "where" error that decides whether the bat reaches the ball at all. Late swings, reaching swings and two-strike swings are slowed by fixed amounts.
- For a ball that is touched, how far above or below center the bat meets it is drawn from a second bell whose spread depends only on the hitter's rating, not on the swing's speed or timing.
- A swing harder than usual misses more (the reach shrinks with the timing error, more for a harder swing).
- A ball met far off center is sent foul by a chance that depends only on how far off center.
So in ours a fast swing and a slow swing by the same hitter at the same pitch meet the ball equally exactly, and Tables 1 and 2 come out flat.

WHAT WE HAVE RULED OUT
- Tracker noise in bat speed: adding noise of 1.0 to 2.5 mph to our own bat speeds moves our ratio toward 1, never away; and launch angle alone shows the narrowing.
- A mix of hitters: it is there within hitters.
- A mix of pitches, counts, zones, check swings: it is there in every cut above, strongest on the cleanest swings (in the zone, under two strikes, 60 mph up: 0.79).
- "The slow swing gets under the ball": the mean does not move at a held pitch height.

QUESTIONS
1. What is known, from biomechanics, motor-control or baseball research, about why a given hitter's slower-than-usual swing is less exact vertically at the same pitch and contact depth? Candidates we can think of: (a) a swing slowed by a late or changed decision (the hitter was fooled, adjusted mid-swing, or checked and went) and the adjustment costs both speed and exactness; (b) a swing on a different plane (an emergency or defensive swing, a shortened two-strike stroke) whose barrel crosses the ball's path more steeply, so the same timing error gives a larger vertical miss; (c) posture and the pitch's height; (d) something in how the tracker measures slow swings. Which of these has evidence, and of what size?
2. Is there published work relating swing speed relative to a hitter's norm (or "swing effort", "A swing" against adjusted swings, swing length, time to contact) to contact quality, foul rate, pop-up rate or the spread of launch angle? Please give numbers where they exist, and say how they were measured.
3. Geometry: for a bat moving on a tilted plane that meets a pitch descending at about 6 degrees, how does the vertical miss (distance between bat axis and ball center at contact) depend on timing error, on the angle between the two paths, and on bat speed? Under which conditions does a slower bat, at the same contact depth, give a larger vertical scatter? Please write the relation in formulas, and say what it predicts for the ratio in Table 2 (0.82 to 0.85 for a swing 8 mph faster).
4. Table 2 says the narrowing is weakest on high pitches (0.89) and strongest on middle ones (0.79), and weaker with two strikes and on chases. What would each of your explanations predict for that pattern?
5. Statcast's attack angle scatters more on slower swings, also on swings that missed (Table 2, last lines). Is anything published on the accuracy of Statcast bat tracking (bat speed, attack angle, attack direction, swing path tilt, intercept point), in particular whether its error grows on slow, late or checked swings, or on swings where the ball is met far from the sweet spot? A per-swing error in mph or degrees would be most useful.
6. Table 4: MLB's bat speed falls steeply when the swing is late (6.9 mph under the hitter's mean when the bat points far to the opposite field) and misses cost 2.8 points per mph at the same timing but 4 to 4.75 on the latest swings. Is a late swing slower only because the bat has not finished speeding up at a deeper contact point (about 0.26 to 0.39 mph per inch in our data), or also because late swings are held-back swings? Is there a published bat-speed-against-time or bat-speed-against-distance curve through the hitting zone?
7. What test on public Statcast columns would separate your explanations for questions 1 and 6? For each of your top causes: name the columns, give the result it predicts in numbers, and say what would prove it wrong. Then name the ONE tie you would build first in a simulator like ours, written as formulas: what should the spread of the vertical contact error depend on, and how strongly?

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer
*(Not sent yet.)*
