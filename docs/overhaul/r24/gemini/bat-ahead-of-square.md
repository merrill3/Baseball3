# Outside question 22: how far the bat's tip is ahead of its own travel at contact (written Dec 29, 2026; NOT sent)
Written by step 7b2g9 (`state.md` 647). The architect numbers it and decides whether it goes to the owner. It follows question 16 (`hung-bat-ceiling.md`).

```
I'm building a baseball simulation whose bat-ball contact is checked against MLB's public Statcast data (Baseball Savant pitch-level files with bat tracking, 2024 to 2026, about 700,000 touched balls). Please use web search, and keep apart (a) what is published, with the source, on whom and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

WORDS
- "Tilt" = Savant's swing_path_tilt. "Climb" = attack_angle. "Points" = attack_direction, given here with the pull side positive.
- "Square" = the bat's long axis at right angles to the sweet spot's direction of travel, inside the swing's plane. A square bat with climb 10 and tilt 32 already faces about 6 degrees more to the pull side than its travel.
- "Lead" = degrees beyond square: the bat's tip is ahead, so the face looks more to the pull side than square gives.
- "Ceiling" = the highest launch a ball can have if the bat gives or keeps nothing along its own length: asin(sqrt(sin2(climb) + cos2(tilt))), 60 degrees at climb 10 and tilt 32.
- Our collision is a rigid cylinder: bounce and grip across the bat; along the bat the ball keeps .714 of the pitch's speed.

WHAT WE MEASURED (each year alike)
1. Of 100 touched balls MLB has 9.2 over the ceiling, 5.9 by 5 degrees or more, 3.3 by 10. A square bat with the pitch's speed kept along it gives 6.4, 3.2, 1.3. With nothing kept along the bat, none by 5.
2. At one swing shape (height, side, depth, pointing, climb and tilt alike) four-seamers of 95 and up go 3.2 degrees higher at the 99th of 100 than breaking and off-speed pitches of 78 to 83. Our collision says 3.4; one that keeps nothing along the bat says .1.
3. 7.4 of 100 touched balls leave more than 5 degrees above the highest launch a square bat gives that very swing at any place on it. The tracker's own errors would make about .8.
4. Fair balls' direction asks for about 15 degrees more to the pull side than a square bat gives. A constant lead of 9 degrees (tip ahead in the swing's plane; 11 round the vertical) does the same with nothing added. Direction alone can't tell a lead from a plain constant.
5. That lead, fitted on fair balls' direction only, cuts the balls out of reach from 7.4 to 1.9 of 100 (tracker's errors .6).
6. The lead asked for grows by 3.5 to 5 degrees for each foot the pitch is inside, and falls by about 2 for each 10 inches farther in front.
7. Still open: with the lead in, the highest balls want the barrel 3 to 6 degrees flatter than its plane; fair balls' direction wants it 2 to 5 steeper.

MORE OF WHAT WE MEASURED (so you can check our reading)
8. Balls over the ceiling by 5 degrees or more, of 100 touched: fouls 8.7, fair 3.2 (each year alike: 5.7, 5.8, 6.0 in all). By where the bat's travel points (from 16 degrees the other way to 22 and more to the pull side, in seven steps): 0.1, 1.2, 5.6, 10.0, 10.4, 8.5, 5.6. By the pitch's side, away to in, in fifths: 2.1, 3.7, 5.8, 7.9, 8.3. By tilt in fifths, flattest to steepest: 3.2, 5.1, 6.2, 7.0, 7.8. By pitch: four-seamer 7.7, cutter 6.5, slider 6.1, change-up 4.4, sinker 3.8, curve 3.1. Their attack angle is higher than that of like undercut balls (10.9 against 8.4), not lower.
9. The same split from our collision with MLB's swings put in. Square bat, by pointing: 0, 0, 0, 2.2, 9.5, 9.2, 6.3. Bat led as in point 6: 0, 0.2, 3.3, 9.4, 10.4, 8.8, 5.6. By side, led: 1.8, 3.4, 5.0, 6.3, 8.7.
10. Their exit speed follows the bat (+0.60 to +0.69 mph for each mph of bat speed) more than the pitch (+0.20 to +0.26), so they are struck, not grazed.
11. The 95th percentile of launch falls 0.59 degrees for each degree of tilt in MLB (the ceiling itself falls 1.0). Square bat: 0.93. Led bat: 0.73 to 0.84. A square bat with the barrel 13 degrees flatter than the tilt: 0.62.
12. The hang (the bat's axis below level) that fair balls' direction asks for, as a share of Savant's tilt: 0.96 with a square bat; 1.08 with the led one. On pitches met early and inside it does not fall (0.98 to 1.00), so a barrel that flattens late out in front is not seen in direction.
13. Controls: made-up balls from a square bat, read with the led bat, show almost no gain; made-up balls from the led bat are out of a square bat's reach on about 6 of 100 (MLB: 7.4).
14. An earlier outside answer proposed: the lead should follow tan(climb) x tan(hang) and grow the farther in front the ball is met. On MLB's balls it is the other way for both (point 6); it grows only with how far inside the pitch is. That answer also cited Blast (pro bats hang 25 to 35 degrees at contact) and one motion-capture study (26 to 28, spread 8.5) against Savant's tilt of about 32, and a Driveline study that measured the bat's horizontal angle and its travel apart; we could not find the size of that gap.

QUESTIONS
1. Has anyone measured, on the same swings, the bat's horizontal angle at contact AND the sweet spot's horizontal direction of travel (Driveline, motion capture, Blast, Hawk-Eye)? What is the difference in degrees: middle and spread, and by pitch side, contact depth, and pulled or other-way contact?
2. How large is the bat's speed along its own length at contact (the hands still moving while the barrel turns)? A lead of 9 degrees at 72 mph means about 11 mph toward the tip. Is that measured, or plausible?
3. Is the bat's axis at contact inside the plane its sweet spot sweeps, or above or below it, and by how much? (Vertical bat angle against swing plane on the same swings.)
4. Is there any measurement of how much of a ball's speed along the bat's length survives a hit (we use .714: rolling grip), above all on contact 2 inches off center?
5. Why would the lead be larger on inside pitches but smaller the farther in front the ball is met?
6. Is there a well-known reason, other than the bat's angle, for fair balls to go about 15 degrees more to the pull side than such a collision gives (sidespin in flight, the direction of travel being an average over the last moments, the tracker's own definition)?

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
