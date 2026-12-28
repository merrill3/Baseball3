# Outside question: on curveballs met deep, MLB bats point farther to the opposite field than the contact point says. Why? (Dec 28, 2026; after 547b, 547c)

```
I'm building a baseball simulation calibrated to MLB Statcast bat-tracking data (2024-2026). One part of the swing model fits every pitch type except one pattern I can't explain. I need published knowledge with sources: please search the web (Baseball Savant / Statcast bat-tracking documentation and glossary for attack direction, attack angle, swing path tilt, intercept point; MLB.com and Mike Petriello's and Tom Tango's articles on bat tracking; Driveline Baseball, FanGraphs, Baseball Prospectus articles on contact point, "letting the ball travel", adjustability and swing decisions on breaking balls; biomechanics papers on swing adjustments to off-speed pitches; Alan Nathan's work on bat-ball collision and spray angle). Say clearly what comes from a source and what is your own reasoning.

THE DATA I USE (Statcast, per swing)
- "Place": intercept_ball_minus_batter_pos_y_inches, how far in front of the hitter's body the ball is met (about 20 to 50 inches).
- "Direction": attack_direction, the horizontal direction the bat's sweet spot is moving at contact, in degrees, + toward the pull side.
- All touched balls, fair and foul, 2024-2025 (about 460,000), checked on 2026.

WHAT MY MODEL DOES, AND WHERE IT WORKS
- A hitter is set for the pitcher's own fastball. One timing error (about 17 to 22 ms wide) decides where each pitch is met: slower pitches are met farther out front, in one curve by how many mph the pitch is under that pitcher's fastball, for all pitch types. The pitch's rise, its break and the pitcher's release side shift it a little. This reproduces the contact point's whole distribution for every pitch type within 0.3 inch, and miss rates by type within about 1 point.
- The bat's direction then follows from the place (about 1.5 degrees per inch), with terms for pitch speed, how far inside, and height, plus each hitter's own habit.
- Measurement: at one place, readings of direction scatter by 5.0 degrees; by how much the batted ball's spray angle follows, I estimate that only about 3.1 degrees of that moves the ball and 3.9 degrees does not (camera error, or real bat movement that doesn't matter to the ball).

THE PATTERN I CAN'T EXPLAIN
Curveballs met late. The contact point is right (10th percentile of place within 0.3 inch of MLB's), but at those deep contact points MLB's bats point 2 to 3 degrees farther toward the opposite field than the same place gives on other pitches. Direction's percentiles on curveballs (10th, 25th, 50th, 75th, 90th):
  right-handed hitter v right-handed pitcher:  MLB  -9.2  -0.5   9.2  18.4  25.8 | model  -7.7   0.6   9.4  18.4  25.8
  right v left:                                MLB -12.8  -2.4   8.8  19.1  27.6 | model -10.1  -1.6   7.8  17.2  24.9
  left v left:                                 MLB -10.6  -2.2   7.5  15.7  23.7 | model  -6.8   0.8   9.6  18.3  26.4
  left v right:                                MLB -13.3  -3.2   7.6  17.6  25.9 | model -10.4  -1.9   7.5  16.7  24.8
So the middle and the pulled side fit, and the late side (10th and 25th percentile) doesn't.

Leftover direction (MLB minus what place, speed, inside and height predict; degrees, + pull) by contact point, inches in front:
place from      6     12     18     24     30     36     42     48
four-seam R   +0.7   +0.3   +0.3   +0.8   +1.2   +1.3   +1.2   +0.6
four-seam L   +1.0   +0.5   +0.6   +0.9   +1.2   +1.2   +0.7   -0.3
sinker R      -0.5   -1.0   -0.9   -0.3   +0.4   +0.9   +0.9
sinker L      +1.0   +0.1   -0.3   -0.1   -0.1   -0.2   -0.4
cutter R      -1.7   -1.4   -0.8   -0.3   +0.1   +0.3   +0.7    0.0
cutter L      -2.4   -2.4   -1.6   -0.5   +0.3   +0.6   +0.9   +0.2
slider R      -1.2   -1.2   -1.1   -0.6   -0.3   -0.1   -0.2   -0.3
slider L      -1.2   -1.6   -1.3   -0.7   -0.4   -0.3   -0.2   -0.2
curve R              -2.2   -2.1   -1.6   -1.1   -0.7   -0.7   -0.6
curve L       -2.4   -3.2   -2.2   -1.9   -1.6   -1.3   -1.4   -1.2
changeup R    +0.5    0.0   -0.3   -0.4   -0.2   -0.2   -0.2   -0.1
changeup L    +2.4   +1.0   +0.2   -0.3   -0.8   -1.2   -1.4   -1.5
So breaking pitches met deep (cutters, sliders, curves) show bats pointing more to the opposite field than fastballs met at the same depth, most of all curves; far out front the difference nearly vanishes.

WHAT I TRIED
- One slope "degrees per mph slower than his fastball, per foot of depth" does not hold inside pitch types: it is -0.1 inside four-seamers and +0.8 inside curves and sliders. The same with pitch speed (+0.6 inside four-seamers, -0.6 inside curves) and with vertical movement (+0.75 and -0.39). So it is not simply speed, the speed gap, or rise.
- Bat speed is held. Height and inside/outside location are held. Each hitter is compared with himself.
- A second leftover with no cause: changeups are met 1.1 inches farther out front than their speed gap, movement and release side predict (same in 2026).

QUESTIONS
1. When a hitter recognizes a breaking ball and is early, how does the swing change (staying back, "letting it travel", holding the front side, hands staying inside, the barrel lagging, one-handed finishes)? Does a deliberately deep contact on a breaking ball have a different bat orientation and direction of travel than being simply late on a fastball at the same depth? Any measured numbers?
2. How exactly does Statcast define and compute attack direction, attack angle and the intercept point (which frame, which point on the bat, relative to what)? What accuracy or noise does MLB or anyone report for them? Are there known biases with pitch height, swing tilt, or on off-speed swings where the bat decelerates or the hitter is fooled?
3. Geometry: for a tilted swing plane, how are the bat's horizontal direction and its vertical attack angle tied to contact depth and pitch height? Would a pitch dropping steeply (a curve's descent of 8 to 10 degrees at the plate against a fastball's 5) change the horizontal direction read at the same depth?
4. Is there published work on contact depth and spray by pitch type: are breaking balls hit the other way more when met deep than fastballs at the same depth?
5. Selection: I only see swings that touched the ball. On a curve met deep, could the swings that still touch it be a special kind (shortened, defensive two-strike swings) rather than the ordinary swing arriving late? How would I test that with public columns (count, bat speed, swing length, swing path tilt)?
6. Why would changeups be met about an inch farther out front than their speed and movement predict? (Arm speed deception: the hitter reads fastball longer?)
7. For a simple simulation: what one or two extra terms would you add to the bat's direction so that deep contact on breaking balls points more to the opposite field, without a separate table for each pitch type? Please check any proposal against my leftover table above.

Please answer each question separately, with numbers and sources where they exist.
```

*What we'll do with the answer:* test each claim on MLB's swings (the two-strike and swing-length splits first), then test the bat's door again on paper (547c). Nothing is built from it untested.
