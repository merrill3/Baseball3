FACT SHEET for outside question 11 (7b2f6; every number from the file named beside its table in tools/lib/audit/r24-07b2f6/out/, or from the game's code; 2024 and 2025 regular seasons unless said; 2026 read apart and never fitted; Denver left out where a ball's launch angle or seconds are used)

THE PROBLEM. In the same time, MLB third basemen stop fewer hard ground balls to their glove side (toward the shortstop) than our game's third baseman, but about as many to their bare-hand side (toward the line). It repeats in 2026, and we can't say why.

THE WORDS
   - "Hole": between the third baseman and the shortstop. For the third baseman it is his GLOVE side, for the shortstop his bare-hand side (right-handed throwers).
   - "Hard ground ball": 85 mph or more off the bat, launch angle under 10 degrees, no bunts.
   - "Feet aside": how far from his starting spot the ball crosses, measured across the line from home to him.
   - "Seconds he has": from contact until the ball is level with him, straight out from home at his depth. OUR game's ball flight at the MLB play's exit speed and launch angle; no MLB clock was read.
   - "Stops": he has the ball, out or not. "Of 100": of the balls charged to him.
   - Directions: degrees from the line home to second. -45 is the left field line, 0 is second base.
   - "Ours": our game's fielders, playing the same MLB balls. "Ours less MLB": plus means ours does more.
   - "Charged": Savant's table lists each play under one fielder. A ball that goes through is listed under a fielder too, by a rule Savant doesn't give in the file. For ours we copy its habit: a ball through is handed to a fielder by chance, in the shares Savant uses for that direction, batter's side and speed. *We can't copy how it depends on where he stood that day.*
   - "Savant's point": the place where a ball was fielded, in steps of 15 ft. So are the starting spots. We spread both evenly over their 15 ft, so one play is uncertain by up to 7.5 ft each way. For a ball NOBODY touched the point is worked out by Savant, not seen.
   - MLB's plays: Savant's fielder table joined to its search file for the launch angle; 65 of 100 plays join one to one, weighted back to all (question 9's sheet).

HOW OUR THIRD BASEMAN GETS TO A BALL (from the code)
   1. Start: his usual spot against that batter's side, with a spread from play to play. Degrees, 10 50 90: right-handers -41.2 -36.6 -32.1, MLB -39.6 -35.4 -33.5; left-handers -31.8 -25.3 -20.2, MLB (2025) -30.8 -26.4 -18.4. Depth 120 and 121 ft, MLB 118 and 121. (yr.txt)
   2. First step: .24 s after contact. For the question "does he stop it" .14 s, with each foot to the side counted as 1.7 ft, BOTH SIDES ALIKE. Those two numbers were fitted earlier on MLB's plays.
   3. Legs: from a standstill, 20 ft/s more each second, up to his top speed.
   4. Glove: he has a ball that comes within 4.4 ft. A dive adds 4 ft, only if he is less than .35 s late, and works more often the less late he is. Some balls he reaches are knocked down or go off him.
   5. Nobody leaves a ball to anybody: whoever can have it first takes it. No fielder is slower or shorter to one side.

THE TABLES
A. How many feet farther our man stops balls than MLB's, at the same seconds (balls 6 to 27 ft aside, .8 to 1.6 s). In brackets: 10th and 90th percentile when MLB's plays are drawn again. (q11-shift.txt, q11-shift-2026.txt)
   "Nearest": the same, but our balls through charged to whoever came nearest. "Charging alone": NONE of our fielders in it. MLB's own plays, their balls through charged OUR way, against MLB's as Savant has them. It should be 0; what it shows is made by our charging.
@A@
   READ IT SO: of the 4.0 ft at third toward the hole, about 1.9 are our charging (2026: 1.2 of 4.5). That leaves 2 to 3 ft we can't explain (a subtraction, not a fit). Left-handed batters: too few plays; the charging alone makes 3.4 to 4.6 there.

B. Balls stopped of 100, by seconds he has and feet aside: MLB / ours, the difference, (MLB's plays). Columns: 0-5, 5-10, 10-15, 15-20, 20-27 ft. A dot: under 40 plays. (stop3.txt, stop3-2026.txt)
   2024-25
@B1@
   2026
@B2@

C. The same, .8 to 1.6 s, split by speed, batter's side, and where he started: MLB/ours (MLB's plays). First five: toward the hole, 0-5 5-10 10-15 15-20 20-27 ft. After the bars: toward the line. A dot: under 30 plays. (q11-stop.txt, q11-stop-2026.txt)
   2024-25
@C1@
   2026
@C2@
   READ IT SO: against right-handers the gap is not even. When he starts near the line (-45 to -38 degrees) there is none toward the hole. When he starts off the line (-34 to -28) it is 26 of 100 at 10-15 ft (2026: 36, on 39 plays), and toward the line it turns the other way. Two readings, and we can't tell them apart: he plays off the line on days when he covers the hole differently; or the 15 ft steps blur his start, which bends exactly this way when real starts vary less than ours do.

D. Who has the ball, by its direction only, whoever it is charged to. Flat ground balls (launch -30 to 10). Of 100 hit there: MLB, then ours less MLB. "Others": pitcher, first and second baseman. (q11-dir.txt, q11-dir-2026.txt)
   2024-25
@D1@
   2026
@D2@
   READ IT SO: against right-handers, at -30 to -26 degrees, our third baseman makes 6 to 13 of 100 FEWER outs than MLB's (2026: 0 to 8) and our shortstop 8 to 11 more (2026: 6 to 10): ours cuts in, and it is not MLB's third baseman who leaves the ball there. One step nearer second (-26 to -22) 5 to 8 of 100 more go through in MLB (2026: 3 to 8). Against left-handers at -26 to -22, where no shortstop reaches, our third baseman makes 10 to 15 more outs and 9 to 15 more go through in MLB (2026: 11 to 16, and 14 to 15). That part needs no charging and no fielder's feet.

WHAT WE RULED OUT, AND HOW
   - Chance: 2026, never fitted, gives the same (A).
   - The throw: on balls he has, 7.5 to 22.5 ft toward the hole, 90 mph up, nobody on, MLB makes 87 outs of 100 and ours 88; 2026 88 and 88. (shallow.txt, shallow-2026.txt)
   - Men on base, or the batter's speed: that rate is within 4 of 100 of MLB's for each. *It is about balls he has, not about reaching them.* (the same files)
   - The average start: within 1.2 degrees, about 2.5 ft (yr.txt). *Its spread from day to day is not ruled out (C).*
   - Charging alone: it makes some of it, not all (A), and the left-handers' part of D stands without it.
   - One number for his glove side (a foot counts 2.2 or 2.6): it doesn't close the gap in our game, because he runs on and picks the ball up later, too late to throw. (side3-h.txt, judge-h.txt)

SURVIVORS (what the plays can't show)
   - Savant's fielder table lacks at least 10 of 100 of the hits at 98 mph up (our report 567). That flatters MLB's fielders, so the true gap may be larger.
   - A ball he could have had and left to the shortstop is listed under the shortstop. We can't see that it was left.
   - Balls through: the point is worked out, not seen, and the choice of fielder is Savant's.
   - Only 65 of 100 plays join to a launch angle.

WHAT EACH ANSWER WOULD CHANGE
   - "He leaves it to the shortstop": our fielders would need a rule for who takes a ball both can have. Table D says it isn't so on outs against right-handers.
   - "First step or stance differs by side": a first step by side, or a foot to the glove side that costs more, at third.
   - "He is shallower or quicker to the line by design (guarding the line, bunts)": a lean in his start or first step that changes by situation.
   - "It is how Savant charges balls through, or how it writes his start": nothing in the game changes; our reading does.
   - No known reason: we leave it and name it as our infield's limit.

THE QUESTIONS
   1. At equal time, MLB third basemen stop fewer hard ground balls 10 to 20 ft to their glove side than a model that treats both sides alike, but match it to their bare-hand side. Is that known, and why?
   2. Is the third baseman taught to leave a ball in the hole to the shortstop, or to take everything he can reach? Does it change with a left-handed batter, when the shortstop is far away?
   3. Does his set position, his first step (crossover or drop step) or his dive differ by side? Any measured times or feet by side.
   4. How does Savant choose the fielder charged with a ground ball that goes through, and is his starting spot the one on that play or an average?
   5. Is there tracked data on the third baseman's range by side (Savant's own directional outs above average, or another source)?

CORRECTIONS TO REPORT 574 (found while writing this)
   - 574 says of the hole "it isn't the charging of balls through". Too strong: the charging alone makes about 1.9 of the 4.0 ft (2026: 1.2 of 4.5). What is left is 2 to 3 ft.
   - 574 says "not his start". The average, yes; but the gap depends strongly on where he started that day (C).
   - 574 says "not who's on, not the batter's speed". That was read on balls he has, so it speaks of the throw, not of reaching them.
   - Against right-handers, by direction, our SHORTSTOP has too many of the balls in the hole and our third baseman too few (D). 574 named only the third baseman's.
   - The verdict of 574 (door C) doesn't rest on this: its gate is read the same way for every arm.
