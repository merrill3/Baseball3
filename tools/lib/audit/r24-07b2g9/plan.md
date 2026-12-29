# Step 7b2g9: the hung bat's ceiling, done again. Told and got (report: `state.md` 647)
Paper only, on MLB's own swings. No seasons of ours, nothing in `js/`.

**Known already, so not a guess:** 630's tables on the old ceiling; the answer and the architect's two tests of it (644b); 627's fit.
**Two inputs of 627 came from our own played seasons, which this step doesn't play:** each pitch's fall and lift at the plate (by kind and height), and the bend in flight. Here the fall, lift and speed at the plate are each MLB pitch's own, from Savant's flight numbers; the bend is the game's written rule (`SWING.steer.turn`, a formula), not a season. Control: 627's r (.855 to .860) and its .95 must come back.
**True ceiling** = asin(sqrt(sin2(climb) + cos2(tilt))), from level. "Over" = Savant's launch less that.

## Told before parts 0 and 2 are read (Dec 29, 2026)
**Part 0.** With nothing kept along the bat no launch passes it, to .1 degree, anywhere on the grid (95 in 100). With .714 kept, a middle pulled swing (climb 10, tilt 32, 10 to the pull side) can pass by 3 to 8; one pointing 10 the other way can't reach it (8 in 10). Fast, flat pitches lift it more than curves (9 in 10).
**Part 2.** Savant's attack direction is negative to the pull side: of pulled homers over 75 of 100 have a negative one, for both hands (95 in 100). 627 and 630 read `ad = -attack_direction`, so the right way round (95 in 100).
