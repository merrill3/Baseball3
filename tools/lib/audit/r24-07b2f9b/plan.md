# 7b2f9 (report 651): Savant's two records, the outside answer's tests. What I tell, and when
*This folder is `r24-07b2f9b` because `r24-07b2f9` holds report 633's scripts (the step's name was used twice).*

**Before parts 1 to 4 are read** (Dec 29, 2026). Read: the brief; 631, 631a, 633, 633a, 540, 540a, 573, 647b; the outside answer whole. *Seen already, so not guesses:* the old join keeps 65 of 100 (102,808); the two directions on outs correlate .977. **Found while looking at the files' fields only:** the same page serves the plays by batter (`type=Batter`), each with the batter's number. The fielders' lists don't carry it. No result has been read from it.

**The join, made first because all else leans on it.** Key: season, month, fielder, **batter**, side, home or away, hit or error or out, whole mph. Kept: alone on the key on both sides. A pair more than 25 degrees apart is counted, shown, and dropped from reading only if the old rule would have dropped it.
- Told: 95 of 100 or more of the listed infield plays join (8 in 10). Pairs over 25 degrees apart fall from 1.2 of 100 hits to under .5 (7 in 10): most were wrong pairs, not wrong places.
- Told, rows that move when all balls are in: 540's written less tracked by .5 degree or more in none of its eight rows (6 in 10); the bat still likes tracked in eight of eight for outs and for hits (8 in 10).
- *Control for a wrong pair:* the batter's own key can't be wrong unless he hit two like balls to one fielder in a month. The share alone on the key prices that.

**Part 1, parks.** d = written less tracked, less its mean for infielder, side, and hit or out, and a line in tracked direction. Per park and year: mean and spread. Error by games. Chance: the park names dealt again among games, 200 times. "Beyond chance": the true spread between parks (variance less chance's) and where it lies in the 200. Year to year: correlation of park means, 2024 to 2025 and 2025 to 2026. The same for tracked less the bat's prediction and written less the bat's prediction (the bat's prediction: a line of tracked direction on attack direction, launch, speed, pitch place, pitch speed, by side).
- Told: written less tracked spreads between parks by .8 to 1.5 degrees true, beyond all 200 deals (8 in 10); it keeps, year to year r over .6 (7 in 10). Tracked less bat spreads by under .4 (7 in 10). *What would turn me:* tracked less bat as wide as written less bat.

**Part 2, three records in one cell.** Not the answer's formula alone, since the bat's prediction is shrunk and scaled. With T = truth + t, W = a truth + w, Z (the bat) = b truth + z, errors apart: var t = var T - cov(T,W) cov(T,Z) / cov(W,Z), and so for w. It asks no scale of W or Z. All three with launch, speed, pitch place and pitch speed taken out inside the cell (fielder, side, speed band, out or hit). Errors by games drawn again. The square's own part is worked at each ball's distance (4.33 ft over r).
- *Control, fixed now:* made-up records on MLB's own points (truth = the square's point spread over its cell; T back on its square; W and Z with the errors found) must give back the square's part within .3 degree, and 2.5 degrees planted on top must be read as such within .4.
- *What it can't see:* an error W and T share. One that both share with the bat isn't likely.
- Told: tracked's own error on outs 1.8 to 2.6 degrees for the middle infielders, so mostly the square (6 in 10; the architect told over 2.5, 3 in 5); it falls with depth (7 in 10). Written's 3.5 to 5. Hits: tracked 2 to 3.5.
- **If tracked's error is over the square's by 1 degree or more in the middle, the price of everything tracked is worked again with it; under that it stands as 633 has it.**

**Part 3, the map.** Formula in our tables: atan2(hc_x - 126, 205 - hc_y), 2.375 ft a unit, no .75. Fit: tracked place = shift + 2x2 (two scales, a turn, a shear shown apart) of hc, on outfielders' catches joined by the same new key; 2024-25 fitted, 2026 read. Then the infield's outs and hits.
- Told: the map takes out under a third of the infield's fault: right-handers' second baseman's +5.9 stays over +4 (7 in 10).

**Part 4.** Join kept by infielder, result, speed, old and new. Every row of 631 and 633 that leaned on joined pairs is read three ways: old pairs; old pairs weighed back to all listed plays by cell; new pairs.
