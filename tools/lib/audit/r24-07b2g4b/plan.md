# 7b2g4b (report 731): plan, written before any row was read. Measuring only, NO VERDICT, nothing fitted, no arm
**Arm:** `joined` (`6f906e00`), levers off `7aa3cff8`, shown on the repository and on the recorder copy (728's copy, then `see731.sh`: lines that draw nothing). Seasons 631 to 634, played again with `rec731.js` because 728's rows lack the rule's own branch, the hitter's pull and his scatter. MLB: Savant's balls in play 2024 to 2026 (728's `fetch.sh`), bunts out. Colorado's and our high parks out.

## The rule as the code has it (`js/core/pitch.js`, `steer`, read whole)
1. **Reads:** the bat's direction to pull (`ad`); feet inside; `u` = launch less the bat's climb; launch; exit speed; left-handed; `lost` = 1 - exit speed / (1.23 bat + .2116 pitch), 0 to .7; the hitter's Swing Path pull; his scatter (`wild`, 1 for the average). **Not the depth and, but for `lost`, not the bat's speed.**
2. **The bell's middle:** 16.08 + 1.396 ad + 9.09 inside - .6515 u - .2435 soft(u) + path. So a ball topped goes to pull by a constant a degree of turn.
3. **The bell's spread:** wild x e^(1.853 + 1.129 lost + .842 q/(1+q)), q = (u/40)^2: 6.4 degrees at least.
4. **The stray share:** chance logistic(-4.375 + .524 (topped turn/20) + 5.395 lost); then anywhere, a bell at 12.4 to pull, 40.1 wide. It doesn't look at the bat at all.
5. **The map** (all but strays): ground and air curves blended about launch 10, then left-handers 3.1 (ground) or 1.3 (air) more to pull. `open` (by exit speed) is **not set** in `joined`.
6. **The turn:** the spin's turn by launch is taken out, so the ball leaves the bat by less and is fielded at the place aimed at.

## The bench (`bench.js`)
It calls the engine's own `steer`, handed out by the copy, with `joined`'s own numbers, and keeps the place aimed at (step 5, where it is fielded). **MLB can give everything the rule reads but two:** Swing Path (set to 0) and the hitter's scatter (set to 1). `ad` = minus Savant's attack direction, `u` = launch less attack angle, inside from `plate_x`, pitch speed `release_speed`. Both sides' launch in whole degrees for the cuts (MLB's is; ours rounded).
- **Fair only:** MLB's file holds fair balls. A draw past 45 degrees is drawn again, so each ball counts once.
- **Proof, before any MLB row goes in:** (a) all our touched balls through it once, against our own recorded direction off the bat; (b) our fair balls with redraws and their own path and scatter, against where they were fielded; (c) the same with path 0 and scatter 1. By part 1's bands, 10th to 90th. Passes if every mark is within 1 degree (soft 10th marks, 2).
- **The reading error.** Savant reads direction and attack with error; ours is exact. **Control:** our fair balls with the repository's 3.8 and 3.6 degrees drawn on, through the bench, less the plain ones. MLB's truth lies between none and that.
- **The split, exact at every mark:** ours less MLB = (ours less bench on MLB's swings: *the swings'*) + (bench less MLB's real: *the rule's*).

## Terms turned (nothing fitted; a changed slope turns about MLB's own mean over launch under 10, so the level stays)
| Row | Change |
|---|---|
| slope | `bat` x 1.243/1.457 (728, all balls); and x 1.034/1.260 (728, low balls) |
| topped constant | off (0, about the mean); by tilt: x .458, .579, .759 over .597 by the ball's own third of tilt |
| scatter | off (0); its growth with `lost` off; with the turn off (each about the mean) |
| stray | off; its growth with `lost` off (the same mean chance) |
| ground map | off (straight), the left-hander's shift kept |
| bat speed, which the rule lacks | +.271 a mph about the mean (728) |
Rows: the 10 mph bands' and the three bands' marks; what each moves at the middle ball and in the shares within 10 degrees of center and past 30.

## The readings
1. Launch under 10 by side, bands under 55, 55 to 65 .. 95 to 105, 105 up; launch under -20, -20 to -10, -10 to 0, 0 to 10 by under 75, 75 to 95, 95 up. 10, 25, 50, 75, 90. **Ruler: tracked places** (692's: infielders' balls take the tracked places of the same man, result, side, speed and year, scaled to the full count, as `../r24-07b2g4a/groups5.py` has it; outfielders' and the pitcher's the written mark); MLB's written-mark middle beside it.
2. As above, on MLB's balls with bat tracking; the share and the direction of those without beside it. Where the rule misses, MLB's real less the bench by bands of `lost` and of `u` too.
3. 10, 50, 90 of direction, attack, attack less launch, depth, bat speed, `lost`; gaps in middles at MLB's own slopes on low balls (one regression on MLB's rows, same terms as the rule, bat speed beside them), in degrees.
4. Ours: stray; the bell topped (u under 0) and undercut; past the map's ends; share and middle, each band.
5. Launch 25 up: real, bench, ours.
**Errors:** the larger of the count's and the years' (seasons').

## Told by me
1. The bench over-pulls MLB's soft grounders (under 75) at the middle by 2 degrees or more: 6 in 10. 2. For 95 up the bench is short of MLB's real middle ball by 1 degree or more: 6 in 10. 3. Of the soft side's miss at the middle ball the rule's part is the larger: 6 in 10; of the hard side's, the swings': 5 in 10. 4. The stray share moves the soft 10th and 25th marks more than any other term, and turning it off makes them worse: 6 in 10. 5. No one term carries half of both sides: 8 in 10. 6. MLB's low `lost` balls are as the rule says and its high `lost` balls scatter wider (534 said so): 6 in 10.
