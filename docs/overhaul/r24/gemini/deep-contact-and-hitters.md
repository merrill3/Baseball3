# Outside question 14: balls met deep on sliders and curves, hitters' own middles, and right v right's extra pull (Dec 28, 2026)

The facts are the bat session's sheet (`tools/lib/audit/r24-07b2g1l/q14-facts.md`), word for word; the architect's opening adds no number. Given to the owner Dec 28, 2026 (question 13 is answered and its check is paper 7b2r5f). The answer is tested before anything is built on it.

```
I'm building a baseball simulation whose swing model is checked against MLB's public Statcast bat-tracking data (Baseball Savant, 2024 to 2026). Two things in MLB's data aren't in our model and we lack a cause for them: on sliders and curves met very deep, MLB's bats point further to the opposite field than our model's do, and hitters differ from each other more than ours; and right-handed hitters pull right-handers' changeups and curves more than left-handed hitters do at the same contact point. You answered an earlier question of ours on this (the arc of the swing, junk swings, timing by count, the turn by pitch speed); we tested those, and section 5 below says what failed, so please don't offer them again as the whole answer. Please use web search for published sources (Savant's bat-tracking glossary and CSV notes, its batting-stance and swing-path leaderboards, MLB.com, Tom Tango's blog, FanGraphs, Baseball Prospectus, Driveline, biomechanics papers), and keep three things apart in your answer: (a) what is published, with the source and what was measured; (b) your own reasoning; (c) guesses. Push back wherever our own tables contradict our framing, and say so if a number looks wrong or mislabelled.

Everything below the line is our fact sheet. Every number in it was taken from a run, not from memory.

----------------------------------------------------------------------
FACT SHEET for outside question 14 (7b2g1l; numbers from out/q14.txt, out/q14-2026.txt, out/q14b.txt, out/q14b-2026.txt; where another file, it is named. 2024 and 2025 regular seasons; 2026 kept apart, after a bar or in brackets)

THE PROBLEM. Our model of the swing is given MLB's own pitches and asked which way the bat points when it touches the ball. Two things in MLB's data aren't in it, and we lack a cause:
   (a) At one place of contact, MLB's bats scatter more about their line on sliders and curves than ours: 6.9 to 7.0 degrees against 6.2 to 6.3. Writing this sheet showed most of it is BETWEEN hitters, and that it isn't the main reason for the misses it was blamed for (part 2). What is left is smaller and sharper: balls met very deep.
   (b) Right-handed hitters against right-handers' curves and changeups point the bat further to their pull side than left-handed hitters do against the same pitchers' hand, at the same place, side, height and speed. Ours don't.

Words. "Direction": Savant's attack direction, degrees, plus is the hitter's pull side. "Place": how far in front of the body the ball is met, inches (Savant's intercept point); "deep" is a small number. "Touched": fouls and fair balls; a miss isn't here. Pairs name the HITTER first: RvL is a right-handed hitter, left-handed pitcher. Sliders count sweepers and slurves; curves count knuckle curves. "Ours" is our model (point m9), two runs averaged. "Less" is ours less MLB. Errors in brackets redraw pitchers and hitters.
"The line": for each kind of pitch, direction fitted on place, its extra turn by side, height and speed, and on side, side squared, height and speed; each pair its own middle. "Scatter" is what is left over: its standard deviation, then its 10th, 50th and 90th of 100. Swings of 50 mph up.

1. THE SCATTER, MLB | OURS (n touched in MLB)
                         2024-25                                              2026
   four-seam   160,240   6.84  -8.6  .0 +8.6 | 6.50  -8.4 +.1 +8.3            6.79 | 6.49
   sinker       79,969   6.88  -8.6  .0 +8.6 | 6.47  -8.3  .0 +8.2            6.92 | 6.44
   cutter       37,255   6.94  -8.8  .0 +8.7 | 6.43  -8.3 +.1 +8.2            6.96 | 6.39
   slider       93,755   6.92  -8.7  .0 +8.7 | 6.30  -8.1 +.1 +8.0            6.86 | 6.32
   curve        30,861   6.98  -8.8  .0 +8.7 | 6.24  -8.0  .0 +8.0            6.88 | 6.26
   changeup     61,190   6.70  -8.4  .0 +8.5 | 6.27  -8.1  .0 +8.0            6.69 | 6.24
   MLB's is nearly the same on every kind. Ours shrinks on slow ones.
   Sliders and curves together, cut:
   RvR          54,649   6.77  -8.4 -.1 +8.6 | 6.28  -8.1  .0 +8.0            6.68 | 6.30
   RvL          20,160   6.98  -8.9 +.1 +8.7 | 6.31  -8.1  .0 +8.1            7.00 | 6.31
   LvL          11,426   6.96  -8.8 -.1 +8.7 | 6.28  -8.1 +.1 +8.1            6.84 | 6.30
   LvR          38,381   7.13  -9.0  .0 +8.9 | 6.28  -8.1 +.1 +8.0            7.00 | 6.31
   met 0-20 in   7,064   7.14  -9.2 -.2 +8.9 | 6.36  -8.0 +.3 +8.4            7.52 | 6.42
   20-26        14,026   7.10  -9.3 -.2 +8.6 | 6.35  -8.2 -.1 +8.1            7.11 | 6.35
   26-32        26,054   7.07  -9.0 -.1 +8.9 | 6.26  -8.1  .0 +7.9            7.00 | 6.27
   32-38        32,948   6.97  -8.6 +.1 +8.8 | 6.21  -8.0 +.1 +7.9            6.85 | 6.26
   38-44        26,961   6.76  -8.3 +.2 +8.7 | 6.31  -8.1 +.1 +8.0            6.70 | 6.32
   44-60        17,563   6.68  -8.5 -.3 +8.0 | 6.37  -8.3 +.1 +8.1            6.48 | 6.34
   no strikes   27,934   6.81  -8.5 +.1 +8.6 | 6.31  -7.9 +.2 +8.2            6.75 | 6.29
   one          39,843   6.82  -8.8 -.3 +8.3 | 6.28  -8.1 +.1 +8.1            6.75 | 6.32
   two          56,839   7.07  -8.7 +.1 +9.0 | 6.28  -8.2 -.1 +7.9            6.99 | 6.30
   bat 50-60 mph 4,878   8.27 -11.1 -.5 +9.6 | 6.28  -8.5 -.5 +7.5            8.27 | 6.32
   60-66        16,979   7.37  -9.4 -.1 +9.3 | 6.32  -8.5 -.2 +7.7            7.46 | 6.35
   66-72        46,469   6.83  -8.6  .0 +8.6 | 6.31  -8.1  .0 +8.0            6.84 | 6.34
   72-78        45,367   6.61  -8.3  .0 +8.4 | 6.25  -7.9 +.2 +8.1            6.47 | 6.28
   78 up        10,923   7.29  -8.6 +.2 +9.3 | 6.23  -7.8 +.3 +8.2            7.08 | 6.16
   fouls        60,604   7.00  -7.9 +.9 +9.7 | 6.33  -7.8 +.4 +8.4            6.94 | 6.36
   fair         64,012   6.75  -9.3 -.9 +7.6 | 6.22  -8.3 -.3 +7.6            6.68 | 6.23

2. WHERE THE SCATTER LIVES (measured)
   Inside one hitter (own middle held, corrected for it), and between hitters. MLB | ours, then 2026:
     slider     inside 5.16 | 4.97, between 4.60 | 3.87       inside 4.97 | 5.02, between 4.73 | 3.84
     curve      inside 5.17 | 5.00, between 4.69 | 3.73       inside 4.95 | 5.16, between 4.77 | 3.55
     four-seam  inside 5.10 | 4.97, between 4.55 | 4.18       inside 4.95 | 4.98, between 4.64 | 4.16
   So one MLB hitter scatters about as ours does; MLB's hitters differ more from each other. A hitter's own middle about the line is a trait: fastballs against sliders and curves agree at r .95 (2026 .96), and move one for one (.97, 1.00). True spread of it: MLB 4.36 on fastballs, 4.43 on sliders and curves (2026 4.64, 4.83); ours 3.98, 3.81 (3.70, 3.49).
   Left inside a hitter: balls met under 20 in, 5.56 | 4.91 (2026 5.55 | 4.95); 20 to 26 in 5.19 | 4.91; farther out about even (this row not corrected for the middles).
   Does scatter make the misses we named? The 10th less MLB, as it is; if ours had MLB's scatter at each place; if ours had MLB's middle at each place; both; and MLB's places too:
     RvL slider  +2.5 ; +2.1 ; +.5 ; +.2 ; -.3     2026 +1.5 ; +.9 ; -.1 ; -.6 ; -.4
     LvR curve   +2.2 ; +1.7 ; +1.6 ; +1.1 ; +.3   2026 +1.8 ; +1.4 ; +.9 ; +.4 ; +.2
   Scatter is worth about half a degree. On RvL sliders the miss is the MIDDLE at a given place: deep balls point further to the opposite field than ours.

3. WHAT OUR SCATTER IS MADE OF (sliders; curves; one part taken out at a time)
   as built 6.30 ; 6.25. Without the swing's own random direction (3.1 degrees) 5.47 ; 5.42. Without the camera's error (3.8 degrees, assumed) 5.04 ; 4.98. Without the hitter's own stance (3.1 in, which blurs the place read from the body) 5.78 ; 5.72. Without the hitter's own lean, tied to being early or late, 6.34 ; 6.30. Without all four .39 ; .31. The same sizes on every kind of pitch, place, count and bat speed.

4. (b) THE PAIRS: direction less LvR's, degrees, at the same place, side, height and speed: RvR, RvL, LvL
                 MLB 2024-25                     2026                            ours
   four-seam    +.3 (.4)  -.4 (.4)  -.4 (.3)    +.9 (.5)  +.2 (.4)  -.5 (.3)    +.1 -.1 -.1
   sinker       -.8 (.5)  -.2 (.4) -1.7 (.4)    -.1 (.5)  +.5 (.5) -1.7 (.4)    -.3 +.2 -.2
   cutter       +.8 (.5)   .0 (.5)  +.3 (.4)   +1.3 (.5)  +.3 (.5)  -.4 (.5)    +.3 -.3 +.1
   slider       +.4 (.5)  -.2 (.4)  -.4 (.3)   +1.4 (.5) +1.0 (.5)  -.3 (.3)    +.3  .0 +.2
   curve       +1.3 (.5)  +.2 (.4)  -.1 (.4)   +2.2 (.6) +1.0 (.5)  +.3 (.5)    +.3  .0 +.2
   changeup    +1.1 (.5)  -.1 (.4)  -.8 (.5)   +1.8 (.5)  +.8 (.4)  -.8 (.5)     .0 +.1  .0
   Touched balls: RvR curves 8,602, LvR 13,661; RvR changeups 12,634, LvR 31,233.
   With the ball's rise and its break toward the hitter held too, RvR less LvR: curve +.6 (.6), 2026 +.9 (.6); changeup +1.2 (.6), 2026 +2.4 (.7); slider -.2 (.5), +.7 (.5); four-seam +1.8 (.5), +2.6 (.5). So the curve's offset mostly goes and the changeup's stays; but break and hand go together, so the two are hard to part.
   Not the reason (the curve, 2024-25): fair balls alone +1.5; swings 60 mph up +1.3; switch hitters out +1.5; bat speed and strikes held beside the break +.6, no change.

5. ALREADY OFFERED, AND FAILED (please don't offer again as the whole answer; ../r24arch/out/cut12-2024-25.txt, out/judge.txt)
   - The swing as an arc, more degrees an inch at both ends: RvL sliders by band of place, deep to far out, 1.65 1.62 1.61 1.60 1.54 (raw, swings 60 mph up). No steepening.
   - Junk swings as the whole of it: 50 to 60 mph swings are 3.6 of 100 touched in MLB, 4.6 in ours. With them out on both sides the RvL slider's 10th still misses by 2.3 of its 2.6, the LvR curve's by 1.8 of 2.3.
   - Timing by count and the turn by pitch speed: both resized on MLB alone; neither 10th moved by more than .2 (out/left.txt).

6. SURVIVORS. Only touched balls have a direction. A bat met deep and still touching the ball may be a chosen few. We can't see the misses' side of it in this sheet.

THE QUESTIONS
   1. Why would hitters' own middles differ by 4.4 degrees at the same place? Stance angle, a closed or open front foot, swing path, or where Savant sets the body's zero? Is any of it published by hitter?
   2. When a ball is met under 20 in from the body, why would the bat point further to the opposite field than its line says, on sliders and curves? A bat dragged or thrown at the ball, the wrists not yet turned?
   3. Is that a different swing (defensive, bailed out) that a pitch-by-pitch field could flag: swing length, bat speed for that hitter, attack angle, tilt?
   4. Why would right-handed hitters pull right-handers' changeups (and curves) more than left-handed hitters do at the same place? Something real, or who gets such pitches?
   5. Could Savant's own frame differ by the hitter's side (the body's centre, the cameras)? What check on public data would show it?
   6. How big is Savant's error in attack direction and in the intercept point, and does it grow on deep contact or slow bats? We assume 3.8 degrees.
   7. Which reading here is most likely to mislead us, and what one check would you run first?
```

## The answer (pasted by the owner Dec 28, 2026; saved whole in `answers/2026-12-28-1620-1.md`)
**Its MLB side is tested (`state.md` 591a, `tools/lib/audit/r24arch/out/cut14.txt`): the direction's meaning is right (read at Savant); the 2026 step is real but came over three years and is half or more a changed pool of left-handed hitters, not shown to be the cameras; our files' `plate_x` is the front in all three years. The model's side is the bat session's (note 593). Short form, the architect's:**
- Savant's attack direction is the way the sweet spot is *moving* at contact, not the way the bat points.
- In 2026 every right-handed hitter's cell moved about +.8 degrees against left-handed hitters', on every kind of pitch and against both hands, and MLB's spread inside a hitter fell the same year: it says a tracking or frame change, not hitters. Checks named: by park; switch hitters; spray against attack direction on squared-up balls; the side at contact (`intercept x`) in place of `plate_x`.
- Holding break across right v right and left v right stretches a line over break that doesn't overlap: four-seamers blow up (+1.8), curves vanish (+.6). So "right v right pulls curves and changeups more" may be right-handed hitters against left-handed ones, on every pitch.
- Our own scatter: the hitter's stance and lean work against each other (its sum says about -.40 between them), and our spread between hitters shrinks on slow pitches where MLB's doesn't.
- Left v right curves aren't right v left sliders: where the ball is met carries the curve's miss, the middle carries the slider's.
- Deep contact: the knob still leads, so the sweet spot moves to the opposite field more than the barrel's angle says; and only held-back swings touch a ball that deep (survivors). Fields that could flag it: bat speed against the hitter's own, attack angle against tilt, swing length against the hitter's own, the side at contact.
- Our 3.8 degrees of camera error is likely too large (1.5 to 2.5 on full swings is its guess).
- It says 2026's `plate_x` is at the plate's middle. *Our own files read the front in all three years (576, part 0): to be checked again, not taken.*
