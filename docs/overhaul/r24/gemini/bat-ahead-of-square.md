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

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-0646-1.md`)
**What it says**
1. **A 9 degree lead can't be all real.** On a rigid bat every point has the same speed along the bat's length, so a 9 degree lead at 72 mph means the hands move toward the bat's tip at 72 x sin(9) = 11.3 mph at contact. Published hand speeds (23 to 29 mph at their peak, before contact, falling into it; moving forward and curving in toward the body) give +2 to +5 mph along the bat on a middle pitch, +5 to +8 inside, 0 or less far out front. *Its guess: 2 to 4 degrees of real lead, the rest something else.*
2. **Its main candidate for the rest: Savant's `attack_direction` is taken a few thousandths of a second before contact.** The sweet spot turns about 1.8 degrees each thousandth, so a 4 to 5 thousandths lag looks just like a 7 to 9 degree lead, and would also give our slopes (more on inside pitches, where the turn is tighter; less out front). **A test it names:** the hardest, squarest balls should then launch above Savant's `attack_angle`, not below it.
3. **The two hangs (the highest balls ask for a flatter barrel, direction for a steeper one) may be a matter of definitions:** `swing_path_tilt` is the plane over the last 40 thousandths of a second, not the bat's own angle at contact; scatter between the two, picked up by the highest balls, lifts the ceiling by 3 to 6 degrees. And our "direction" comes from where the ball ended, with flies slicing to the opposite field in flight.
4. **Speed kept along the bat isn't one number.** (5 - 2e)/7 for a ball with grip e across the bat: .714 at rolling; **.60 to .63 on solid contact** (labs measure e of .3 to .4: Kensrud, Nathan and Smith 2017); **.85 to .95 on balls met 2 in off centre**, where the ball slides (Nathan and others 2012: sliding from about 40 degrees off the normal, friction .15).
5. **A measurement exists in the open:** Driveline's OpenBiomechanics Project, 677 swings of 98 hitters (college mostly, some minor league) at 360 frames a second, with the bat's markers: the bat's own angle against its sweet spot's travel, speed along the bat, and the bat against its plane can all be read. Driveline's own write-up (Dec 2022) says the bat's horizontal angle follows contact depth and inside or outside (89 of 100 of its variance) and gives no table of the difference.
6. It agrees the earlier answer's "lead grows with climb x tilt" was the square bat's own turn, not a lead.

**Tested by the architect before anything is built (651b)**
- **Its algebra holds:** 72 x sin(9 degrees) = 11.3 mph; and for a ball with no spin on a heavy bat, speed kept along the bat is 1 - (1 + e)(2/7) = (5 - 2e)/7.
- **Its test, run on MLB's swings** (balls in play with bat tracking; the top twentieth by exit speed over the most the bat and pitch could give; 5,472, 5,747 and 5,746 balls): launch less the launch a square hit would have (the bat's climb and the pitch's own descent, each ball) is **+2.1, +1.2, +1.8 degrees on average** (median +2.8, +2.0, +2.5), with a wide spread (launch less `attack_angle`: sd 12; 10 25 50 75 90: -13 -5 2.5 9.5 16). By the swing's climb: about 0 under 2 degrees, +1.5 at 2 to 7, +3.0 to +3.6 at 7 to 17. By tilt: 1.4 at 24 degrees against 2.0 at 39 on average (a lag would give a ratio of 1.5; errors .3). *So the square balls do launch above the tracked climb, as a lag would have it, but by a third to a half of what 4 to 5 thousandths would give (about +4.5): read as lag alone it is 1.3 to 2.2 thousandths, worth 2 to 4 degrees of the 9 to 11. It isn't even across climbs, which a plain lag would be. A soft test: weak support for some lag, none for all of it.*
- **Not testable here:** the hands' speed along the bat, and the bat against its plane. **Driveline's data can measure both.** Its licence is CC BY-NC-SA 4.0 with one more exclusion (nobody employed by or tied to a professional sports organization or a financial analysis firm may use it): non-commercial use is allowed, so it is used as Open Command's is, outside the repository, named in the report. *Flagged for the owner: if the game is ever sold, numbers measured from it need a second look.*
- **Nothing is built. Step 7b2g10 (paper) measures the lead on Driveline's swings and tries the lag and the sliding ball on MLB's.**
