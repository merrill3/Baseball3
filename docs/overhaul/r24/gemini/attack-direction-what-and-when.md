# Outside question 24: what Savant's attack_direction measures, and at what instant (written Dec 29, 2026, by the architect; sent to the owner the same day)
It follows question 22 (`bat-ahead-of-square.md`), whose answer said a rigid bat can't lead its own travel by 9 to 11 degrees, and step 7b2g10 (`state.md` 655), which measured the lead on open swings: the tip trails.

```
I'm building a baseball simulation whose bat-ball contact is checked against MLB's public Statcast data (Baseball Savant pitch-level files with bat tracking, 2024 to 2026). There is a gap of about 20 degrees, left to right, between what MLB's bat tracking says and what a measured bat does, and we can't name its cause. Please use web search, and keep apart (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

WORDS
- "Travel" = the left-to-right direction the bat's sweet spot is moving at contact. Savant's attack_direction is said to be this: "the horizontal angle at which the sweet spot of the bat is traveling at the point of impact with the ball", against a line from home plate to straightaway center field (Savant's own leaderboard text). Below it is given with the PULL side positive. (In the public CSV the sign is the other way: positive goes with balls to the opposite field.)
- "Climb" = Savant's attack_angle. "Tilt" = swing_path_tilt, the plane of the bat's path over the 40 thousandths of a second before contact.
- "Square" = the bat's long axis at right angles to the sweet spot's travel.
- "Lead" = degrees the bat's tip is ahead of square (positive: the face looks more to the pull side than its travel). Negative: the tip trails.

WHAT MLB'S DATA SHOWS (ours, counted from the public files; 79,000 balls in play, May to August 2025, both sides alike)
- attack_direction: mean 0, sd 15.5, 10th to 90th of 100: -15 to +16.
- Within a band of launch angle, the ball's direction follows travel closely (r .7 to .8), with a slope of 1.3 to 1.8 degrees of ball for a degree of travel.
- But when travel is exactly 0 (straight at center field), the ball goes to the PULL side: by 19 degrees at launch -10 to 0, 15.5 at 0 to 10, 9.7 at 10 to 20, 2.5 at 20 to 30 (swings of 65 mph and up).
- A rigid-cylinder collision with a square bat, with the bat's downward tilt and the pitch's speed along the bat counted, leaves about +15 to +16 degrees to the pull side unexplained in the middle. To close it by the bat alone, the tip would have to LEAD its travel by 9 to 11 degrees, more for inside pitches and less for balls met far in front.

WHAT A MEASURED BAT DOES (the OpenBiomechanics Project's open hitting data, Driveline Baseball, CC BY-NC-SA 4.0: marker capture at high speed, 84 hitters, 490 swings, mostly college hitters, off a 59 mph pitching machine, bat speed 62 to 74 mph)
- The tip TRAILS: lead -5.3 degrees on average (sd 2.5; 10th to 90th: -8.2 to -2.3); every one of the 84 hitters is below zero. The bat as a whole moves about 6 mph toward its knob at contact, not toward its tip. The knob, both hands' markers and the barrel agree.
- Faster swings trail a little less: about 1 degree for 10 mph.
- In the 15 thousandths before contact the lead goes -11.4, -9.3 (at 10), -7.2 (at 5), -5.6 (at 1), -5.3 (at 0). A thousandth of a second is worth about 1.9 degrees of the sweet spot's travel direction, 3.0 degrees of the bat's own bearing, and 1.2 degrees of climb.
- For the same swings a launch monitor (HitTrax) gives the ball's direction. The same collision with the MEASURED bat leaves only +3.8 degrees unexplained (r .926); with a square bat, -4.4.
- So like for like, MLB's readings and a measured bat are about 20 degrees apart.

WHAT WE TRIED
- One time lag in Savant's reading (its direction belonging to an instant before contact): the left-to-right gap asks for about 5 thousandths of a second; the climb asks for 1.8 at most, and by cuts (depth of contact, bat speed, tilt) the climb's pattern doesn't look like a lag. One lag doesn't fit both.
- A ball sliding along the bat (keeping less of its speed along the bat than a gripping ball): makes the fit worse.
- Where the ball is met: MLB's hitters meet it about 30 inches in front of the body's center by Savant's intercept columns, these hitters 22 inches. At one and the same depth MLB's travel points about 25 degrees less to the pull side than these hitters'.

QUESTIONS
1. How does Statcast (Hawk-Eye) compute attack_direction and attack_angle? From which frames (the camera rate is said to be 300 a second for the bat), over what window, by a fitted curve or a difference between frames, and for what instant: first touch, the last frame before it, or a point carried forward? Is the "sweet spot" a fixed point on the bat (how far from the tip) or the place the ball was met? Anything from MLB's own notes, Tom Tango's writing, Hawk-Eye's papers or patents, or people who have compared it with marker capture or bat sensors.
2. Is it known, from any source, that Statcast's attack_direction sits to the opposite-field side of the bat's true travel at contact, or of where the face looks? Has anyone published the ball's direction against attack_direction and remarked that a ball goes 10 to 20 degrees to the pull side of a travel of zero?
3. Could the direction and the climb be computed differently (so that one carries a lag of about 5 thousandths and the other under 2)? For example the left-to-right direction from the bat's head and the climb from the sweet spot, or one smoothed more than the other.
4. Is the line "home plate to straightaway center field" really the zero, or is the zero tied to something else (the batter's stance, the pitch's path, the camera frame)? Would a rotated zero differ by batter side? (Ours doesn't: both sides show the same offset.)
5. Bat sensors (Blast Motion, Diamond Kinetics) and marker capture: what do they report for the bat's bearing against its travel at contact for professional hitters against real pitching? Is a trailing tip of about 5 degrees the published norm, and does it change with pitch speed (59 mph machine against 93 mph pitching), with how far in front the ball is met, or with level of play?
6. Is there a physical reason a ball would leave 15 to 20 degrees to the pull side of a rigid cylinder's answer that we haven't counted? We have counted: the bat's tilt below level with the ball struck above or below its axis, the pitch's speed along the bat, grip and spin, and the bend of the ball in flight. We have not counted: the bat's bending and whip at contact, the ball staying on the bat for about a thousandth while the bat turns, the hands' torque. Which of these could be worth more than 3 degrees, and with which sign?
7. If you had to bet: is the 20 degrees mostly in how the number is measured, mostly in real differences between MLB swings and college swings off a machine, or mostly physics we left out? Name the single check on public data that would best tell them apart.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
