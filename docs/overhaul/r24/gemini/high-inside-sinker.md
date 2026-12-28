# Outside question 10: the high inside sinker from the hitter's own side (Dec 28, 2026)

The facts are the bat session's sheet (`tools/lib/audit/r24-07b2g1i/q10-facts.md`), word for word; the architect's opening and questions 4 and 5 add no number. Given to the owner Dec 28. The answer is tested before anything is built on it (`state.md` 572a).

```
I'm building a baseball simulation whose swing model is checked against MLB's public Statcast bat-tracking data (Baseball Savant, 2024 to 2026). One miss has survived seven rounds of measuring, and I'd like your help finding its cause. Please use web search for published sources (Savant's own definitions, MLB.com, FanGraphs, Baseball Prospectus, Driveline, coaching material, papers), and keep three things apart in your answer: (a) what is published, with the source; (b) your own reasoning; (c) guesses. Push back on my framing wherever my own tables contradict it. If one of my numbers looks wrong or mislabelled, say so.

Everything below the line is our fact sheet. Every number in it was taken from a run, not from memory.

----------------------------------------------------------------------
FACT SHEET for outside question 10 (7b2g1i; every number from out/q10.txt, out/q10b.txt, out/sinker-m8.txt, out/turn3.txt, out/base.txt or 568's tables; 2024 and 2025 regular seasons unless said, 2026 kept apart)

THE PROBLEM. When an MLB hitter touches a high inside sinker from a pitcher of his own hand, above all left on left, his bat is pointed more toward the opposite field at contact than our model of the swing says, by 4 to 7 degrees. Why?

Words. "Direction": Savant's attack direction, the way the bat's sweet spot is moving across the field at contact, in degrees; plus is toward the hitter's pull side. "Place": how far in front of the hitter's body the ball is met, inches (Savant's intercept point against the batter's position). "Side": feet inside of the plate's middle. "High inside": over 2.75 ft high and over .25 ft inside. "Touched": fouls and fair balls. Pairs name the HITTER first: LvL is a left-handed hitter against a left-handed pitcher. Five numbers in a row are the 10th, 25th, 50th, 75th, 90th percentiles; three are the 10th, 50th, 90th. "Ours" is our model swinging at the same MLB pitches, six runs averaged.

1. WHAT WAS READ
   - Savant's search file, one row a pitch: pitch type, speed, release, break, where it crossed, result, and the bat numbers (bat speed, attack direction, intercept point). Swings of 50 mph bat speed and up with the bat numbers present.
   - High inside LvL sinkers: 2,099 touched swings, 158 pitchers. 2026: 1,499, 159 pitchers. 2026 isn't used to set any number.
   - Our model's numbers for how place and direction depend on the pitch were read from ALL MLB's kinds of pitch, not from this group.

2. HOW OUR MODEL GETS A DIRECTION
   - Place: from how late or early he is, plus 4.41 in for each foot inside (.034), plus .57 in more a foot for each degree the ball comes in toward the hitter (.029).
   - Direction: 1.51 degrees toward pull for each inch farther in front (MLB 1.55 to 1.57). On sinkers and four-seamers the bat turns more an inch on inside balls (+.258 a foot) and on high ones (+.195 a foot).

3. THE TABLES
A. High inside, touched, direction. MLB | ours | ours less MLB 10 50 90 (error redrawing pitchers; redrawing hitters)
   sinker LvL      -31 -21 -10  +1 +11 | -24 -15  -5  +4 +13 | +6.8 +4.3 +2.2 (.5 .5 .9; .8 .7 .9)
      2026         -29 -19  -9  +1 +11 | -24 -15  -6  +4 +13 | +4.8 +2.8 +1.8 (.9 .7 .7; 1.2 .8 1.1)
   sinker RvL      -27 -18  -7  +3 +12 | -22 -13  -5  +5 +13 | +5.0 +2.0 +1.5 (1.5 1.3 1.3; 1.3 .9 1.1), only 703 swings; 2026 +4.2 +2.4 .0
   sinker RvR      -26 -17  -6  +4 +13 | -24 -15  -5  +4 +13 | +2.6 +1.0 +.4 (.4 .3 .3; .5 .4 .5); 2026 +2.3 +.4 -.4
   sinker LvR      -24 -15  -6  +3 +13 | -23 -14  -5  +4 +13 | +.5 +1.0 .0 (.9 .6 1.0; 1.0 .7 1.4); 2026 +.3 +.5 +1.9
   four-seam LvL   -23 -15  -4  +6 +15 | -21 -12  -3  +7 +15 | +2.8 +1.2 +.8 (.8 .7 .8; .9 .7 .9); 2026 -.6 -.1 -.9
   four-seam RvR   -20 -12  -2  +7 +15 | -21 -13  -3  +6 +15 | -1.2 -1.1 +.3 (.4 .3 .2; .4 .4 .5); 2026 -.7 -1.4 -.9

B. The same balls, place, in. MLB | ours
   sinker LvL      15 19 24 29 33 | 16 20 25 30 35      2026  15 20 25 30 34 | 16 20 25 30 35
   sinker RvR      16 20 25 30 34 | 16 21 26 30 35      2026  16 21 25 30 34 | 16 21 25 30 35
   four-seam LvL   17 21 26 31 36 | 17 22 27 32 36      2026  18 22 27 32 37 | 17 22 27 31 36

C. Direction at the SAME place, high inside (middle of the group). MLB (swings) | ours
   met at, in        sinker LvL             sinker RvR             four-seam LvL
   under 15        -33.3 (212)  -29.2    -31.1 (536)  -29.8    -28.6 (125)  -28.5
   15 to 20        -22.0 (389)  -17.9    -20.2 (1,064) -17.9   -19.4 (269)  -17.0
   20 to 25        -12.3 (577)  -10.0    -11.5 (1,819) -10.1   -10.2 (440)   -9.2
   25 to 30         -3.7 (478)   -2.2     -2.4 (1,850)  -2.1    -1.8 (492)   -1.6
   30 to 36         +6.1 (334)   +6.5     +7.5 (1,228)  +6.8    +6.4 (425)   +7.5
   36 up           +16.3 (105)  +17.8    +17.9 (419)  +18.0    +16.1 (179)  +18.4
   2026, sinker LvL, the first three rows: -33.6 | -29.9; -21.0 | -18.3; -12.1 | -10.3.
   Give our model MLB's own places and what is left at 10 25 50 75 90 is +4.6 +3.6 +1.8 +.6 -.4 (2026 +4.2 +2.9 +1.7 +1.1 +.5).
   So at the 10th about a third of the miss is where the ball is met and two thirds is the bat pointing farther the opposite way at the same place. At the middle it is more than half the place. The extra is on balls met late (deep), not early.

D. By how wide the pitcher lets go of the ball (feet from the rubber's middle), high inside sinkers, both kinds of hitter, ours less MLB:
                                       touched   direction                       2026
   left-handers, under 1.8 ft            923     +4.8 +2.6  +.4 (.8 .7 1.2; 1.0 .8 1.2)    +2.7  +.9  +.7
                 1.8 to 2.6            1,119     +6.6 +4.5 +3.6 (.8 .6 .9; 1.0 .7 1.1)     +5.5 +2.6 +3.4
                 over 2.6                782     +7.6 +3.6 +1.9 (.7 1.6 1.6; 1.1 .8 1.0)   +5.7 +4.6  -.4
   right-handers, under 1.8            3,592     +1.8  +.5 -1.2 (.6 .5 .5; .6 .5 .6)       +1.2  -.3  +.1
                 1.8 to 2.6            3,250     +2.4 +1.2 +1.7 (.6 .4 .5; .7 .5 .6)       +1.8 +1.0  -.4
                 over 2.6                988     +5.7 +2.2 +2.4 (1.1 .9 1.0; .9 .8 .9)     +5.6 +2.5  +.2
   The miss at the 10th grows with the width for both hands of pitcher, in both sets of years. Left-handers are still 1.5 to 4 degrees worse than right-handers under 2.6 ft. Release height (arm slot) was not read.

E. LvL sinkers, all of them, by nine boxes: place and direction, MLB | ours (swings). 2026's boxes are in out/sinker-m8.txt.
   under 2 ft   outside   266   13 18 24 30 33 | 14 19 24 28 34    -24 -16  -9  -2  +4 | -22 -16  -8  -1  +5
                middle    607   16 21 26 31 36 | 16 21 26 30 35    -21 -13  -5  +3  +9 | -20 -13  -5  +3 +10
                inside    868   18 23 28 33 38 | 19 23 28 33 38    -16  -8  +1  +9 +17 | -15  -8  +1  +9 +17
   2 to 3 ft    outside   819   12 16 21 26 31 | 12 17 22 26 31    -29 -21 -14  -6  +2 | -28 -21 -13  -5  +2
                middle  2,003   14 19 24 30 34 | 14 19 24 29 33    -28 -19 -10  -1  +7 | -25 -17  -9   0  +7
                inside  3,994   16 21 26 31 35 | 17 21 26 31 36    -24 -15  -5  +5 +13 | -21 -12  -3  +6 +15
   over 3 ft    outside   under 150 swings, not read
                middle    425   12 16 21 27 31 | 13 17 22 27 31    -36 -27 -16  -6  +5 | -30 -22 -13  -4  +4
                inside  1,104   14 18 23 28 33 | 15 20 25 30 34    -34 -23 -12   0  +9 | -25 -16  -6  +3 +12
   (Outside is more than .25 ft outside of the middle, inside more than .25 ft inside.)

F. The pitches: LvL sinkers of all heights. mph 88.9 90.8 92.7 95.0 96.9; break toward the hitter, in 11 14 16 17 19; rise, in 1 4 8 11 14; release width, ft 1.1 1.7 2.1 2.8 3.3; angle toward the hitter at the plate, degrees -1.9 -1.1 -.4 +.2 +.9; bat speed 63 67 71 74 77.

G. A second miss in the same box: swings that miss, of 100. LvL sinkers MLB 12.5, ours 18.5 (2026 14.1, 19.1). RvR sinkers 12.5, 18.9 (13.3, 20.4). Four-seamers LvL 28.0, 23.7 (29.1, 23.2). So our hitters miss too many high inside sinkers from their own hand. We don't know if the two misses share a cause.

4. WHAT WE RULED OUT, AND HOW (measured)
   - One year's luck: the group is off in 2024-25 and in 2026, by about 7 errors (pitchers and hitters together) at the 10th and 3 in 2026.
   - A few pitchers or hitters: the errors above redraw each.
   - Speed: under 93 mph +7.4 at the 10th, 93 up +6.0.
   - Two strikes: +4.7 with two strikes, +7.7 with fewer. It isn't a two-strike swing.
   - The ball's sideways angle at the plate, and the hitter's hand: with the place set by the angle, by the hand, or by neither, the high inside 10th reads +6.8 to +9.1.
   - One turn for every ball: letting the bat turn more on inside and high fastballs took the 10th from +11.5 to +6.8, and no further.
   Not ruled out: arm slot; who throws these (wide-release left-handers are few and may differ in other ways); how the tracked bat numbers are worked out on balls met late; that our model misses balls MLB's hitters foul off (G).

5. WHAT EACH ANSWER WOULD CHANGE (all guesses until answered)
   - The hitter sees a wide-release sinker later, or bails out: a term by release width on the place, and perhaps on the direction. It would serve all four pairs.
   - He keeps his hands in and pushes the ball the other way on purpose: the bat's direction at a given place needs its own term for running fastballs in on the hands.
   - The measurement leans on late contact: we leave the model alone and name the miss.
   - No known reason: the bat is built with this miss named.

THE QUESTIONS
   1. How do MLB hitters swing at a high inside sinker from a pitcher of their own hand, above all left on left? Is there film, coaching or tracked work saying the barrel stays back or is pushed the other way?
   2. Does a wide or low arm slot make hitters late, or pull off, against sinkers? Any measured size?
   3. How does Savant work out attack direction and the intercept point on balls met deep, and are they known to lean on jammed contact?

----------------------------------------------------------------------
TWO MORE QUESTIONS
   4. Table D says the miss grows with how wide the pitcher releases the ball, for left- and right-handed pitchers, in both sets of years. Is there published work on release width, arm angle (Savant has published arm angles since 2024) or "deception" changing where and how hitters make contact with sinkers, as apart from whether they miss? If arm angle is the real variable and release width only stands in for it, how would I tell them apart from public data?
   5. Which of my numbers or readings is most likely to be misleading me, and what one check on public data would you run first?

```

## The answer in short (Dec 28, 2026; whole in `answers/2026-12-28-1346-1.md`), and what is being tested (`state.md` 572b)

- **Its pushback from our own tables:** (1) it is a left-handed pitcher's effect more than a same-hand one (10th: left v left +6.8, right v left +5.0, right v right +2.6, left v right +.5); (2) height drives it at least as much as inside (over 3 ft and middle +6 at the 10th; under 2 ft and inside nothing); (3) MLB's sinker and four-seamer part only on balls met deep (table C), and ours is 1.5 to 2.3 degrees too far to pull on balls met 36 in out on both kinds.
- **Published, as it reports:** Savant's CSV notes say `plate_x` and `plate_z` are the front of the plate through 2025 and its middle from 2026. **Checked by the architect: the notes do say so (Savant's page, read Dec 28). But our own files are on the front plane in every year, 2026 too** (the ball worked back to its release fits the front plane within .03 in in six months of three years; `tools/lib/audit/r24arch/plane.py`). *So our 2026 isn't shifted; a file fetched at another time should be checked before use.*
- **Its main idea (reasoning, not published): a lever-arm in the two fields.** The intercept point is where ball met bat; the attack direction is the sweet spot's. On a late, jammed swing the ball meets the bat nearer the hands, which are farther forward than the barrel, so at "the same place" the sweet spot is 4 to 5 in deeper and reads 6 to 8 degrees more the other way. Our model puts contact on the sweet spot.
- **Its one check:** high inside sinkers, the four pairs apart, balls met under 20 in and 20 to 25 in, in three tiers: fouls; fair and not squared up; fair and squared up. If the gap is gone on squared-up balls it is the fields' geometry and survivors (MLB fouls off balls ours miss); if it stays, read it against arm angle (a column in Savant's file), release height and the ball's angle down.
- **Also:** no published size for release width or arm angle on where sinkers are met; arm angle and release width are different things (a pitcher's place on the rubber, his stride across, his slot).
