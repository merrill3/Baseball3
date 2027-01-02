# Testing outside answer 35 (the collision): the plan and what the architect expects, written before any count (Jan 2, 2027, 06:50 UTC)
The answer is `docs/overhaul/r24/gemini/answers/2027-01-02-0633-1.md`. Nothing in it is an input until tested. Four tests, by helper agents of the architect session (an Ultracode check), each then put to a checker told to refute it. MLB's side: Savant's balls in play (59 files, 2024 to 2026) and 734's fouls, outside the repository; counts and fitted numbers only. Bands, "speed lost", "turn" and "hard" as 737 has them. Errors by batter; each year; both hands.

## The answer's claims, each with what it told in numbers
1. **Toward the hands** is the main cause of MLB's deep-contact loss: with the speeds and the turn held, bands 2 and 3 less band 4 falls 8 to 15 points on inside pitches and -1 to +2 on outside ones.
2. **The bat is still speeding up** to 36 to 42 inches: hitter's counts, four-seamers of 92 up over the middle, within a batter, +.20 to +.30 mph an inch over bands 2 to 5 and +.6 to +1.0 from band 4 to 5. **Our cap on a fast swing is wrong:** exit speed gains .8 to 1.2 mph for each mph of bat speed over the hitter's own mean, past +2 as below it.
3. **Band 6's fall is partly the fair balls that are left:** with tracked fouls counted in, band 6's hard share rises 8 to 15 points. **Hard air fouls are made by direction, not by how far off center:** their share rises from about 5 of 100 near a level bat direction of 0 to 35 to 55 past 20 degrees, and is flat across the turn.
4. **In our model:** the tip's loss reaches back into bands 4 and 5 (its 3-inch width and the 5.9-inch scatter); the loss toward the hands is about five times too small; the glance rule makes hard forward flies foul.

## What I expect (the architect), each with its chance
1. Inside pitches lose more than outside ones in bands 2 and 3, by 3 points or more: 3 in 5. The answer's size (8 to 15 against about 0) is too large: 7 in 10.
2. The slope on hitter's-count middle four-seamers stays +.20 an inch or more within a batter: 7 in 10 (737 had +.325 on fastballs of 90 up).
3. MLB's exit speed gains LESS for each mph past +2 over the hitter's mean than below it, but at least half as much, nowhere near a tenth: 7 in 10. A swing's measured speed holds noise, which flattens both slopes: the checker must say how much.
4. Counting fouls in lifts band 6's hard share by under 8 points: 1 in 2.
5. Hard air fouls rise steeply with the bat's level direction to either side: 4 in 5; and are flat across the turn once direction is held: 1 in 2.
6. Our tip's loss, averaged over where our balls are met, is 3 of 100 or more in band 5 and 1.5 or more in band 4: 4 in 5.
7. The glance rule carries more than half of our extra hard air fouls: 3 in 5.

## Rules
Read-only on the repository; each agent writes only in its own scratch folder; no play text, no names, no raw rows, printed or saved; Python on downloads with `-I`; nothing fetched but the fouls, by 734's own script, one request at a time. Nothing is built from this; the ruling is `state.md` 737c.
