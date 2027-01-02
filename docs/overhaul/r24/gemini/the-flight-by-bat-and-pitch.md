# Outside question 36: the flight by the bat and the pitch (written Jan 2, 2027; sent to the owner the same day)

*For us, not for the prompt. Written by the architect from `state.md` 746 and 746a (the main source), 732b and 732c, and question 34 (`pulled-high-flies.md`), whose model text it reuses. Every number in Tables 1 to 5 is 746's, checked by the architect against its report; the solve at the foot of Table 5 is 732's part D; the controls in "ruled out" are 732c's checkers'. The chop's speed and the pick-up times become question 37 (not written). One at a time: while the owner holds this, no other is sent.*

**What this adds.** Question 34 asked why high pulled flies fall short. Its answer was tested (732b), corrected by independent checkers (732c) and put to four flights with nothing fitted (746): no cause found. This asks for the physics of three measured things our flight does not read: the pitch's height, the swing's tilt, the bat's direction; and for any public measured batted-ball spin.

```
I work on a physics-based baseball simulator. Its batted-ball flight is compared with MLB's public Statcast data for 2024 to 2026, bat tracking included. One miss in how far fly balls carry, by the field they are hit to, has no known cause after four rounds of measuring. Please search the web, and keep three things apart in your answer: (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back wherever our framing looks wrong or a number looks misleading. "Nobody has published this" is a useful answer. Please do not quote numbers from a paper you could not open; say so instead.

THE PUZZLE, IN ONE PARAGRAPH
At the same exit speed, launch angle and landing direction, how far an MLB fly ball carries depends on three things our flight does not read: the swing's tilt, the height of the pitch, and the bat's level direction. More tilt costs carry to the opposite field and not to center. A pitch one foot lower costs 4 to 6 ft of carry at like tilt, far more than starting the ball a foot lower explains. We tried four flights with no fitted constant; none gives MLB's pattern. We have no measured batted-ball spin, so we cannot see what the spin is doing.

WORDS
- Sides: landing direction in six bands of 15 degrees, from the opposite-field line to the pull line. Every row of six numbers runs opposite line first, pull line last. Right- and left-handed batters are mirrored together.
- Tilt = Statcast's swing_path_tilt, in degrees (we understand it is the tilt of the plane the bat's sweet spot travels in over the last 40 ms before contact; 0 is a level plane; MLB's mean is about 32). Climb = Statcast's attack_angle. Bat direction = Statcast's attack_direction, turned so plus is toward the pull side.
- Pitch height = plate_z, feet. "Place held" = the pitch's height and side are in the fit too.
- Carry = hit_distance_sc, feet. Hang = time in the air.
- High flies = launch 30 to 45 degrees, exit speed 88 mph and up, unless said. Denver is left out.

HOW OUR FLIGHT WORKS
Units: feet, seconds, degrees. s = the ball's speed, vh = its horizontal speed.
  slow = (140 / s)^(1/8)          140 ft/s is 95 mph; s is not taken below 20
  drag deceleration = D * slow * s^2, against the motion
  lift acceleration = L * slow * s^2, at right angles to the motion, in the vertical plane
  sideways acceleration = T * slow * s * vh, level, turning the heading
  gravity; time step 0.02 s; every ball starts 3 ft up
Spin is not in rpm. It is two numbers in "degrees", set at contact:
  back = launch - 10.89 - 0.5169 * (climb - 9)
  cut = 0.6417 * (P - 10.51)     P = the ball's STARTING direction, degrees to the pull side of center
  cut above 0 hooks toward the pull line; below 0 slices toward the other line
  g = sqrt(back^2 + cut^2 + 27.68^2)
  level = 1 / sqrt(1 + (0.6807 * back / 30)^2)     for back above 0
  L = 0.002626 * level * back / g
  T = 0.002626 * cut / g
  D = 0.001524 * (1 + 0.571 * sqrt(back^2 + (m * cut)^2) / g)     with m = 1.472 today
Each ball also draws random back and cut (SD 2.965 in the same units), drag (SD 6.47 percent, shared by lift) and air density (SD 3.59 percent).
So backspin is set by the launch angle and the bat's climb only, sidespin by the ball's direction only. The flight reads nothing about the swing's tilt, the bat's direction, the pitch's height, speed, approach angle or spin. NOT modelled: wind, temperature, spin decay, spin along the path (gyro), a spin axis fixed in space, any dependence of spin on exit speed. All constants were fitted to carry and hang time.

HOW WE COMPARE
Each real MLB ball is flown with its own exit speed, launch, climb (and, in the new flights, its own tilt and pitch height), and aimed so it lands in the direction MLB's landed. MLB's starting direction is not public. The same regression is then run on MLB's carry and on ours.

TABLE 1. MLB. Feet of carry for each step of one variable, with exit speed, launch (both with squares and their product), landing direction, year and climb in the fit. High flies, 31,608 balls. Errors (by batter) are .3 to .7 unless shown.
10 degrees more tilt
  plain:                  -3.9  -1.9  +0.8  +1.2  +1.7  +0.9
  place held:             -1.3  +1.3  +4.7  +5.1  +4.5  +2.1
  within the same batter, place held:  +4.2  +3.1  +6.9  +6.5  +6.4  +2.4   (errors about 1)
One foot HIGHER pitch
  plain:                  +5.2  +3.5  +2.2  +2.5  +2.2  +1.7
  place and tilt held:    +3.6  +4.4  +6.0  +6.5  +5.7  +3.6
  within batter:          +8.8  +6.3  +8.1  +7.7  +7.4  +3.4
10 degrees more climb, plain:              +0.2  +3.0  +4.2  +4.3  +3.9  +1.1
Bat direction 10 degrees more to pull, plain:  -5.9  -4.5  -2.9  -2.2  -1.9  -0.8
The contrasts that hold under every control we tried (pitch type, speed and movement, pitcher's hand, park, month, bat speed, swing length, the batter, caught balls only, home runs only, roofed parks): for tilt, the opposite line less the two middle sides is -4.9 (error .4) plain and -6.2 (.6) with place held, in each of the three years (-4.6, -5.3, -4.6). The pull line less the middle is 0.0 (.4) plain and -2.8 (.7) with place held.
Tilt follows pitch height: correlation -.65, 8.2 degrees more tilt for each foot lower. Mean tilt by third of pitch height: 36.3, 32.1, 27.0. Mean tilt is the same on every side (31.5 to 32.0). Between batters' means tilt has SD 3.8; inside a batter 5.5, and 3.3 at a like pitch height. Inside one landing band, steeper-tilt balls had the bat aimed 4.8 degrees more to the pull side.

TABLE 2. MLB, HANG at like distance, hundredths of a second for 10 degrees more tilt, high flies, 80,388 timed balls:
  -11.3  -8.2  -4.0  -3.7  -4.3  -2.6
More tilt takes hang away on every side, most at the opposite line. One foot of pitch height, tilt held: 0 to -6, not clearly different by side.

TABLE 3. MLB, LOWER launch, 20 to 29 degrees: a different shape.
10 degrees more tilt, plain:       -5.8  -3.7  -2.4  -2.5  -4.1  -6.9
10 degrees more tilt, place held:  -5.0  -3.3  -3.3  -5.9  -10.1  -14.3
One foot higher pitch, tilt held: between -0.9 and -13.5, most negative at the pull side. So here a LOWER pitch carries FARTHER to the pull side, the reverse of high flies.
10 degrees more climb, MLB:  +0.3  +1.5  -1.2  -4.9  -9.9  -13.6
10 degrees more climb, ours: -8.8  -10.1  -9.5  -8.5  -12.6  -17.1
At 30 to 45 our climb row agrees with MLB's; at 20 to 29 ours charges about 9 ft too much at the opposite line.

TABLE 4. FOUR FLIGHTS WITH NO FITTED CONSTANT, the same fits on our flown balls. High flies. Errors in brackets.
(i) today's flight. (ii) each ball starts at its own pitch height instead of 3 ft. (iii) m = 1 (sidespin's drag counted like backspin's). (iv) m = 1, and the spin turned by the tilt: e = the ball's tilt less the mean tilt; cut' = cut cos e - back sin e; back' = back cos e + cut sin e (total spin kept). (v) m = 1, and only the backspin's part turned: cut' = cut - back sin e; back' = back cos e.
                                        MLB     (i)        (ii)       (iii)      (iv)        (v)
Tilt, opposite less middle, plain       -4.9   +0.1 (.2)  +0.1       +0.1       -1.2 (.2)   -1.4 (.2)
Tilt, opposite less middle, place       -6.2   +0.2 (.5)  +0.2       +0.2       -1.2 (.5)   -1.3 (.5)
Tilt, pull less middle, plain            0.0   -0.2 (.4)  -0.2       -0.2       +1.1 (.4)   +2.7 (.4)
Tilt, pull less middle, place           -2.8   -0.1 (.7)  -0.1       -0.1       +1.2 (.6)   +2.9 (.7)
A foot of pitch height, six sides, place  3.6 to 6.5   -0.1 to +0.3   0.7 to 1.0   -0.1 to +0.3   -0.1 to +0.2   -0.1 to +0.3
Tilt's hang, opposite less middle, .01 s  -7.7   -0.4       -0.4       -0.4       -6.6        -4.1
Tilt's hang, pull less middle, .01 s      -1.9   -0.7       -0.7       -0.7       +7.7        +3.3
Bat direction, opposite less middle      -3.3    +0.2 or less in (i), (ii), (iii) and (v); -0.8 in (iv)
So turning the spin by the tilt gives the right sign at the opposite line at a quarter of the size in feet, nearly all of MLB's loss of hang there, and the WRONG sign on the pull side (a stiff turn that loses lift on one side must give it back on the other; MLB's balls lose carry and hang on both). Starting the ball at its own height gives under a fifth of what a foot of pitch height is worth.

TABLE 5. CARRY BY SIDE, ours less MLB's, feet. Launch 30 to 49, 95 mph and up.
  (i) today:      +1.2  +3.4  +4.7  +5.1  +0.7  -5.3
  (iii) m = 1:    +11.1  +9.8  +7.3  +5.4  +2.3  +0.6     (flights iv and v are within .1 of this)
With m = 1 the pull line comes right and the opposite side goes 10 to 16 ft long; home runs rise by 0.6 to 1.1 per 100 fair balls; the sideways turn in flight of a ball at the opposite line (95 to 105 mph, launch 25 to 35) grows from 95 to 101 ft, past the 85 to 90 ft we believe is real. So m = 1.472 was hiding a real loss of about 10 ft on opposite-field flies, not describing sidespin's drag.
An earlier solve, with no model of spin (one drag and one lift multiplier for each side that give MLB's carry AND hang together): drag +1.3 +2.6 +3.1 +3.2 +0.8 -2.7 percent, lift -22.1 -10.0 -3.2 -0.6 -2.1 -6.8 percent. Opposite-field flies want a fifth less lift and a little more drag.

WHAT AN EARLIER ANSWER TOLD US, AND HOW IT TESTED
- "Sidespin costs the same drag as backspin": taken, and shown above (flight iii): it unmasks the opposite side.
- "A steeper barrel turns backspin into slice on opposite-field balls and cancels hook on pulled ones": the opposite half shows at a quarter of the size; the pull half is the wrong way.
- "Backspin is lower on opposite-field balls": we were pointed to a published regression of backspin on launch and spray angle (with a term of about +21 rpm per degree of spray). A checker found its spray angle is plus toward right field, which for a right-handed batter gives MORE backspin on opposite-field balls. We could not open the source to settle this.
- The published spin-axis numbers quoted to us could not be opened or confirmed, and one paper's authors were wrong.

RULED OUT OR CHECKED
- Selection: the tilt's pattern holds among caught balls, home runs and balls that landed, under roofs, and with no cut by landing side at all.
- The pattern is not pitch speed, pitch type, movement, pitcher's hand, park, month, bat speed, swing length or the batter alone.
- Distance read at the glove, home-run distances on another scale, one odd year, wind by park: checked earlier, each under 2 ft.
- Mean tilt does not differ by side, so tilt cannot move a side's mean carry; it moves the spread inside a side.

QUESTIONS
1. The pitch's height. At the same exit speed, launch angle, landing direction, bat climb and swing tilt, why would a fly ball off a pitch one foot LOWER carry 4 to 6 ft less (and hang a little less), when the lower starting point is worth under 1 ft? Is it the batted ball's backspin depending on the pitch's approach angle or speed at a given launch and climb, the pitch's own spin carried through the collision (low pitches are more often sinkers and breaking balls), the height of contact changing the bat's vertical angle, or something else? What is published on how batted-ball backspin depends on the angle between the pitch's path and the bat's path, beyond launch angle? Please give a formula for backspin that a simulator could use from: pitch speed, pitch approach angle, pitch spin, bat speed, bat climb and launch angle, with sizes in rpm. And why would the sign reverse at launch 20 to 29 on the pull side (Table 3)?
2. The swing's tilt. Why would more tilt cost carry AND hang on opposite-field flies, cost hang on every side, and at like pitch height also cost carry at the pull line relative to center? A stiff rotation of the spin axis cannot do the pull side. What can: added spin along the path (gyro) that neither lifts nor turns, a spin axis set by the barrel's own vertical angle at contact rather than the swing plane, more total spin and so more drag, contact farther toward the tip or the hands? Is swing_path_tilt a fair stand-in for the barrel's vertical angle at contact, and what is the relation between them?
3. The bat's direction. At a given landing direction, a bat aimed 10 degrees more to the pull side costs 6 ft at the opposite line and 1 ft at the pull line. What does the angle between the bat's level direction and the ball's direction do to sidespin and total spin? Is sidespin better written from (ball direction less bat direction) than from the ball's direction alone, and with what constant in rpm per degree?
4. Measured batted-ball spin. Is there ANY public data set with measured spin rate and spin axis of batted balls together with launch angle, spray direction and ideally the pitch (college TrackMan, published lab or cage studies, Hawk-Eye samples, minor-league data)? Please say exactly what each holds, how it was measured, and its licence or terms. If none exists, what is the best published summary of backspin and sidespin in rpm by launch angle and spray angle, separately for pulled and opposite-field balls, and which way does backspin go with spray angle for a right-handed batter? Please state the sign convention in words.
5. The low-launch climb row (Table 3): our backspin falls 0.5169 degrees for each degree of bat climb at every launch and direction. MLB's line drives at 20 to 29 to the opposite field lose nothing to more climb, while pulled ones lose 10 to 14 ft per 10 degrees. What would make the climb's price depend on direction at low launch but not at high launch?
6. What test on public Statcast columns would separate your explanations for questions 1 to 3? For each of your top causes: name the columns, give the result it predicts in numbers, and say what would prove it wrong. Then name the ONE change to our spin rule you would try first, written as formulas.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer
*(Not yet answered.)*
