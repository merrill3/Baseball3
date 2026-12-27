You are helping me find out why MLB hitters make weaker contact against a pitcher who throws with the same hand (left-handed hitter against left-handed pitcher, right against right). I'm building a physics-based baseball simulator and want the real cause, not a fitted bonus. I need your web search (studies, bat-tracking research, vision and motor-control research, hitting coaches) and your reasoning, not code. Everything below is measured. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
I found one cause that explains WHERE over the plate the pitcher's hand matters. After removing it, a flat gap is left everywhere: against the same hand, hitters square the ball up a little less, and left-handed hitters also swing 1.1 mph slower. I have no cause for that flat part.

=== DATA ===
MLB Statcast, every pitch of 2024 to 2026. Switch hitters are out. The SAME hitters are compared against both hands, each weighted equally on both sides. All gaps are "opposite hand less same hand", at the same pitch type and the same place (0.1 ft by 0.4 ft cells). "Squared up" = exit speed as a percent of the most that swing and pitch could give (1.23 x bat speed + 0.2116 x 0.915 x pitch speed), so it already takes out bat speed and pitch speed; bat speed is also held within 3 mph.
Size of the whole effect: left-handed hitters gain 43.5 points of wOBA against the opposite hand, right-handed 19.3.

A) Before removing anything, by where the pitch crosses (feet from the middle of the plate; minus = away from the hitter, plus = inside)
                         past -.9   -.9 to -.6  -.6 to -.2  -.2 to .2  .2 to .6  .6 to .9  past .9
LEFT-HANDED HITTERS
squared up, points         +5.3       +3.6        +2.4        +0.8      -0.7      -1.5      -1.9
exit speed, mph            +5.7       +4.3        +3.5        +1.8      +0.1      -0.8      -2.3
misses per 100 swings     -12.4       -5.5        -3.8        -3.0      -2.7      -1.1      +2.0
bat speed, mph             +1.4       +1.5        +1.6        +1.2      +1.0      +0.8      +1.6
RIGHT-HANDED HITTERS
squared up, points         +3.6       +2.9        +1.5        +0.1      -0.9      -1.8      -2.0
exit speed, mph            +3.7       +3.0        +1.6        +0.1      -1.1      -2.1      -2.4
misses per 100 swings      -6.6       -3.0        -1.2        -0.9      -0.8      -0.7       0.0
bat speed, mph             +0.7       +0.4        +0.4        +0.2      +0.1      +0.1      +1.1
(errors: squared up .1 to .6, misses .3 to .9, bat speed .1 to .2)

B) The cause I found for that slope: the pitch's crossing angle. A pitch travelling AWAY from the hitter acts as if it were farther away than where it crosses the plate; one travelling IN acts as if it were farther in. Size: about .04 to .09 ft of place for each degree. I find it among same-handed pitchers alone and among opposite-handed pitchers alone, in each of three seasons, for misses, squared-up contact and exit speed.
Mean crossing angle in degrees toward the hitter, opposite / same hand, left-handed hitters: four-seamers +1.3/-1.7, sinkers +0.6/-0.9, cutters +2.4/-2.9, sliders +2.6/-3.2, sweepers +3.8/-4.4, curves +2.8/-3.1, changeups +0.4/-0.6. Right-handed hitters nearly the same.

C) What is left after moving every pitch's place by .04 ft a degree
                         past -.9   -.9 to -.6  -.6 to -.2  -.2 to .2  .2 to .6  .6 to .9  past .9    ALL
LEFT  squared up           +1.9       +1.1        +1.3        +0.9      +0.8      +1.1      +0.7     +1.0
      exit speed           +2.5       +1.6        +2.1        +1.8      +1.9      +2.2      +1.9     +1.9
      misses               -7.2       -1.0        -2.2        -2.1      -2.7      -2.1      -2.9     -2.4
      bat speed            +0.3       +0.7        +1.0        +1.0      +1.2      +1.4      +2.8     +1.1
RIGHT squared up           +1.1       +0.5        +0.5        +0.6      +0.8      +0.5      +1.2     +0.6
      exit speed           +1.0       +0.2        +0.3        +0.5      +0.9      +0.8      +1.4     +0.6
      misses               -1.4       -1.1        +0.6        -0.1      -0.6      -1.5      -3.6     -0.4
      bat speed            -0.3       -0.2         0.0        +0.1      +0.3      +0.8      +1.7     +0.2
(With a larger shift, .08, the slope turns over and the flat part stays: squared up +1.3 left, +0.9 right.)

D) The whole curve of squared-up contact, not just the average (before removing anything; share of balls in play, percent)
squared up %              under 50  50-60  60-70  70-80  80-90  90-95  95 up
LEFT  against same hand      1.5     3.7    10.1   18.6   27.7   17.4   21.0
      opposite less same    -0.3    -0.5    -1.2   -1.5   +0.4   +1.3   +1.7
RIGHT against same hand      1.4     3.4    10.2   18.6   28.5   17.7   20.2
      opposite less same     0.0    -0.1    -0.7   -0.7   +0.2    0.0   +1.4
So the whole curve moves a little; it is not a few terrible swings.

E) The same gap by launch angle (degrees) and by pitch type (squared up, points; before removing anything)
launch             under -25  -25..-10  -10..0  0..8  8..16  16..24  24..32  32..45  45 up
LEFT                  +2.0      +1.2     +1.5   +0.5   +0.9    +0.6    +0.3    -0.1    0.0
RIGHT                 +0.9      +0.7     +0.8   +0.8   +0.7    +0.1    -0.1    +0.1   -0.4
type           four-seam  sinker  cutter  slider  sweeper  curve  changeup
LEFT              -0.2     +2.1    +2.3    +1.8    +1.3    +1.0    +1.3
RIGHT             -0.4     +2.0    +1.2    +0.8    -0.4    +0.5    +0.6

F) What else moves with the hand, at the same type, place, strikes and bat speed (opposite less same; left / right)
swing path tilt +1.0 / +0.9 degrees (steeper against the opposite hand); attack angle -0.6 / -0.3; bat direction +1.5 / +1.4 degrees; contact 1.1 / 0.5 inches less far out front; ball .5 / .1 inches nearer the hitter's body sideways.
Balls beaten into the ground are more common against the same hand (fouls and fair balls below -25 degrees: 3.1 more per 100 balls touched for left, 2.3 for right). Same-handed sinkers leave 12 degrees (left) and 7 degrees (right) lower.

G) Left-handed PITCHERS seem harder for everyone: hitters of both sides swing about .46 mph slower against them and miss 1.0 more per 100, though they throw 1.7 mph slower. Hitters see left-handers in roughly a quarter of their plate appearances.

H) Survivor bias, checked: MLB's left-handed hitters who still face left-handers are the ones clubs trust there. By how often they face them, the wOBA gap is +66 (least often), +45, +36 (most often). In Triple-A the exit speed gap is about the same as in MLB (+3.2 and +1.2 mph; MLB +3.5 and +1.0).

=== MY SIMULATOR ===
Each swing has a timing error (ms) and a place error (inches, up and down) with a spread for each hitter. The ball then meets the bat at a point along it and around it, and a collision gives speed and launch. Today it knows nothing about the hand except a small bonus to pitch recognition, so it has exit speed gaps of only 1 to 2 mph on breaking balls, and a platoon edge of 9 and 4 wOBA points. I tried a flat bonus (faster swing, fewer misses, a ball met nearer the bat's center): wOBA came out right (+47, +21) but strikeouts fell twice as much as in MLB.

=== WHAT I'M ASKING ===
1. What causes the FLAT part (table C): squared up 1.0 and .6 points less against the same hand at every place, and the 1.1 mph slower swing for left-handed hitters only? Give your candidates in order of likelihood. For each: how it works, evidence from published work (link it, and say whether it is measured or an opinion), its size in my units, and which rows of my tables fit or don't fit.
2. Please consider at least these, and any I missed: later or worse pickup of the release point; fewer lefties seen in a career (practice); fear or bailing out (front shoulder, stride direction); a later decision to swing and so a rushed or checked swing; the crossing angle making the bat's path and the ball's path meet for a shorter time, so that depth errors cost more; gyro or seam effects; clubs' choice of which pitchers face which hitters; Savant's own measuring error by side.
3. Is it one cause with my crossing angle, or a second one? Why would a degree of crossing angle be worth .04 to .09 ft (which is the ball's sideways travel over the last 2.5 to 5 feet)? Is that where the hitter stops correcting the swing?
4. For your top TWO candidates: the exact test I can run on Statcast data, the number you predict with a range, and the result that would prove you wrong. Please choose tests where the two candidates predict different results.
5. If the cause is "hitters see fewer left-handers", the gap should shrink for hitters who see more of them and in the years after they meet them. Do published studies show learning like that, and how large?

Rules for the answer: compare whole distributions, not only averages. Watch for survivor bias (MLB players are the ones who made it). Mark every claim as measured, published opinion, or your own guess. If the honest answer is "nobody knows", say so and tell me which test would narrow it down most.
