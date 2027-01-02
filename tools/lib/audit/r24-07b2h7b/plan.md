# 7b2h7b: the plan (written and pushed before any row is counted or any ball flown; known so far: 732 to 732c and the printed tables the brief names)
Paper. Nothing in `js/`, nothing fitted, NO VERDICT. Bench: 732's `lib7a.py` (balls `D` for feet, `S` for seconds, g4's ball), a copy of its `fly7.js` with two more inputs a ball: the height at contact and the turn of the spin.

**0. Proof.** (a) `test34.py` run unchanged from a scratch folder; part A2 compared with the committed table as text. (b) 732's feet by side and launch (30 to 39 and 40 to 60; its "today", odd games, 2024 and 2026), six deals, each cell within 1 ft. (c) My copy with height 3 and turn 0 lands every ball where `fly7.js` does.

**1. MLB's rows.** Balls: `D` (fair, no Denver, no bunts) with the climb, the tilt, the bat's direction, the pitch's place and the batter all known; 88 mph up; launch 30 to 45 and 20 to 29; six sides, opposite line first. y = Savant's feet. Base controls, test34's own: speed, its square, launch, its square, speed x launch, direction, year, climb.
- **Four variables:** barrel tilt (10 degrees), pitch height `plate_z` (a foot up), climb (10 degrees), the bat's level direction (10 degrees toward the pull side; sign checked by hand first).
- **(i) plain:** base + the variable. **(ii) place held:** base + the variable + pitch height, its square, side (feet inside), its square, height x side; for the pitch-height row the tilt is held too; slopes at the side's mean place. **(iii) within batter:** (ii) with each batter's own mean taken out (a batter's two sides of the plate apart).
- **The rows that judge:** the opposite line less the mean of the two middle sides, and the pull line less it, for tilt and for pitch height, launch 30 to 45, under (i) and (ii): eight contrasts. Everything else is shown, not judged.
- **Errors by batter:** each batter's whole pull on a slope, summed over the sides in a contrast, squared and added. Each year alone beside.
- **Hang:** the same on `S` (timed balls in play, no wall, no homer), y = seconds less 612's slope x feet (seconds at like distance), joined by game and at-bat.

**2. Four flights, and one more form.** Each ball has its own speed, launch, climb and landing direction, aimed to come down where MLB's did; six deals (seeds 2000 to 2005). The same fits on our feet and seconds. "back" = launch less 10.89 less .5169 (climb less 9) and its draw; "cut" = .6417 (start direction less 10.51) and its draw, plus = hook toward the pull side; both as the game has them.
- **(i) today.**
- **(ii) own height:** the ball starts at `plate_z`, its height over the front edge of the plate, as it is, no shift for a contact made farther out front (the pitch is then .1 to .3 ft higher: left out, as it would need a number of its own). Not known: 3 ft.
- **(iii) sidespin's drag at 1:** `bend.m` 1.472 to 1, nothing else.
- **(iv) (iii) + the axis turned.** e = the ball's tilt less the mean tilt (one mean, all of `D`; not known: 0). With the barrel below the hands the bat's upward normal leans to the opposite field, so the force of the spin, (toward pull, up) = (cut, back), turns by e toward the opposite side as one stiff arrow: **cut' = cut cos e - back sin e; back' = back cos e + cut sin e.** Total spin stays; so does its drag at `m` 1. At the opposite line cut is below 0, so backspin falls and slice grows; at the pull line hook falls and backspin grows.
- **(v) my extra, no constant: only the undercut's part turns:** cut' = cut - back sin e; back' = back cos e. The sidespin that comes from the ball's direction is left alone. It asks which half of (iv) does the work.
- Seconds: the timed balls through the same five.
- **Reads, 732's gates** (all games, 2024 with 2026, and 2025 beside): feet by nine launches (3 ft), seconds (.05), five sides (1.55), hang by side (.05), homers of 100 fair (.15; a scratch copy of the game's flight with the same two inputs); the hook in feet, speed 95 to 105, launch 25 to 35, landing -45 to -35 (over 100 is a fault); the pulled row (pull line, launch 30 to 49, 95 up) for homers and for the rest, each less 732's made world for today's flight.

**3. If room is left:** tilt's mean and spread by pitch-height third and between batters; whether our swing has a tilt or a level direction at contact.

**Told (mine)**
1. Flight (ii)'s foot of height is worth 1.0 to 1.6 ft on every side at launch 30 to 45 and its two height contrasts are under .5 ft (8 in 10).
2. Flight (iv) overshoots: its tilt contrast at the opposite line is larger than MLB's plain one (6 in 10), and the pull line's comes out above 0, the wrong sign against MLB's row with place held (7 in 10).
3. Flight (v)'s opposite contrast is under half of (iv)'s (6 in 10).
4. No flight gives a pitch-height contrast, with tilt held, over 1 ft (8 in 10).
5. Flight (iv) moves no side's mean by more than 1 ft against (iii): the turn is a spread, not a level (8 in 10).
6. Within batter MLB's opposite contrast for tilt stays below 0 past two errors (7 in 10).
