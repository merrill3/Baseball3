# 7b2y3c2 (740): the outfielder's drop by the run and the kind of ball; the thrower's assist on a missed catch. Written before MLB's two-way counts are looked at and before `js/` is touched
Base shown first: off `7aa3cff8`, `joined2` `954ebf17`, `y4` `d5324dd2`, all checks passed each.

**Known already** (736's tables, one way each): outfielders' drops of 1,000 fair catches: under 80 ft 1.41 (79 drops), 80 ft or more 7.64 (71); liners 3.1 (.4), flies 1.8 (.2), pops 4.0 (.7). **Not known:** any cell of run by kind. That liners top flies overall is therefore no surprise; the test is inside a run group.

## The count
736's set and reader (`shares736.py`): fair balls, 10 degrees up or more, caught or dropped by an outfielder, 2024 to 2026, tracked plays (the run is known only there, about 62,000, 150 drops). Kind by launch as the engine has it: liner 10 to 25, fly 25 to 50, pop over 50. Savant's tracked plays keep drops and catches at different rates, so drops are weighed back, here inside each kind (all fair catches of that kind over the tracked ones), so the kind's own margin is true.
An error is the house's: the larger of the drops' counting error and the spread over the three years.

## The test
Run groups: under 80 ft; 80 ft or more (736's, not moved). 20-ft bands are printed for the shape and decide nothing.
1. **Who stands.** A cell needs 30 drops. One with fewer joins its neighbour in launch inside its run group (pops with flies; if they are still short, all one cell, multiplier 1).
2. **Does the kind of ball add anything past the run?** In each run group, each standing cell against the rest of that group (two separate samples, errors added in squares). **If none of them is past two errors: nothing is built.**
3. **Which form?** Each standing cell against what the run's and the kind's margins give together (rate = run x kind, a Poisson fit to the same cells, no crossing). **One past two errors: the two-way table**, a multiplier a cell. **None: one multiplier a kind** on top of 736's two rates, the same in both run groups but for the scaling in 4. Both are printed whichever is chosen.
4. **Scaling.** In each run group the multipliers' mean over MLB's own fair chances there is 1, so 1.41 and 7.64 stay.

🚩 The brief's gate can be read as step 3 alone ("nothing if the cells fit the margins together"). That would throw the kind of ball away exactly when it is a clean multiplier, so 2 decides whether and 3 decides how. Told to the architect before the counts.

## The assist
Only with `ERR.catch` on; only if the game counts assists on a play where an error lets the batter reach. What the checksum holds is checked first.

## Told beforehand (mine)
1. Liners under 80 ft against the rest there: past two errors, at least twice the rate: 7 in 10.
2. Liners at 80 ft or more against the rest there: past two errors: 1 in 2.
3. No cell past two errors from run x kind, so one multiplier a kind: 2 in 3.
4. With the word in, center within two errors: 2 in 5 (a center fielder's share of liners is no smaller than the corners').
5. Outfield liners within two errors: 3 in 4; flies: 3 in 5.
6. Off, `joined2`, `y4` keep their checksums, the assist included: 2 in 3.
