# Outside question 35: the collision, the price of where the ball is met (drafted Jan 1, 2027; sent to the owner Jan 2, 2027; ANSWERED 06:33 UTC: `answers/2027-01-02-0633-1.md`)

*For us, not for the prompt. Drafted by a helper agent for the architect from `state.md` 737 and 737a (the main source), 734 and 734a, 604a and 596a. Checked by the architect the same day: Tables 1, 2, 3, 5 and 6 against 737's text, Table 4 and the turn's scatter against `out/part3.txt`, the formulas and constants against `pitch.js` (lines 543 to 579), `tune.js` and `joined.json`: all agree. It goes to the owner after question 34.*

**What this adds.** Questions 14, 16 and 22 asked about the bat's direction, its hang and its lead; `hard-hit-low.md` asked at what launch exit speed peaks. None asked what exit speed costs by how far out front, and by where along the bat, the ball is met. 604a's question about the jam was never sent and is folded in here.

**Where each number comes from** (audit paths are under `tools/lib/audit/`)
- Formulas: `js/core/pitch.js`, `resolve()` and `collide()`; constants: `js/core/tune.js`, `SWING` and `PIT.soft`, with `r24-07b2pt1/arms/joined.json` over them. From `joined`: the place along the bat's 35.6, .376 and 10.6 (`along.at`, `per`, `foot`), `hit.off` .5897, `edge.lose` .7328, `edge.over` 0, `slip` .1014 and 1.9243, `top` 1.0276, `keep`, `whole`, the climb's .892. From `tune.js`, not overridden: `along.hand`, `end`, `lose`, `sd`, `up`, `slow`, `hard`, `q`, `qs`, `grip`, `fric`, `collision`, `plateShare`, `soft`.
- The percents lost at 5, 10 and 15 inches short and at 40, 46.6 and 50 inches are worked out from those formulas for this draft; no report holds them.
- Savant's field for depth: `intercept_ball_minus_batter_pos_y_inches` (`r24-07b2g4b/lib731.py`, `r24-07b2g4c/lib734.py`).
- Share at 95 up, speed lost, the switched-off table, "about 4 in 10": 737 part 2; the errors and the shares of balls in the deepest band: `r24-07b2g4d/out/part2.txt`.
- Bat speed by band, the slopes, the held row: 737 part 3. The row with bat and pitch speed held but not the turn, and the launch 10 to 25 rows: `out/part3.txt` (not in 737).
- Fouls and hard balls touched a game: 737 part 1, `out/after2.txt`. The turn's scatter: 737 part 4. Where along the bat ours is met by band: `out/after.txt`, c.
- The swing's depth right on all touched balls: 734 part 3. Earlier answers: 644b, 651b, and `answers/2026-12-25-1716-1.md`, `2026-12-25-1735-1.md`, `2026-12-29-1502-2.md`.

```
I'm building a physics-based baseball simulator checked against MLB's public Statcast data with bat tracking (Baseball Savant, 2024 to 2026). One fault in how hard our balls are hit, by how far out front they are met, is about two thirds unexplained after four rounds of measuring. Please use web search, and keep three things apart in your answer: (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back wherever our framing looks wrong or a number looks misleading. "Nobody has published this" is a useful answer.

THE PUZZLE
MLB's low balls are hit hardest when met about 31 inches out front. Ours are hit hardest at about 21 to 29. Ours lose too little speed when met deep and too much when met far out front. The total count of hard low balls is right, so the two errors hide each other.

WORDS
- Depth = how far out in front the ball is met, in inches, bigger is farther toward the pitcher. For MLB it is Savant's field intercept_ball_minus_batter_pos_y_inches, measured from the batter's body, not from home plate. In our model it comes from the swing's timing, and is set to match that field.
- Late = met deep. Early = met far out front.
- Climb = Savant's attack_angle. Turn = climb less launch angle (positive: the ball left lower than the bat was climbing).
- Speed lost = 1 less exit speed / (1.23 x bat speed + 0.2116 x pitch speed at release), held between 0 and 0.7. Bat speed is Savant's bat_speed.
- Hard = exit speed 95 mph or more. Low = launch under 10 degrees.
- Six depth bands, deepest first, cut at 17.8, 24.0, 28.4, 32.9 and 39.6 inches. These are MLB's 10th, 30th, 50th, 70th and 90th percentiles for fair low balls. Every row of six numbers below runs from the deepest band to the farthest out.

HOW OUR MODEL MAKES EXIT SPEED
1. Bat speed = the hitter's usual, plus a random draw for the swing, less what being fooled costs. It reads timing, never the place the ball is met. Against fastballs a late swing loses about 0.1 mph for each millisecond, easing in near square timing; a very early one loses 0.009 mph a millisecond. Against slower pitches the early price is 0.078. Reaching off the plate and two strikes cost a little too.
2. The most the swing can give = 1.0276 x (1.2242 x bat speed + 0.2242 x 0.9 x release speed). Past 2.1 mph over the hitter's usual, only about a tenth of the extra bat speed counts. A hitter with a faster usual bat pays a small price here.
3. Bare collision, rigid round bat on round ball, in two dimensions (up and out). Along the line of centers the ball leaves at the bat's speed plus q times the speed the two close at, with q = 0.2242 + 0.00091 x (160 less the closing speed in mph). Across it the bat takes away 0.2857 of the slip, with friction at most 0.3. It gives launch, and the share of speed an off-center hit loses against a square one.
4. Loss across the bat (off-center) = 0.59 x (that share) to the power 0.73. A topped ball also keeps only exp(-0.101 x inches off center to the power 1.92 x a random draw averaging 1).
5. Place along the bat, in inches from the hitter's body = 35.6 + 0.376 for each inch of depth past 30 (counted 1.6 inches farther out than Savant's) - 10.6 for each foot the pitch is inside - 0.63 for each foot above 2.4 ft + a random draw with SD 5.9. So an early swing meets the ball toward the tip, a late one toward the hands. On fair low balls our middle place by band is 33, 35, 36, 38, 40, 44.
6. Loss toward the hands = 0.117 x (inches short of 37.7, divided by 10) to the power 1.82. That is about 3 percent at 5 inches short, 12 at 10 and 25 at 15.
7. Loss toward the tip = 0.384 x an S-curve, 1 / (1 + exp(-(place - 46.6) / 3.0)). That is about 4 percent at 40 inches, 19 at 46.6 and 29 at 50.
8. The losses in 4, 6 and 7 are each scaled by one factor for how squarely the hitter hits (about 0.89 for an average hitter), and the shares kept are multiplied together. Last, noise with SD 0.5 mph.
9. The bat's climb rises 0.89 degrees for each inch of depth. Near the tip, and past 42 inches, the bat also passes a little farther over the ball.
Steps 5 to 7 were fitted to MLB averages. None of their sizes comes from lab physics, because Savant gives no place along the bat. Not in the model: bending, vibration, recoil by where the ball is met, the barrel's taper, or a slower bat nearer the hands.

TABLE 1. Balls in play hit 95 mph or more, of 100.
Launch under 10
  MLB: 33.2, 38.4, 42.0, 45.0, 40.0, 16.8   (errors 0.5 to 1.4)
  Ours: 35.0, 44.6, 44.4, 41.2, 34.3, 15.8   (errors 0.2 to 0.5)
Launch 10 to 25
  MLB: 39.7, 44.0, 53.7, 61.7, 63.3, 38.7
  Ours: 33.9, 52.1, 60.4, 63.5, 60.4, 43.1
Launch 25 up (the deepest band holds only 0.9 of 100 of MLB's balls here and 2.0 of ours)
  MLB: 18.2, 21.0, 25.2, 31.8, 38.6, 28.5
  Ours: 7.0, 23.3, 32.0, 38.2, 42.3, 38.4

TABLE 2. Mean speed lost, the same balls.
Launch under 10
  MLB: .159, .166, .161, .158, .178, .296
  Ours: .143, .143, .156, .171, .197, .300
Launch 10 to 25
  MLB: .138, .143, .129, .113, .112, .175
  Ours: .145, .119, .110, .105, .110, .145
Launch 25 up
  MLB: .217, .207, .197, .181, .167, .196
  Ours: .253, .192, .176, .165, .155, .157

TABLE 3. Bat speed, middle swing, all touched balls, mph.
  MLB: 66.1, 69.5, 71.1, 72.2, 73.1, 73.3
  Ours: 66.8, 70.1, 71.6, 72.2, 72.4, 71.4
Slope over the middle bands, mph for each inch farther out: MLB +.202 (error .007), ours +.087 (.001). Inside the same hitter: MLB +.221 (.005), ours +.086 (.001). Inside the same hitter, fastballs of 90 mph up over the middle: MLB +.325, ours +.132.

TABLE 4. How squarely, with speed held. Low balls in play, share hit 95 up, less the fourth band's share.
Bat speed and pitch speed held
  MLB: +1.3, -1.2, -1.2, 0, -5.0, -26.5
  Ours: +5.0, +5.6, +2.5, 0, -4.9, -17.9
Bat speed, pitch speed and turn held
  MLB: +0.1, -2.9, -2.4, 0, -2.9, -16.1
  Ours: +2.3, +2.5, +1.1, 0, -1.9, -5.5
The same three held, launch 10 to 25
  MLB: -3.1, -5.3, -3.3, 0, -0.1, -22.1
  Ours: -2.2, -0.2, 0.0, 0, -2.1, -11.3
We have no errors worked out for this table.

TABLE 5. What each term moves.
The measure ("slope"): share hit 95 up in bands 2 and 3 less bands 4 and 5, ours less MLB's. Zero is right; plus means we are too kind to deep contact. "Off" shows what a term moves, not that the term is wrong. Columns: launch under 10, 10 to 25, 25 up.
  As it is: +9.1, +8.0, -0.5
  Bat speed put at MLB's, by depth: +6.0, +4.8, -4.0
  Climb put at MLB's, by depth: +9.3, +7.5, -1.2
  Loss toward the tip off: +1.3, -1.4, -9.5
  Loss toward the hands off: +16.6, +18.2, +4.9
  Place along the bat not moving with depth: +7.3, +5.9, -1.1
  Place across the bat not moving with depth: +7.4, +8.4, +0.5
  Off-center loss off: +6.0, +14.2, +9.5
  Slower bat on late and early swings off: +12.5, +12.5, +2.4
The tip's loss is what makes our front contact soft: without it ours is about 16 of 100 too hard there. But MLB's balls fall off far out front too (16.8), so it can't just go.

TABLE 6. Fouls, of 100 balls touched, by exit speed.
  Exit speed under 65, 65 to 75, 75 to 85, 85 to 95, 95 up
  MLB: 68.5, 75.9, 68.2, 34.9, 16.7
  Ours, as written: 62.6, 71.8, 60.7, 45.8, 35.2
  Ours, losses paid: 75.7, 66.0, 64.8, 46.8, 24.1
  Only 95 up with launch 25 up: MLB 16.0; ours 43.8 as written, 32.6 losses paid
Our two rows differ because the model records a glanced foul at the bare collision's speed, without the losses in steps 4 to 7 that a ball in play pays; "losses paid" is the fair comparison. MLB's fouls lack a tracked speed about 12 times in 100; here those are given the other fouls' speeds.
Balls hit 95 up at launch 25 up, a game: MLB touches 6.5 and puts 5.4 in play; ours touches 9.8 and puts 6.6 in play. All launches: MLB 24.3 and 20.2; ours 28.1 and 21.3. Limit: if every untracked MLB foul were 95 up, MLB would touch 30.3. We think that unlikely but can't rule it out.
In our model a ball glances foul by a chance that reads only how far off center it was met (half of them at about 1.5 inches), not how hard. Other balls go foul by direction.

ONE LEAD, NOT TRIED
On deep low balls MLB's turn scatters more than ours: SD 22.3 and 19.8 degrees in the two deepest bands, ours 18.7 and 18.1. Elsewhere the two are about the same. So MLB's late swings may be met less cleanly.

RULED OUT OR TRIED
- Fouls in total: 53.4 a game for MLB's 52.9; balls touched 104.5 for 103.6.
- The swing's depth: on all touched balls our middle depth is within half an inch of MLB's.
- The bat's climb by depth: within a degree of MLB's.
- The mix of pitches carries about 4 in 10 of the low balls' fault. On fastballs of 90 up over the middle the slope is still +5.6, +5.9 and -2.2.
- Bat speed by depth mends about a third. The rest has no cause.

WHAT WE ALREADY HAVE FROM EARLIER ANSWERS (no need to repeat)
- Bat speed, attack angle and attack direction are the sweet spot's, 6 inches from the tip. Swing path tilt is the plane of the path over the last 40 milliseconds, not the bat's own angle. How contact's instant is picked is not published.
- Savant publishes no place along the bat. Collision efficiency peaks about 5 to 6 inches from the tip and falls both ways, and nearer the hands the bat itself is slower. We were given guessed curves for this, not measured ones.
- The bat's tip may lead or trail its travel by a few degrees.

QUESTIONS
1. At the same bat speed, pitch speed and turn, why are MLB's low balls met 18 to 28 inches out hit hard LESS often than those met 28 to 33 (Table 4)? What goes with deep contact that a rigid bat with a best spot misses: the bat's attitude, the hands still accelerating, where along the barrel late contact lands, the ball's direction against the bat's face, something else? Rank your causes, with a size for each in mph or percent of exit speed. Say too if holding the turn could itself make this pattern: with only the speeds held, MLB's drop is about 1 of 100.
2. What is published on bat speed at contact by where in its arc the ball is met, in mph for each inch or each millisecond? Is the sweet spot still speeding up at 30 inches out, and where does it peak? How much of MLB's +.22 an inch is the arc, and how much is that late swings are also fooled, slower swings? And since bat_speed is the sweet spot's: how far is the speed at the real contact point from it, for each inch toward the tip or the hands?
3. What is published, measured rather than modeled, on where along the barrel contact lands by timing or depth, and on how exit speed or collision efficiency falls for each inch toward the tip and toward the hands, for wood bats at game speeds (Nathan, Cross, Russell, Sherwood and the like)? Please give numbers at 2, 4, 6 and 8 inches each way if they exist. Are our losses in steps 6 and 7 the right size, and is MLB's fall past 39.6 inches mostly the tip, or something else?
4. Why does MLB have so few hard-hit fouls in the air (about 16 of 100 balls hit 95 up at launch 25 up)? Physically, what decides foul or fair for a well-hit ball: how far off center, the bat's direction, timing, the sideways turn in flight? Can a ball met far enough off center to go back or away still leave at 95? Do Savant's untracked fouls lean toward hard or soft ones?
5. What test on public Statcast columns would separate your explanations? For your top two or three: name the columns, give the result each cause predicts in numbers, and say what would prove it wrong. Then name the one change to our model you would try first.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer (pasted Jan 2, 2027, 06:33 UTC; whole text in `answers/2027-01-02-0633-1.md`)
- **Pushbacks:** half the fault is our own tip's loss reaching back into bands 4 and 5 (its width and the 5.9-inch scatter) where MLB shows none; the cap on a fast swing has no physics; our loss toward the hands is about five times too small; the collision is two-dimensional and the glance coin flip makes our hard air fouls.
- **Q1:** deep contact loses because it lands toward the hands: the bat is 2.2 to 2.6 mph slower for each inch there, and wood bends; second, the bat's horizontal angle and lag. The hands pushing through contact is ruled out by published work (the collision is over in a millisecond).
- **Q2:** nobody has published the arc in mph an inch; our own table says the bat is still speeding up to 36 to 42 inches; fooled swings flatten MLB's slope, they don't make it.
- **Q3:** no measured table of loss by inch on wood at game speed exists (bats break); its own estimates: 7 to 10 of 100 at 2 inches toward the hands, 17 to 22 at 4, 26 to 33 at 6; toward the tip 0 to 3 at 2, 6 to 13 at 4, then a cliff. Band 6's fall: tip, fair balls that are left, and lunging, in about equal parts.
- **Q4:** a ball met far enough off center to go back can't leave at 95; hard air fouls are made by direction and sidespin; untracked fouls are soft ones.
- **Q5:** three tests on public columns, and one change to try first (a place along the bat on a real 34-inch bat, with the bat's own speed by inch).

## The test (Jan 2, 2027; `state.md` 737c; `tools/lib/audit/r24-q35/`; four testers and two checkers told to refute them)
- **Holds:** the inside-pitch loss (-13.4 and -15.5 points; outside about 0 on all touched balls); the arc (+.315 mph an inch on middle fastballs, still rising past 44 inches; not made by fooled swings); hard air fouls by direction (0 to 1 of 100 in the middle directions; 94 past 30 degrees to pull); the tip reaching back in our model (4.8 and 6.9 of 100 in bands 4 and 5, by arithmetic).
- **Half right:** the cap (MLB pays in full to +4 over usual, then .15 a mph; the answer said in full throughout, ours bends at 2.1).
- **Fails:** "five times too small toward the hands" (1.5 to 2.2 times); "band 6 is the fair balls left" (band 6 doesn't move with fouls in; the selection sits in band 4); "flat across the turn"; narrowing the tip's curve as the cure (the scatter does the reaching).
- **Found beside it:** fair-only rows mislead by pitch side; the best sideways distance falls as the ball is met farther out, and band 4 is nobody's best depth, so our old judging row measured the wrong thing.

