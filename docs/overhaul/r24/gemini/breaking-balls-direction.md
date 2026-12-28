# Outside question 12: three cells of the bat's direction on sliders and curves (Dec 28, 2026)

The facts are the bat session's sheet (`tools/lib/audit/r24-07b2g1j/q12-facts.md`), word for word; the architect's opening and questions 6 and 7 add no number. Given to the owner Dec 28. The answer is tested before anything is built on it (`state.md` 576a, 577a).

```
I'm building a baseball simulation whose swing model is checked against MLB's public Statcast bat-tracking data (Baseball Savant, 2024 to 2026: attack direction, attack angle, the intercept point of bat and ball, bat speed). Three of its checks miss and we have found no cause after several rounds of our own. I'd like help finding one. Please use web search for published sources (Savant's bat-tracking glossary and CSV notes, MLB.com, Tom Tango's blog, FanGraphs, Baseball Prospectus, Driveline and other swing research, papers on batting biomechanics and timing), and keep three things apart in your answer: (a) what is published, with the source; (b) your own reasoning; (c) guesses. Push back wherever our own tables contradict our framing, say so if a number looks wrong or mislabelled, and tell us if we are reading one of Savant's fields in a way its definition doesn't support.

Everything below the line is our fact sheet. Every number in it was taken from a run, not from memory.

----------------------------------------------------------------------
FACT SHEET for outside question 12 (7b2g1k; every number from out/q12.txt, out/q12b.txt, out/q12-forms.txt, out/fresh.txt, or, for the m8 form, ../r24-07b2g1i/out/meas-m8.json and out/point.txt there; 2024 and 2025 regular seasons unless said, 2026 kept apart)

THE PROBLEM. Our model of the swing is given MLB's own pitches and asked which way the bat points when it touches the ball. In 63 checks it is outside its limit in a few, and three have no cause:
   right-handed hitters v left-handers' sliders, the 10th: 2.6 degrees too little toward the opposite field; left-handed hitters v right-handers' curves, the 10th: 2.3 too little; right-handed hitters v right-handers' curves, the middle: 1.4 too little toward the pull side (2026: 2.2).
   Why? And is it three causes, or one that every pitch shares?

Words. "Direction": Savant's attack direction, the way the bat's sweet spot moves across the field at contact, degrees; plus is the hitter's pull side. "Place": how far in front of the body the ball is met, inches. "Touched": fouls and fair balls; nothing here sees a miss. "Pairs" name the HITTER first: RvL is a right-handed hitter against a left-handed pitcher. "Slider" counts sweepers and slurves (RvL: 9,277 sliders, 3,695 sweepers, 417 slurves); "curve" counts knuckle curves. "Ours" is our model, six runs averaged. Errors in brackets redraw the pitchers and the hitters and add the two. "Less" is ours less MLB.

1. HOW OUR MODEL GETS A DIRECTION (the m8 form)
   1. Each swing has a timing error in ms: a middle set by how many mph the pitch is under that pitcher's fastball, a spread, and shifts, one of them by the count (the same ms on every kind of pitch).
   2. The timing error, times the pitch's speed, gives the place; plus 4.41 in farther out a foot inside, .57 a foot inside for each degree the ball comes toward the hitter.
   3. Direction = 1.513 degrees for each inch farther out (MLB 1.55 to 1.57), a little less on slower pitches: times (mph / 88)^.55.
   4. The bat turns more an inch on inside and on high balls. A foot inside: fastballs +.258, cutters +.188, slow pitches +.130. A foot higher: +.195, +.191, +.156.
   5. Plus 3.03 a foot inside, less .99 a foot higher, and a scatter of 3.1 degrees.
   6. Nothing in it is special to a slider or a curve but its speed, break and place over the plate.

2. THE THREE CELLS, WHOLE SPREAD (5 10 25 50 75 90 95)
   RvL slider, 13,389 touched of 19,052 swings, 201 pitchers, 480 hitters. Missed of 100: MLB 29.7, ours 25.3
     direction MLB   -20.3 -13.7  -3.2  +8.5 +19.4 +28.1 +33.1
               ours  -16.4 -11.2  -2.3  +7.7 +17.7 +26.7 +32.1
               less   +3.8  +2.6   +.9   -.7  -1.6  -1.4  -1.1   (.7 .5 .5 .5 .4 .4 .4)
     place     MLB    18.9  22.6  28.5  35.2  41.4  46.5  49.3
               ours   19.7  23.0  28.5  34.7  41.0  46.6  49.9
     2026 less        +2.4  +1.5   -.3  -1.7  -2.2  -2.0  -1.9   (7,349 touched)
   LvR curve, 13,661 of 19,250, 342 pitchers, 338 hitters. Missed 29.0, 28.4
     direction MLB   -19.2 -13.2  -3.1  +7.6 +17.7 +26.1 +30.9
               ours  -16.4 -11.2  -2.4  +7.3 +16.7 +25.1 +30.2
               less   +2.9  +2.1   +.7   -.3  -1.0  -1.0   -.7   (.7 .5 .5 .5 .5 .5 .5)
     place     MLB    19.5  23.0  29.3  36.0  42.2  47.3  50.1
               ours   20.3  23.6  29.4  35.7  41.9  47.4  50.6
     2026 less        +3.5  +2.2  +1.0   -.4   -.7   -.7   -.3   (7,418 touched)
   RvR curve, 8,602 of 12,255, 329 pitchers, 391 hitters. Missed 29.8, 33.5
     direction MLB   -15.2  -9.4   -.7  +9.0 +18.2 +25.7 +30.1
               ours  -13.7  -9.0  -1.0  +7.7 +16.1 +24.0 +28.8
               less   +1.5   +.4   -.4  -1.3  -2.0  -1.7  -1.3   (.6 .6 .5 .4 .5 .4 .4)
     place     MLB    21.4  24.8  30.4  36.5  42.2  47.1  49.7
               ours   22.2  25.3  30.5  36.4  42.1  47.3  50.6
     2026 less         +.5   -.2  -1.1  -2.1  -2.8  -2.5  -2.7   (3,497 touched)
   So all three are short in both tails: our bats point too much the same way. The 10th fails in two, the middle in one, because of where each curve sits.

3. THE SAME CELLS CUT (direction, less, 10 50 90; 2026 after the bar)
                                RvL slider                         LvR curve                         RvR curve
   no strikes              +4.9  +.2  -.9 | +2.3  -.6 -1.5   +4.6 +1.9  +.9 | +4.0 +1.6  +.8   +2.9  +.5  +.5 | +1.5  -.4  -.7
   one strike              +3.5  -.1 -1.1 | +2.1 -1.7 -2.2   +2.8  +.2  -.5 | +2.2  -.4 -1.0    +.7 -1.0  -.9 |  -.7 -1.2 -1.8
   two strikes             +1.0 -1.7 -1.9 |  +.6 -2.1 -2.0   +1.0 -1.4 -2.4 | +1.8 -1.5 -1.2    -.3 -2.1 -3.0 |  -.3 -3.1 -3.4
   slowest third           +3.0 -1.5 -1.4 |  +.8 -3.1 -1.5   +1.4 -1.5 -1.6 | +1.3 -2.3 -1.0   -2.8 -3.3 -2.7 | -3.5 -5.5 -4.5
   fastest third           +2.8  +.1 -1.5 | +2.2  -.4 -1.6   +3.5 +1.0  +.7 | +3.3  +.7  +.4   +2.4  +.5  +.1 | +2.0  +.3   .0
   low balls               +1.4  -.3  -.2 |  +.4 -1.4 -1.0    +.3  -.8 -1.7 |  -.8 -1.4  -.2    -.7 -1.4 -1.1 | -1.2 -1.9 -1.4
   high balls              +4.0  -.7 -4.1 | +2.0 -1.7 -6.0   +3.2  +.3  -.6 | +3.8 +1.1  -.4   +1.6  -.8 -1.5 | +1.5 -1.6 -3.1
   outside third           +3.1  +.2 -1.4 | +1.9 -1.0 -1.7   +2.0  +.4  +.9 | +3.2  +.9  +.5    +.5  -.9  -.8 | -1.3 -1.4  -.6
   inside third             +.6 -2.4 -2.0 |  +.2 -2.8 -2.4    -.2 -2.3 -1.4 | +1.2 -1.8  -.9   +1.1 -1.7 -1.7 |  +.7 -2.9 -3.5
   fair balls only         +1.1  +.4  +.1 |  +.8  -.2  -.7   +1.4  +.4  -.3 | +1.3  +.3  +.2    -.4 -1.0 -1.7 |  -.8 -1.4 -1.7
   A row's error is about .5 to 1.2 (out/q12.txt has each). Thirds are the cell's own: slowest is under 82.1, 79.2, 79.1 mph; fastest over 85.7, 82.0, 82.5; low under 1.7, 1.5, 1.6 ft; high over 2.3, 2.1, 2.2 ft; outside and inside by the cell's own thirds.
   What MLB does by the count, 10th of the direction: RvL sliders -13 -14 -14 with none, one and two strikes; ours -8 -11 -13. LvR curves -12 -13 -14; ours -7 -11 -13. MLB's bats hardly change with the count, ours do.
   By where met (middle of the direction at the same place, MLB | ours):
                 RvL slider        LvR curve         RvR curve
   under 20 in   -22.2 | -18.6     -21.6 | -19.0     -18.8 | -17.6
   20 to 25      -11.1 |  -9.5     -11.5 | -10.5     -10.6 |  -9.7
   25 to 30       -3.5 |  -2.4      -4.2 |  -3.6      -3.0 |  -3.7
   30 to 36       +5.4 |  +5.5      +4.1 |  +3.9      +4.5 |  +3.7
   36 to 42      +14.7 | +13.8     +12.0 | +11.8     +12.2 | +11.1
   42 up         +25.5 | +24.7     +22.3 | +22.2     +22.2 | +20.8
   Give ours MLB's own places and what is left at 10 50 90 is: RvL slider +2.0 -.2 -1.4 (2026 +1.5 -.7 -1.4); LvR curve +1.4 .0 -1.0 (+2.0 +.6 -.2); RvR curve .0 -1.2 -2.0 (+.1 -1.3 -2.0). So most of each miss is the bat's direction at the same place, not the place: ours turns too little an inch at both ends.

4. WHAT THE NEIGHBOURS DO (less, 10 50 90, whole cells; 2026 after the bar; out/q12-forms.txt)
   slider  RvR  +.8 -.7 -.7 | +.1 -1.5 -1.1    LvL +2.3 +1.1 +.9 | +.6 +.1 +.7     LvR +1.2 -.6 -.7 | +1.4 -.2 -.5
   curve   RvL +1.8 -.9 -1.3 | +2.0 -1.8 -2.3  LvL +1.8 +.3 +1.8 | +1.3 -.1 -.9
   The other pairs mostly show the same signs, smaller; left v left is up at every point. The three leads of part 3, in every pair (out/q12b.txt, four runs):
   A. The count. From no strikes to two, the 10th of "less" falls in every kind and pair with enough swings: sliders +2.8 to +.1 (RvR), +4.8 to +1.1 (RvL), +4.0 to +1.3 (LvL), +3.2 to +.6 (LvR); curves +3.5 to -.2, +4.5 to .0, +4.7 to +1.0; four-seamers +.2 to -1.8, +1.7 to +.3, +1.9 to +1.0, +.8 to -1.7. 2026 falls in every one too (RvL cutters and changeups by only .1 and .2). So with two strikes ours turns farther to the opposite field than MLB's, mostly by 1 to 4.5 degrees.
   B. Speed inside a kind. RvR curves: slow -2.3 -3.4 -2.4, fast +2.8 +.4 +.2. RvR sliders -.5 -1.5 -.5 and +1.6 -.1 -.3. RvR changeups -.1 -2.5 -2.5 and +2.2 +.8 +.5. MLB's middle on RvR curves goes from +14 (slow) to +4 (fast), ours +11 to +5. The two halves cancel in the whole cell.
   C. Height. High sliders at the 90th: -2.6 (RvR), -3.9 (RvL), -1.0 (LvL), -3.6 (LvR); 2026 -2.9 -6.6 -1.5 -2.7. High cutters -2.9 -4.3 -3.1 -3.6. High changeups -3.0 -2.3 -.2 -1.9. Low ones are +.6 to +2.9 but for RvL sliders (-.3). Curves show it less. These cancel too.

5. WHAT WAS RULED OUT, AND HOW (measured)
   - The model's own draws: eight fresh sets of draws, each cell failed in all eight (2026: RvR curve middle 8 of 8, LvR curve 10th 6 of 8, RvL slider 10th 3 of 8, where the miss is +1.5).
   - Who throws and who hits: 3 to 5 errors by people, in the table above.
   - Arm angle: no steady slope. RvL slider 10th +2.8 +2.9 +1.8 from low arms to high, LvR curve +2.5 +2.1 +1.5. RvR curve's middle -2.4 -.9 -.7 (2026 -3.4 -1.3 -1.9): some, and low arms throw the slow ones? Not read.
   - Kind of slider: sliders +2.0 and sweepers +3.7 at the 10th (2026 +1.2, +1.9). Both have it. Slurves +7.2 on 417.
   - The m8 form's later terms: an older point without them (m4) has RvL slider +2.6 and RvR curve -1.1 already, LvR curve +1.3. So the later terms made only LvR curve's worse.
   Not ruled out: that Savant's direction leans at the ends of the place; that leads A, B and C are one thing.

6. SURVIVORS. Only touched balls have a direction here. Ours miss fewer RvL sliders than MLB (25.3 against 29.7) and more RvR curves (33.5, 29.8), so our touched balls are not the same balls. On fair balls alone the first two misses are half as big (+1.1, +1.4), so much of the 10th is on fouls.

7. WHAT EACH ANSWER WOULD CHANGE (guesses until answered)
   - Hitters don't wait longer on breaking balls with two strikes, only on fastballs: our one shift by the count becomes two. It would help the first two cells and all their neighbours.
   - Slow curves are met with the bat already further round than their speed says: our (mph / 88)^.55, or the middle of the timing by mph under the fastball, is wrong inside a kind.
   - High sliders are pulled more than high fastballs: the turn a foot higher needs to grow for early swings, not only for all.
   - It is the measurement at the ends: we leave the model alone and name the misses.

THE QUESTIONS
   1. Do MLB hitters change WHEN they swing at a breaking ball with two strikes, or only at fastballs? Any measured size, in ms, inches or degrees?
   2. Inside one kind of pitch, how much earlier are hitters on a slow curve than on a hard one from the same pitcher and across pitchers? Is it the speed, or the gap to the fastball?
   3. Is a high hanging slider or cutter pulled by an earlier swing, or by a bat that turns faster at the same place?
   4. At one place in front of the body, why would a real bat's direction be spread wider at both ends than a straight line says? Is it the shape of the swing's arc (more turn an inch when met deep and when met far out)?
   5. Does Savant's attack direction or intercept point have a known lean at very deep or very early contact?

----------------------------------------------------------------------
TWO MORE QUESTIONS
   6. Lead A says our model's bats turn farther to the opposite field with two strikes and MLB's hardly move. Is it published how MLB hitters' contact point, attack direction or swing length change with two strikes (Savant has swing length and bat speed by count)? If they shorten the swing but meet the ball at the same place, what would that look like in these fields?
   7. Which of our numbers or readings is most likely to be misleading us, and what one check on public data would you run first?

```

## The answer in short (Dec 28, 2026; whole in `answers/2026-12-28-1458-1.md`), and what is being tested (`state.md` 576b)

- **Its pushback from our own tables:** (1) not one cause but two: on fair balls alone the right v left slider's and left v right curve's misses halve (they live in fouls), the right v right curve's doesn't; (2) our fix for lead A was aimed wrong: ours matches MLB with two strikes and is 5 degrees off with none, so taking the two-strike shift off breaking balls without mending the start makes it worse; (3) our rule's damper, direction an inch times (mph / 88)^.55, squeezes the spread on slow pitches, and a bat's turn an inch is geometry, not the pitch's speed; (4) at the same place ours pulls right v right curves .7 to 1.4 degrees less than left v right, MLB doesn't: our inside/outside terms; (5) 2026's plate plane again.
- **Published, as it reports:** hitters swing 1.6 mph slower and shorter with two strikes (MLB.com; Albert; Powers and Yurko on timing confounding bat speed and swing length). Nothing public splits swing timing or direction by count and kind of pitch. Savant's leaderboards drop each hitter's slowest swings; the pitch files don't.
- **Its ideas (reasoning):** MLB's 10th is pinned at the back of the zone by fooled fouls at any count; a real bat's direction against place is an arc (steeper at both ends); swings under 60 mph are junk that our model doesn't make.
- **Its one check:** the three cells by fair and foul and by swings under and over 60 mph; place by strikes for fastballs against breaking balls; the slope by pitch speed on competitive swings.
- **Checked by the architect on MLB alone (`tools/lib/audit/r24arch/cut12.py`, `out/cut12-*.txt`; my MLB spreads match the sheet's):**
  - **The count moves fastballs, hardly breaking balls.** Where met, middle, none to two strikes: four-seamers 26.9 to 23.8 in (-3.1; left v right -2.8; 2026 -4.2), right v left sliders 35.4 to 34.9 (-.5; 2026 -1.1), curves -.6 and -.5 (2026 -.9, -.8). *So the session's lead A was right about MLB, and Gemini's caution stands beside it: ours is already MLB's at two strikes.*
  - **Swings under 60 mph are 4 to 6 of 100 touched balls and carry about half of the two 10th-percentile misses:** dropping them moves MLB's 10th by 1.1 (right v left slider), 1.3 (left v right curve), 1.4 (right v right curve); 2026 1.5, 1.5, 2.0.
  - **The damper is too strong, but it isn't nought:** MLB's degrees an inch from 73 to 94 mph go 1.41 to 1.51 (2026: 1.47 to 1.49, flat); the rule's go 1.37 to 1.57.
  - **No arc:** MLB's steps between bands of place don't steepen at the ends (right v left slider 1.65 1.62 1.61 1.60 1.54 from deep to far out).
  - **2026's plane:** our files and the bat session's are on the front plane in every year (572b, 576), so that part doesn't apply.
- **Corrected after the bench (581, 581a):** with the pitch and hitter held, breaking balls move two thirds as far as fastballs by count (the raw middles above overstate it); inside one kind of pitch MLB's speed power is .3 to .5, so the damper is wrong over all kinds and not inside one; ours makes slow swings too (4.6 of 100 at 50 to 60 mph against MLB's 3.6). m9, built from the sizes on MLB alone, fails the rule; the two 10ths didn't move.
