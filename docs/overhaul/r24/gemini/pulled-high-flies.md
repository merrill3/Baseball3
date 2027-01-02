# Outside question 34: why high pulled fly balls fall short and high flies to center carry long (drafted Jan 1, 2027; sharpened the same day with step 7b2h7a's sandbox, `state.md` 732 and 732a; sent to the owner Jan 2, 2027, 00:10 UTC; ANSWERED 01:28 UTC, after answers 32 and 33 were read and tested: `state.md` 721b, 724b)

*For us, not for the prompt. Drafted for the architect after `state.md` 617a ("no known cause after three measuring passes": 602, 606, 617), with 617b's corrected numbers.*

**What this adds.** `deep-flies.md` asked why hard flies that stay in fall for hits; `carry-spread.md`, why carry varies from ball to ball; `side-turn.md`, how far a ball hooks or slices (answered: 85 to 90 ft near either line; `state.md` 542b, corrected by 545). This one asks about the *average* carry and hang by direction and launch, and about drag below 70 mph.

**Where each number comes from** (audit paths are under `tools/lib/audit/`)
- Flight's formulas: `js/core/ball.js`, `flight()` and `airOf()`; constants: `js/core/tune.js`, `BALL`. Four differ from `tune.js` because the tables were flown on the working arm's ball (`r24-07b2h4/arms/g4.json`, loaded by `r24-07b2h6/fly.js`; `g8`'s is the same): drag .001524, draws of drag .0647 and of spin 2.965, `share` 1. It also has `low` (height at contact 2.4 to 3 ft under 20 degrees).
- "One standard air": `r24-07b2h7/lib7.py` sets the elevation to 806 ft for every ball in the feet tables.
- Table 1 (feet, 95 to 101 mph, errors, counts), MLB's own distances, the pulled column at other speeds, the climb, Table 3 (seconds, 88 to 95 mph, counts): `r24-07b2h7/out/pulled.csv`, all years, both hands.
- Table 2 (each hand): `HANDOFF.md` section 5 and `out/pulled.txt`, same folder.
- Table 4 (by year): `out/shape.txt`; 617 part 2. Lines with the year's average out: 602 part 3 and `r24-07b2h6/out/rows.txt`. 2025's ball: 602.
- Table 5 (exit speed): 617 part 1, `out/level2.txt`; its last two rows, the corrected fit: `out/power.txt`.
- Table 6 (five sides): today and the level from 617 part 1; the drag's power from `out/power.txt` ("all games"), as 617b corrects it. Its homers: 617b. The level's homers and its -5.2 to -9.0: 617.
- What 1 % of drag and 5 % of lift do: 612 part 4.
- Pitch tracking: `r24arch/out/dragspeed617.txt`; 617a.
- Ruled out: landing point 606 part 1; time 612 part 1; homers' distance 602 part 1 and `r24-07b2h6/out/homer.txt`; roofs 545 part 2; kinds of hitter 545 part 4; refits 602 part 4 and `r24-07b2h6/out/fit.txt`; climb, bat's direction, depth, tilt 545 parts 1, 3 and 5; size of the turn 545; rounding 602's added part and 602b.

**617b against 617a.** The pull line under the drag's power is -5.9 and -7.0 ft, not -4.9 and -6.0; homers -.30 and -.35, not .4; 2025 misses 5 cells of feet, not 1. Only the corrected ones are in the prompt.

**"5 to 9 ft short" has each year's average carry taken out** (602). As the balls fall it is 4.5 to 6.5 ft by year (Table 4). The prompt says both.

**Leads of our own, from the flight's code (not findings; to be tested in a sandbox, `state.md` 727c).** (1) Sidespin's drag, `BALL.bend.m` 1.472: on one trial ball (98 mph, launch 37) `m` at 1 adds about 6 ft at the pull line, 11 at the opposite line, 2 or less in center; with less backspin the opposite way it might mend both the feet and the hang there (Table 3). 602's refit took `m` to 1.02 but held hang by launch only, never by side. (2) The pulled row has never been split into homers and balls that stayed in. (3) `BALL.air.k` is .08: our parks' thin air is 8 of 100 of the real thinning, by an older default for how parks play; it does not bear on these tables (every ball is flown at 806 ft, Denver out).

**Checked by the architect before filing:** the formulas against `flight()` line by line; Table 1's rows for launch 30 to 34 and 35 to 39 and Table 3's row for 30 to 34 against `pulled.csv` (all agree).

**Not in our reports:** any measured spin of a batted ball; errors for the seconds by direction; the pulled row park by park, by wind or by temperature; the pulled row with homers and balls in play apart (602's test of homers' distance isn't split by direction); the gap by direction at each launch for either candidate; hang on hard pulled flies in any number (19 balls at 95 to 101 mph, 30 to 34 degrees, since the list leaves out balls at the wall).

```
I work on a physics-based baseball simulator. Its batted-ball flight is compared with MLB's public Statcast data for 2024 to 2026. One miss has no known cause after three rounds of measuring. Please search the web, cite what you opened (title, authors, year, number), and mark your own estimates.

THE PUZZLE
At the same exit speed, launch angle and landing direction, our HIGH PULLED flies land about 5 ft short of MLB's and our HIGH FLIES TO CENTER about 6 ft long, in every year and for both batting sides. Separately, soft flies carry 2.5 to 3.5 ft long while the hardest are level.

HOW OUR FLIGHT WORKS
Units: feet, seconds, degrees. s = the ball's speed, vh = its horizontal speed.
  slow = (140 / s)^(1/8)          140 ft/s is 95 mph; s is not taken below 20
  drag deceleration = D * slow * s^2, against the motion
  lift acceleration = L * slow * s^2, at right angles to the motion, in the vertical plane
  sideways acceleration = T * slow * s * vh, level, turning the heading
  gravity; time step 0.02 s; contact 3 ft up (a little lower under 20 degrees of launch)
Spin is not in rpm. It is two numbers in "degrees", set at contact:
  back = launch - 10.89 - 0.5169 * (climb - 9)     climb = the bat's own upward angle (Statcast attack angle)
  cut = 0.6417 * (P - 10.51)     P = the ball's STARTING direction, degrees to the pull side of center
  cut above 0 hooks toward the pull line; below 0 slices toward the other line
  g = sqrt(back^2 + cut^2 + 27.68^2)
  level = 1 / sqrt(1 + (0.6807 * back / 30)^2)     for back above 0
  L = 0.002626 * level * back / g
  T = 0.002626 * cut / g
  D = 0.001524 * (1 + 0.571 * sqrt(back^2 + (1.472 * cut)^2) / g)
So sidespin costs more drag than backspin, and does not depend on launch or exit speed.
Each ball draws random back and cut (SD 2.965 in the same units), drag (SD 6.47 percent, shared by lift) and air density (SD 3.59 percent).
NOT modelled: wind, temperature, spin decay, gyro spin, any dependence of spin on exit speed, a fixed spin axis in space (ours turns with the heading), a drag crisis. In the tables every ball flies in the same standard air, whatever its park. We have no measured batted-ball spin: all constants were fitted to carry and hang time.

HOW WE COMPARE
Each real MLB ball is flown with its own exit speed, launch and bat climb, and aimed so it lands in the direction MLB's landed (from hc_x, hc_y). The starting direction is not public; ours comes from our own hook. MLB's distance is hit_distance_sc. Denver is left out. All gaps are OURS LESS MLB'S.

TABLE 1. Feet, median, 95 to 101 mph, both hands, three years. Landing direction: minus = opposite field, plus = pull side.
launch    -45/-30  -30/-15  -15/0   0/15   15/30   30/45
14-19        3.6      3.2     2.8    8.5     5.2     3.7
20-24        2.8      2.6     1.3    5.0     4.2     3.8
25-29        3.5      2.6     2.4    3.2    -0.1    -2.5
30-34        3.0      3.5     4.8    4.8    -0.6    -5.3
35-39        1.1      3.0     5.4    6.1    -0.2    -4.3
40-49       -0.6      2.7     6.1    6.0     5.3    -1.5
50-60       -7.5     -0.2     3.2    3.0     1.7    -1.7
Errors 0.4 to 1.0 (last row to 1.4). Balls per cell 366 to 1310 (last row 238 to 440).
MLB's own mean distance at 30-34: 343 355 367 374 377 372.
Mean bat climb at 35-39: 7.1 9.2 11.3 13.6 15.4 18.3 degrees.
The 30/45 column at other speeds, launch 25-29, 30-34, 35-39, 40-49:
  76 to 88 mph    -3.2  -3.7  -1.8  -1.9
  88 to 95 mph    -2.8  -5.0  -2.9  -0.7
  101 to 114 mph  -2.0  -6.1  -6.5  -5.6

TABLE 2. Feet, median, 95 mph and up, by batting side, same directions.
Right-handed
25-29        2.6      2.2     1.7    3.0    -0.4    -4.4
30-34        3.3      3.7     4.3    4.9    -1.0    -6.1
35-39        3.7      4.1     5.4    5.7    -1.5    -5.8
40-49        1.3      4.2     7.0    6.2     3.5    -5.9
Left-handed
25-29        5.1      1.4     1.8    3.3     3.7    -0.4
30-34        2.3      1.0     4.5    4.2     0.6    -5.6
35-39       -2.6      0.5     3.5    5.6    -1.1    -6.1
40-49       -4.3      1.3     5.9    5.8     4.6    -1.8

TABLE 3. HANG TIME, seconds, mean, at like distance, 88 to 95 mph, same directions.
25-29       0.20     0.11    0.04   0.01    0.03    0.11
30-34       0.24     0.15    0.07   0.02    0.02    0.05
35-39       0.26     0.14    0.07   0.03    0.01    0.04
40-49       0.24     0.14    0.08   0.05    0.03    0.03
50-60       0.20     0.12    0.08   0.05    0.04    0.02
Balls per cell 137 to 1480; no errors worked out. Hard pulled flies are too few here to trust.
So near the pull line our high flies have about the right hang and too little distance; near the opposite line about the right distance and 0.2 s or more too much hang.

TABLE 4. By year, feet, median, 95 mph and up.
                                               2024   2025   2026   all    balls
launch 30 to 50, 30 or more to the pull side   -4.5   -4.6   -6.5   -5.2    3346
launch 35 to 50, within 15 of center            5.4    7.1    4.0    5.6    5436
launch 20 to 40, past 30 the other way          4.5    7.2    4.8    5.6    9895
With each year's average carry gap taken out, the pulled row (90 mph up) is 5 to 9 ft short at launch 25 to 45. 2025's ball carried 3.0 ft less than 2024's.

TABLE 5. By exit speed, feet, 2024 and 2026, all directions.
mph                       64-76  76-84  84-90  90-95  95-100  100+
launch 25-30, today         3.4    2.4    2.5    1.7     1.7   0.1
launch 30-40, today         3.4    2.7    3.0    2.4     1.8   0.1
launch 25-30, steeper drag -1.4   -2.4   -1.9   -2.0    -1.2  -1.2
launch 30-40, steeper drag -1.7   -2.1   -1.1   -1.0    -0.7  -1.0

WHAT WE TRIED
A. A new level: lift x 0.946, drag x 1.0175. It fixed hang, but cut the hardest flies by about 4 to 6 ft, took the high pulled row from -5.2 to -9.0, and lost 0.75 home runs per 100 fair balls.
B. Steeper drag: the power 1/8 raised to 0.28 for drag only, with drag x 0.942 and lift x 0.909. It levelled the speeds (Table 5, "steeper drag") and nearly fixed feet and hang by launch in 2024 and 2026. The pull line stayed short; home runs were 0.30 to 0.35 per 100 low.
TABLE 6. Feet at 100 mph and 28 degrees, five sides, opposite line to pull line.
today 2024    2.4   0.8   1.9   0.3   -3.7
today 2026    2.4   2.3   2.3   0.2   -4.9
A 2024       -3.1  -5.1  -3.9  -5.4   -9.4
A 2026       -3.1  -3.6  -3.5  -5.6  -10.5
B 2024       -0.1  -2.0  -0.5  -1.8   -5.9
B 2026       -0.2  -0.5   0.0  -2.0   -7.0
For scale, at launch 35: 1 percent more drag is -1.7 ft and -0.015 s; 5 percent less lift is -0.3 ft and -0.067 s.
C. Pitch tracking, 2.1 million pitches, as a check on B. Inside one pitch type, drag coefficient goes as speed to the power -0.13 to -0.20 (four-seamers), -0.20 to -0.26 (changeups), -0.31 to -0.34 (curves), -0.33 to -0.40 (sinkers), -0.36 to -0.45 (sliders). This backs the direction, not the size: across types the sign flips (+0.11 to +0.14), four-seamers binned by speed are nearly flat, and pitches run 70 to 100 mph while soft flies slow to 55 or 60.

D. What MLB's balls ask for, with no model of spin. For each landing direction we solved for the one drag multiplier and the one lift multiplier (on today's values, sideways turn left alone) that give MLB's distance AND MLB's hang time together. Launch 30 to 49, 88 mph and up, all three years; directions as in Table 1, opposite line first:
  drag, percent   +1.3   +2.6   +3.1   +3.2   +0.8   -2.7     (errors 0.1)
  lift, percent  -22.1  -10.0   -3.2   -0.6   -2.1   -6.8     (errors 0.2 to 0.5)
The same shape in each year and for each batting side (lift at the opposite line: right-handed -17, left-handed -28). Flown again with those multipliers, every direction is within 0.7 ft and 0.007 s.
So MLB's drag falls steadily from the opposite line to the pull line, where ours turns back up; and MLB's lift drops by a fifth at the opposite line only. Our rule treats hook and slice alike about one center (10.5 degrees to the pull side) and cannot give that.
E. Refitting eight of our constants on half the games, judged on the other half: the pull line went from -4.7 to -2.2 ft, and feet by launch and by exit speed came right, but two of five directions, hang by direction and home runs (0.24 to 0.31 per 100 low) still missed. The fit wanted about 8 percent less plain drag, 20 to 48 percent more spin drag, and sidespin to cost LESS drag than backspin (1.472 fell to about 0.85). It also wanted a hook of 122 ft at the opposite line, which is more than the 85 to 90 ft we believe is real. Pairs of constants trade against each other, so no single value is pinned.
In usual coefficients at 95 mph (our conversion: air 0.0740 lb per cubic foot, radius 1.45 in, 5.125 oz): no-spin drag coefficient 0.288 today; full backspin adds 0.164; full sidespin adds 0.242.
F. Home runs and balls that stayed in, apart, at the pull line, launch 30 to 49, 95 mph and up, with the bias of choosing by outcome taken out by simulation: home runs 5.3 ft short, balls in play 2.7 ft short. So it is in both, and larger among home runs.

WHAT WE THINK IS RULED OUT
1. Distance read at the glove on catches. A catch changes MLB's distance by +1.6 ft (error 0.5); a made-up world read at the ground gives +0.1, read 5 ft up -4.6. Hang time also ends at the ground.
2. Home run distances on another scale: a homer reads +0.5 ft (error 0.8) against the same ball that stayed in; our made-up world gives -1.2. Not split by direction.
3. One odd year, or one field's wind: Tables 2 and 4. In parks with roofs, pull less opposite carry differs from open parks by -1.3 to +0.9 ft (error 0.5 to 0.8).
4. Who hits them: pull hitters' balls are within 1.5 ft of opposite-field hitters' in every cell.
5. The bat left out: one average climb for all balls made the shape 12.2 ft off; real climbs, 3.9.
6. Our constants: refitting nine together (hang held by launch, not by side) moved pulled less center at launch 30 to 45 only from -9.7 to -6.3 ft, and left 9.8 home runs too many per 100 hard flies to the opposite line (0.5 too few before).
7. Backspin falling with direction as well as climb: -9.7 to -9.6. In another fit MLB's balls asked for 0.30 per degree of climb (we use 0.52) and 0.09 per degree of direction, but the shape hardly gained.
8. The size of the hook: sideways turns of 60 to 90 ft fit MLB's carry equally well.

QUESTIONS
1. What is published on the spin axis, sidespin and backspin (rpm) of fly balls by direction AND launch angle: pulled, center, opposite? Does sidespin shrink on high pulled flies? Is the hook smaller than the slice, and what distance does each gain or lose?
2. Does sidespin really cost more drag than the same backspin? Is drag set by total spin, by the part at right angles to the motion, or by the axis? Is our 1.472, or our whole spin-drag term, out of line once converted to usual drag and lift coefficients?
3. Section D is the heart of it: why would drag fall steadily from the opposite line to the pull line, and lift drop by a fifth at the opposite line only, for both batting sides? Which physical difference between a sliced opposite-field fly and a hooked pulled fly gives that: the spin axis's tilt, less backspin the opposite way, spin along the path (gyro) on sliced balls, a spin axis fixed in space, something else? Is it published that pulled flies carry farther than opposite-field flies at the same exit speed and launch, and by how many feet?
4. How do drag and lift coefficients depend on speed and spin below 70 mph? Is there a drag crisis for a real baseball, at what speeds, and does a power near 0.28 fit it? How fast does batted-ball spin decay?
5. Is hit_distance_sc measured to the landing point, or projected, and when (catches, balls off walls, home runs)? Could the projection differ by direction, launch or park? High hard pulled flies are often home runs: could that alone make 5 ft?
6. Could wind, temperature, altitude, park choice or fences imitate this pattern for both batting sides? How many feet, by direction?
7. Could our method make the miss: aiming by landing direction, hc_x and hc_y errors near the lines, dropping balls that hook foul, or error in attack angle (which sets our backspin)?
8. Which published measurements could we test against: batted-ball spin, wind tunnel or tracked drag and lift, hang time by direction? Give numbers.
9. Give two or three checks on public Statcast columns that separate your top causes. For each: the columns, the result each cause predicts in feet or seconds, and what would prove it wrong.
10. Push back. Which premise is weakest, and which of our numbers looks misleading?

End with your causes ranked, a rough probability for each, and the one change you would test first.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer (pasted Jan 2, 2027, 01:28 UTC; whole in `answers/2027-01-02-0128-1.md`)
- **The reframing:** multiply section D's percentages back by our own drag: MLB's drag falls from the opposite line to center-pull and then goes FLAT; the "drop at the pull line" is our own formula turning up there, because sidespin is charged 1.472 times a backspin's drag about one center.
- **Sidespin costs no more drag than backspin** (both are spin at right angles to the motion): 1.472 has no physical ground. What differs by axis is spin ALONG the path (gyro), which drags and doesn't lift.
- **Published asymmetry** (Nakashima and others 2018, as quoted in Kato and Yanai 2022): opposite-field flies slice hard and all alike (axis tilt -47 degrees, SD 13); pulled flies hook weakly and either way (+13, SD 27), with twice the sidespin spread. The barrel's downward tilt adds slice on every ball: it adds to the opposite-field slice and cancels the pull-side hook.
- **Our backspin rule puts the most backspin at the opposite line** (because climb is lowest there), which it says is backward: a tilted barrel turns part of the undercut into slice and gyro.
- **Below 70 mph** a real ball's drag rises (a gradual drag crisis; a fitted curve centered at 74 mph), more than our power 1/8 and more than trial B's 0.28; spin decays only 13 to 17 percent in a flight (1 to 2 ft).
- **`hit_distance_sc` is projected** to the ground whenever the flight is cut short; worth 1 to 3 ft on high pulled homers at most, not the 5.
- **Wind, air, parks, fences:** ruled out as the shape; mean air is about 2 percent thinner than our standard air (2.5 to 3.5 ft, every direction alike).
- **Pushback:** the 1.472; backspin from climb alone; eight or nine constants from carry and hang alone; Table 4's opposite-field row (+5.6 on 9,895 balls) doesn't fit Tables 1 and 2.
- **Ranked:** asymmetric sidespin with the 1.472 (45 of 100), opposite-field backspin and the barrel's tilt (30), low-speed drag (10), projection (8), fouls and the aim (5), weather (2). **First change to test:** sidespin's drag at 1, an asymmetric cut, backspin turned into slice and gyro on opposite-field balls by the barrel's tilt; then a drag curve for low speeds.
- **Three checks offered:** carry by barrel tilt at like climb (4 to 8 ft shorter at the opposite line for a steep barrel, 2 to 5 longer at the pull line; under 1.5 ft would rule it out); short porches against deep corners; launch 20 to 25 against 45 to 55 and by pitch type.

## The architect's test of it (Jan 2, 2027; `tools/lib/audit/r24-q34/`, counts only; `state.md` 732b)
- **The reframing holds, and it was already in 732's own file** (`out/part2.txt`): drag multiplier by side, ours 1.535 1.470 1.407 1.370 1.371 1.408, MLB asked 1.555 1.508 1.450 1.413 1.382 1.371. With sidespin charged like backspin ours reads 1.452 1.423 1.393 1.374 1.367 1.373 and MLB's asks over it run 1.071 1.060 1.041 1.028 1.011 .999: **a clean fall from the opposite line to the pull line in place of a hump.** So the 1.472 was standing in for something that adds drag and takes lift on sliced balls only.
- **Its first check comes out its way on MLB's own balls** (2024 to 2026, launch 30 to 45, 88 mph up, at like speed, launch, direction, year and climb): 10 degrees more barrel tilt is worth **-3.9 ft (error .3) at the opposite line**, -1.8, +.8, +1.2, +1.7, **+.9 (.4) at the pull line**. Each year: -3.8, -4.1, -3.8 at the opposite line; right-handed -3.9, left-handed -4.5. The plain split (tilt under 28 against over 35, climb within 3 degrees): 5.5 ft at the opposite line, 1.8 the other way at the pull line. Past its own bar of 1.5 ft; the pull side is at the low end of what it told.
- **At launch 20 to 29 a steeper barrel costs carry everywhere** (-5.8 -3.7 -2.4 -2.5 -4.1 -7.1), and more climb costs up to 12.6 ft at the pull line where at high launch it gains 4: less backspin hurts a low ball and helps a high one. Both fit "the tilt turns backspin into slice".
- **A lead of my own from the same file:** the bat's level direction (`attack_direction`) moves a third as far as the ball does (-9 degrees at the opposite line to +16 at the pull line), and 10 degrees of it is worth 3 to 5 ft of carry from the opposite line through center, 1 at the pull line. Sidespin could be set by the ball's direction less the bat's, ball by ball, as backspin is by launch less climb.
- **Table 4's third row was mislabelled by me:** from 732's cells the opposite line at launch 20 to 39, 95 up is +3.1 ft on 2,799 balls, not +5.6 on 9,895 (602's row had softer balls in). Its pushback was right.
- **Not verified:** Nakashima's tilt figures (one search found Kato and Yanai's paper and its main finding, 25,413 fly balls, opposite-field balls all deflect one way and pulled ones either way, but not those numbers). **A doubt of mine on "backward":** the regression it quotes from Nathan's calculator has backspin RISING 21 rpm a degree of spray; if that spray angle is plus toward the opposite field for a right-handed batter, as I remember it, it says what our rule says (the most backspin the opposite way), against its own cause B. MLB's balls, not the citation, will settle it.
- **Not tested here:** short porches against deep corners (732 already split homers from balls that stayed in: -5.3 and -2.7); the low-speed drag curve (trial B is our own evidence for its sign).

## Corrected after an independent check (Jan 2, 2027; `state.md` 732c; `tools/lib/audit/r24-q34/verify/`)
- **The tilt's row above is real as counted but is not the tilt's own effect.** Tilt follows the pitch's height (correlation -.65). With the pitch's height and side held: -1.3, +1.3, +4.7, +5.1, +4.6, +2.0. Only the contrast stands under every control: 3 to 7 ft less at the opposite line than in the middle. The pull side's gain is not shown.
- **A pitch a foot lower carries 2 to 5 ft less at like tilt**, most at the opposite line: a rival or a second cause.
- **The regression quoted from Nathan's calculator has its spray angle plus toward right field**, so for a right-handed batter it puts MORE backspin on opposite-field balls: our rule's direction, against the answer's second cause. The spin-axis study's authors were misnamed (Nakashima, Horiuchi, Sakurai) and its figures could not be read.
