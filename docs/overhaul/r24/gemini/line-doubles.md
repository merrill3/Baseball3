# Outside question: why is a low ball down the line a double so much more often in MLB? (Dec 27, 2026; after 541)

```
I'm building a baseball simulation calibrated to MLB Statcast data (2024-2026). One gap has no cause I can show from public data, and I need sources and reasoning from people who have studied outfield play. Please search the web and cite what you find (Statcast and Baseball Savant documentation and leaderboards, MLB.com and FanGraphs articles, Tom Tango's blog, SABR papers, coaching material on outfield play). Say clearly what is from a source and what is your own reasoning.

THE GAP
Take a low batted ball (launch angle under 14 degrees: a grounder or a low liner) that gets past the infield and is picked up by an outfielder near a foul line. In MLB it is a double far more often than in my simulation, when I send MLB's own batted balls (same exit speed, launch, direction, and each batter's own sprint speed) through my field.

Doubles and triples of 100 such hits, bases empty, by where the outfielder picked the ball up (degrees from center field; -45 is the left-field line, +45 the right-field line):

                              -47 to -42   -42 to -38   left gap   right gap   38 to 42   42 to 47
MLB                               92           70          12         11          56         85
my simulation                     73           39          14         15          37         72

Triples of 100:
MLB                               1.1          0.6         0.4        1.0         4.1        12.8
my simulation                     0.3          0           0.7        1.8         1.0         5.6

A runner on first scores on the hit, of 100 such hits:
MLB                               41           24           4          6          15         40
my simulation                     33            6           7          9           6         21

So the gaps are fine and both lines are short. All three "clocks" (the batter reaching second, the batter reaching third, the runner scoring from first) say the same thing: by the lines, the ball comes back to the infield about 0.8 seconds later in MLB than in my simulation (anything from 0.5 to 1.1 s fits about as well). In the gaps there is no such delay.

WHAT I HAVE RULED OUT (each tested on MLB's own balls)
- It is on low balls only. Balls at 14 to 28 degrees picked up in the same places by the lines are doubles as often as in MLB (89 and 59 of 100 against my 84 and 62).
- Exit speed: soft balls are short by as much as hard ones (under 90 mph at -42: MLB 53, mine 25; 100 mph and up: 83 and 57).
- The grass: letting the ball roll faster or slower mends at most a fifth and breaks the gaps.
- Where outfielders start: my average starting spots are Savant's own. Using MLB's own spread of spots makes the lines slightly worse.
- The throw: in MLB, strong-armed and weak-armed outfielders give up doubles there equally often (71 and 67 of 100); right- and left-handed throwers too (71 and 68).
- The batter's daring: MLB batters are thrown out at second on only 1.3 of 100 tries by the lines (5.1 elsewhere), so they aren't gambling. With a runner on first, when a double costs the defense most, doubles are no rarer (77 of 100 against 70).
- The park: MLB parks differ little more than chance on these balls.
- Runner speed: in MLB slow, middle and fast batters get doubles 63, 72 and 76 times of 100 down the left line; mine 24, 40 and 56. So in MLB even slow runners make it easily, which says the ball is far from coming back in time.

What I could not test, because public data has no time for when the outfielder gets the ball: (a) he reaches it late (a longer run than I think, a slower first move on a ball hit down the line), (b) he reaches it on time but is slow to pick it up and throw (a ball along the side wall or in the corner, a ball moving away from him, a turn of the body), (c) he waits to see whether the ball is fair, (d) the ball gets much deeper than I think before he has it. Note that the written hit location in the public files often isn't the pick-up point, so I can't read how deep MLB's are picked up.

In my simulation a ball past third base rolls on in a straight line at a steady slowing (about 10 ft/s per second), the left fielder runs straight to the point where he can cut it off at full speed after a short first step, picks it up with no time lost, and throws at once.

QUESTIONS
1. What actually happens on a grounder or low liner past third base or first base down the line in MLB? How far does it usually get (the corner, the side wall, the fence), how does it move there (does it curve toward foul ground or along the wall, does it carom), and how long after contact does the outfielder typically have it? Any measured times (Statcast, broadcasts, coaching studies)?
2. Where do MLB corner outfielders stand: how far from the foul line in feet, and how deep? How far must a left fielder run to cut off a ball down the line, and at what angle? Is it true that he usually can't cut it off and must chase it to the wall?
3. How long does an outfielder need from reaching a rolling ball to releasing the throw, when the ball is moving away from him toward the corner, compared with a ball he charges in the gap? Any measured "exchange" or pick-up-to-release times for outfielders?
4. Typical home-to-second times on doubles for slow, average and fast MLB runners (Statcast running splits). With those, how late must the throw arrive for a slow runner to be safe 63 times of 100?
5. Do spin and the ground make a ball hit down the line hug the line or drift into foul territory after it passes the base, away from the fielder? How much?
6. Does anyone publish times or distances for outfielders fielding ground-ball hits (Statcast's arm or "advance" data, Fielding Run Value's throwing part, Tango's work on runner advancement)? Is there public data with the time the outfielder fields the ball?
7. How do other detailed baseball simulations handle balls down the line (a rule that such a ball is a double unless fielded quickly, extra retrieval time in the corner)?
8. What does the hit coordinate in MLB's public files (hc_x, hc_y) mark for a hit: where the ball landed, or where it was fielded?

Please answer each question separately with numbers where they exist, and end with your best account of where the 0.8 seconds comes from, split into parts if you can, and how sure you are.
```

*What we'll do with the answer:* test each part it names on MLB's balls (541's clocks are ready), then build the cause, not a delay. 7b2f2 waits for it; no try is used.

## The answer, in short (Dec 27, 2026; `state.md` 542c; its test is step 7b2f2b, report 544)
Four things, each .15 to .45 s, all by reasoning, none measured: **(1)** picking a ball up while running away from second base and turning to throw (+.35 to +.55 s against a ball charged in the gap); **(2)** the ball's spin carries it toward foul ground and the side wall on every bounce (+.2 to +.4); **(3)** the outfielder waits to see whether the infielder has it and whether it is fair, and takes a safe route so that it can't get past (+.2 to +.35); **(4)** the written mark and relays (+.05 to +.2). **From sources:** corner outfielders stand 295 to 297 ft out, 18 degrees off the line (92 ft from it); an outfielder covers about 35 ft in the first 2.55 s after contact (Savant's Jump); home to second on a double takes 7.6 to 9.2 s, fast to slow; no public file has the time an outfielder gets the ball, except SMT's minor league challenge data (given to entrants only).
