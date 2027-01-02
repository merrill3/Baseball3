# 7b2q13 (report 759): home on a ground ball, sheet 1b. Written before any season of the candidate
**Proof, done.** Repository: off `7aa3cff8`; `joined4` `3465cbbb`, `5ace56cc`; `joined4n` `8dd628a9`, `5d2acdbb`. 756's candidate remade on its own copy: `2be7de05`, `6d459895`. My copy, lever in and null, recorders on: `7aa3cff8`, `3465cbbb`, `5ace56cc`, `8dd628a9`. 756's MLB fit came back byte for byte.
**Read from the code** (`groundBall`, `defense`, `inPlay`): with the bases full and not home, today's game takes third only on a carry, then second if the margin the fielder sees beats the ask, else first; then the first baseman's own rule may swap the two. `BALL.spot.by` scatters every infielder after `defense`, by who is on.

## The candidate: 756's patch with these changes (lever `BALL.infieldIn`, a word nothing in `js/core` has; null by default)
1. **Not home:** second, first or third by who has it, outs, depth class (`rest`). If the race the fielder sees can't make the base (margin 0 or less) it drops: third to second, second to first. `BALL.two`'s ask and the first baseman's swap aren't used there. A force lost at third is a fielder's choice, as at second (mine; else the log calls it a single).
2. **Half way** is 118 to under 135 ft; deeper is back.
3. **The holding first baseman** (first and third, every plan): 85.2 ft, 41.9 degrees (right-handed batters); 86.5, 41.6 (left).
4. **No spreads of its own:** `BALL.spot.by` as today. Against left-handers the third baseman's scatter is two humps (15 ft in, 16 ft back), so his "in" share will blur toward the middle.
5. **After lost time** today's whole race decides. **A carry to the plate** gets the runner; `got` is therefore of THROWN balls (.901 for .903; mine).
6. Cells under 30 plays are pooled. Not home: the other out count, then the same man's share of all classes. In practice only "back" has a step of its own.

**Decided after the paper rows, before any candidate season (the architect's ruling A, Jan 2).** Taken literally the brief's (b) and (e) gave, on paper, 78 outs at home a season and home first with one out 14.0 of 100. So:
- **The corners** come in by MLB's OWN share by state, score and inning (`out/fit.txt`, by year), on the middle's draw.
- **Clean balls go home by** `clean = (H - L h) / (1 - L)`, capped at 1 and floored at 0. H: MLB's share (who, outs, class). L: the share of loaded plays with lost time. h: the race's home share on those. L and h are from `joined4` and `joined4n` only, by who and outs: short and second .091, .000 and .106, .000; first .215, .088 and .142, .033; third .113, .046 and .111, .051; pitcher and catcher .286, .281 and .353, .274. **No cell hits the cap or the floor.** If the engine's lost-time share ever moves, this must be derived again.
- On paper now: outs at home 97 (MLB 104.5); home first 30.2 and 17.9 (29.3, 18.7).

**One more arm, a read only:** `nohold`, the same but with first and third the first baseman stands as with the bases loaded. No rule reads it.

## The input tables
`out/inputs.txt` and `out/fit.txt`, with the plays and each year: the middle in, half way and back by bases and outs and by score and inning; the corners in; where each stands (means only); home first by who, outs, class (`HOME`, then `CLEAN BALLS`); not home (`NOT HOME, MLB raw`).

## The rows (631 to 634; MLB without the 9 outs at home after a first throw elsewhere; the 38 plays whose first throw isn't read stay in the denominators). Values and errors: `out/sound.txt`
**FREE, 32:** out at home by the runner's thirds 20.6, 19.2, 19.7 (1.8, 2.3, 1.8). Home first (named throws), one out, by exit speed 25.9, 15.9, 17.6, 7.0, 6.1. Home then another 20.9 (3.5), 21.3 (3.1). Two of 100 throws to second 57.9 (3.4), 62.3 (2.1). Two elsewhere by exit speed, none out 14.9, 22.4, 30.0, 36.8, 34.1; one out 18.4, 33.9, 40.3, 45.7, 51.0. First throw to second by exit speed 30.3, 54.4, 59.6, 66.1, 57.7; to first 33.8, 16.6, 15.1, 13.5, 13.3.
**The reach rule: no more than two past two errors, none past three.** A sound build (two draws of MLB's own plays, 1,000 times) passes **78.5 of 100**.
**DELIVERED, each within two errors:** home first in all 29.3, 18.7 and level from the 7th 69.3, 42.8; not home, second's share by who and outs (10) and third's for the third baseman (2); outs at home a season 104.5 (6.7); the middle in by state (8); the corners in by state (14). About two of these 39 fall past two by luck alone. *MLB tracks one start a play, so it can't show a corner in with the middle back; ours is printed alone.*
**Guards:** hits of 100 low balls with a runner on third by state, `plan759` and `nohold`; the 75 and the 30 against `joined4` and `joined4n`; double plays, balls in play, runs as reads.

## Told (mine; the architect's four are in the brief)
1. The free rows reach: 2 in 5. *Overturned by three past two, or one past three.*
2. The miss, if any, is two elsewhere or the throw's base on SOFT balls (under 75): too much to second, because the table is blind to speed (3 in 5). *Overturned if soft balls are within two errors.*
3. Two of 100 throws to second fall with none out (65 to about 60), as poorer races are thrown to second (3 in 5). *Overturned if it rises.*
4. Outs at home 88 to 104 (7 in 10). *Under 85: lost time isn't the cause I think it is.*
5. Hits with first and third, one out: still +1 to +3 errors with the hold; near `joined4` without it (3 in 5). *Overturned if the hold moves them under 2 of 100.*
6. The third baseman's "in" share misses in two or more states, from his two-humped scatter (7 in 10).
7. Dropped to the next base: 5 to 15 of 100 not-home plays (3 in 5).

The information used here was obtained free of charge from and is copyrighted by Retrosheet, www.retrosheet.org.
